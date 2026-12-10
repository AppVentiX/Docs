"""MkDocs build hooks.

Registered via `hooks:` in properdocs.yml.
"""

import os
import re

# Maps a page's top-level URL segment to the section label used by the
# Pagefind search filter checkbox (see overrides/partials/search.html and
# docs/assets/js/pagefind-search.js). Admin Guide, How To, and Quickstart are
# grouped under one "Docs" checkbox; PowerShell Module is the other. Pages
# whose first URL segment isn't listed here (e.g. the homepage, release
# notes) are left untagged and are always included in every filter
# combination.
SECTION_BY_URL_PREFIX = {
    "admin-guide": "Docs",
    "howto": "Docs",
    "quickstart": "Docs",
    "powershell-module": "PowerShell Module",
}


# Hidden sections: reachable by URL only, for a limited group of readers.
# The URL prefixes are `extra.hidden_url_prefixes` in properdocs.yml. Each
# prefix is also under `not_in_nav` there (so the build does not report the
# pages as missing from the nav), and overrides/main.html gives the section
# its own sidebar. For these pages this hook:
#   - excludes them from Material's search index (search/search_index.json),
#   - asks search engines not to index them (robots noindex),
#   - marks <body> data-pagefind-ignore="all", so Pagefind indexes nothing on
#     them.
# overrides/sitemap.xml leaves them out of the sitemap. To publish a section,
# follow README.md, "Hidden sections".


def is_hidden(page, config):
    prefixes = tuple(config["extra"].get("hidden_url_prefixes") or ())
    return bool(prefixes) and page.url.startswith(prefixes)


# Versions of the AppEngine pages (BL-540, CH-1461). The pages in
# docs/AppEngine/ are the latest version. At a release,
# scripts/New-AutomatedPackagingVersion.ps1 copies them to
# docs/AppEngine/<major.minor>/: a frozen version. A folder whose
# name is a version is a frozen version; nothing else is listed anywhere.
# For the pages of a frozen version this hook:
#   - sets page.meta["ap_version"], which overrides/main.html turns into the
#     banner, the sidebar of that version and the version menu,
#   - leaves them out of both search indexes (Material's and Pagefind) and
#     asks search engines not to index them. A search shows the latest
#     version only, so a reader never meets two answers for one question.
# overrides/sitemap.xml leaves them out of the sitemap.

AP_ROOT = "AppEngine"
FROZEN_RE = re.compile(r"^" + AP_ROOT + r"/(\d+\.\d+)/")


def _version_key(version):
    return tuple(int(part) for part in version.split("."))


# A site whose docs_dir has no AppEngine pages of its own (the preview,
# properdocs.preview.yml) sets `extra.ap_docs_dir` to the folder that has them.
# The pages are then read from there, not copied, and the AppEngine sidebar
# comes from `extra.automated_packaging_nav` in properdocs.yml, so the section
# stays managed in one place.


def ap_source_dir(config):
    source = config["extra"].get("ap_docs_dir")
    if not source:
        return config["docs_dir"]
    return os.path.join(os.path.dirname(config["config_file_path"]), source)


def _main_site_ap_nav(config):
    import yaml

    class _Loader(yaml.SafeLoader):
        pass

    # properdocs.yml has !!python/name tags; they are not needed here.
    _Loader.add_multi_constructor("", lambda loader, suffix, node: None)
    path = os.path.join(os.path.dirname(config["config_file_path"]), "properdocs.yml")
    with open(path, encoding="utf-8") as f:
        return yaml.load(f, Loader=_Loader)["extra"]["automated_packaging_nav"]


def on_config(config):
    if config["extra"].get("ap_docs_dir") and not config["extra"].get("automated_packaging_nav"):
        config["extra"]["automated_packaging_nav"] = _main_site_ap_nav(config)
    folder = os.path.join(ap_source_dir(config), AP_ROOT)
    found = []
    if os.path.isdir(folder):
        found = [
            name
            for name in os.listdir(folder)
            if re.fullmatch(r"\d+\.\d+", name) and os.path.isdir(os.path.join(folder, name))
        ]
    found.sort(key=_version_key, reverse=True)
    config["extra"]["ap_versions"] = found
    # The pages of each frozen version, for the sidebar (overrides/main.html).
    config["extra"]["ap_frozen_pages"] = {
        version: [
            (AP_ROOT + "/" + version + "/" + os.path.relpath(os.path.join(root, name), os.path.join(folder, version))).replace(os.sep, "/")
            for root, _, names in os.walk(os.path.join(folder, version))
            for name in names
            if name.endswith(".md")
        ]
        for version in found
    }
    return config


def on_files(files, config):
    # URL segments with capitals (such as AppEngine), keyed by their lowercase
    # form. GitHub Pages matches paths case-sensitively, so overrides/404.html
    # uses this to send /appengine/ on to /AppEngine/.
    config["extra"]["case_segments"] = {
        segment.lower(): segment
        for file in files.documentation_pages()
        for segment in file.url.split("/")
        if segment != segment.lower()
    }
    if not config["extra"].get("ap_docs_dir"):
        return files
    from properdocs.structure.files import File

    source = ap_source_dir(config)
    for root, _, names in os.walk(os.path.join(source, AP_ROOT)):
        for name in names:
            path = os.path.relpath(os.path.join(root, name), source).replace(os.sep, "/")
            files.append(File(path, source, config["site_dir"], config["use_directory_urls"]))
    return files


def frozen_version(page):
    match = FROZEN_RE.match(page.url)
    if match is None:
        match = FROZEN_RE.match(page.file.src_uri)
    return match.group(1) if match else None


def on_page_markdown(markdown, page, config, files):
    if is_hidden(page, config):
        page.meta["search"] = {"exclude": True}
    version = frozen_version(page)
    if version:
        page.meta["search"] = {"exclude": True}
        page.meta["ap_version"] = version
    if page.file.src_uri.startswith(AP_ROOT + "/"):
        # The page in each version, so that the version menu stays on the page
        # that the reader is on. A version that has no such page gets its start page.
        rest = page.file.src_uri[len(AP_ROOT) + 1 :]
        if version:
            rest = rest[len(version) + 1 :]
        links = [("Latest", "", rest, version is None)]
        for each in config["extra"].get("ap_versions") or []:
            links.append((each, each + "/", rest, each == version))
        menu = []
        for label, folder, path, current in links:
            target = files.get_file_from_path(AP_ROOT + "/" + folder + path)
            if target is None:
                target = files.get_file_from_path(AP_ROOT + "/" + folder + "index.md")
            if target is not None:
                menu.append({"label": label, "url": target.url, "current": current})
        page.meta["ap_menu"] = menu
        latest = files.get_file_from_path(AP_ROOT + "/" + rest)
        page.meta["ap_latest_url"] = latest.url if latest is not None else None
    return markdown


def on_post_page(output, page, config):
    if page.meta.get("ap_version"):
        if output.count("<head>") != 1 or output.count("<body ") != 1:
            raise ValueError(f"Cannot mark frozen page {page.url}: unexpected <head>/<body>")
        output = output.replace(
            "<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1
        )
        return output.replace("<body ", '<body data-pagefind-ignore="all" ', 1)
    if not is_hidden(page, config):
        return output
    if output.count("<head>") != 1 or output.count("<body ") != 1:
        raise ValueError(f"Cannot mark hidden page {page.url}: unexpected <head>/<body>")
    output = output.replace(
        "<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1
    )
    return output.replace("<body ", '<body data-pagefind-ignore="all" ', 1)


def on_page_content(html, page, config, files):
    prefix = page.url.split("/", 1)[0]
    section = SECTION_BY_URL_PREFIX.get(prefix)
    if section is None:
        return html

    # NOTE: this does not scope Pagefind's indexing to just this wrapper
    # (that would need data-pagefind-body added consistently to every page,
    # tagged or not, or untagged pages like the homepage and release notes
    # would silently drop out of the index). Until that's done site-wide,
    # Pagefind indexes the whole <body>, which occasionally surfaces small
    # incidental fragments (e.g. a bare "nav" result) alongside real pages.
    return (
        f'<div data-pagefind-filter="section:{section}" '
        f'data-pagefind-meta="section:{section}" style="display:contents">'
        f"{html}"
        f"</div>"
    )
