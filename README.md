# AppVentiX Documentation

[![Deploy MkDocs to GitHub Pages](https://github.com/AppVentiX/Docs/actions/workflows/deploy.yml/badge.svg)](https://github.com/AppVentiX/Docs/actions/workflows/deploy.yml)
[![Built with Material for MkDocs](https://img.shields.io/badge/Material_for_MkDocs-526CFE?logo=MaterialForMkDocs&logoColor=white)](https://squidfunk.github.io/mkdocs-material/)

Source repository for the AppVentiX technical documentation, published at [docs.appventix.com](https://docs.appventix.com).

## Built with

- [ProperDocs](https://properdocs.org/) - static site generator (a maintained continuation of MkDocs 1.x)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) - theme

## Local development

Install dependencies:

```powershell
pip install -r requirements.txt
```

Start the local dev server with live reload:

```powershell
python -m properdocs serve
```

The site is available at `http://127.0.0.1:8000`.

!!! note
    Search does not work under `properdocs serve` - it builds from an in-memory tree that [Pagefind](https://pagefind.app/) cannot index. To test search locally, build and index a static copy instead:

    ```powershell
    .\scripts\Serve-WithSearch.ps1
    ```

    This has no live reload; re-run it after making changes.

## PowerShell command reference

The pages under `docs/powershell-module/commands/` are generated from the AppVentiX PowerShell module's comment-based help, not written by hand. Do not edit them directly. To keep the reference accurate, fix the help in the module source and regenerate.

### Requirements

- A local checkout of the [AppVentiX PowerShell module](https://github.com/AppVentiX) next to this repository (default path `..\AppVentiX-Powershell-Module\AppVentiX\AppVentiX.psd1`).
- The `Microsoft.PowerShell.PlatyPS` module (v2):

  ```powershell
  Install-Module Microsoft.PowerShell.PlatyPS -Scope CurrentUser
  ```

### Regenerate

```powershell
# Uses the default module path shown above
.\scripts\Build-CommandReference.ps1

# Or point at a specific module manifest
.\scripts\Build-CommandReference.ps1 -ModulePath 'C:\path\to\AppVentiX.psd1'
```

The script documents every exported command, reads the module version from the manifest, and stamps a `category` into each page's front matter. It reports any commands that still have incomplete help, so those gaps can be fixed in the module source.

The site navigation for the command reference is built from that `category` front matter during the build (`scripts/gen_nav.py`), so a new command appears in the menu automatically. There is no command list to maintain in `properdocs.yml`.

After regenerating, verify the build:

```powershell
python -m properdocs build --strict
```

Strict mode fails on broken links or pages missing from the navigation, which catches drift before it ships. The same check runs in CI on every push.

### How the categories are decided

`scripts/CommandCategories.psd1` maps commands to menu categories. Most commands fall into the right category by name (for example anything matching `*PublishingTask*`). Add an entry there when a new command needs a different category, or when the script reports a command as uncategorized.

## Hidden sections

A hidden section is built and published, but reachable by URL only. It is for a limited group of readers, such as testers of a product before its release. Today there is one: **AppventiX AppEngine**, at `/AppEngine/` (`docs/AppEngine/`).

What keeps a section hidden:

| Where | What it does |
|---|---|
| `not_in_nav` in `properdocs.yml` | Lets pages exist outside `nav:` without a build message. Nothing in the main navigation, the home page or the other pages links to them |
| `extra.hidden_url_prefixes` in `properdocs.yml` | The URL prefixes that `hooks.py` and `overrides/sitemap.xml` treat as hidden |
| `hooks.py` | Leaves the pages out of `search/search_index.json`, adds `<meta name="robots" content="noindex, nofollow">`, and marks `<body>` with `data-pagefind-ignore="all"`, so Pagefind indexes no page of the section |
| `overrides/sitemap.xml` | Leaves the pages out of `sitemap.xml` |
| `overrides/main.html` and `extra.automated_packaging_nav` | Give the section its own sidebar, because Material has none for pages outside `nav:`. The template builds it as Material builds a section: the heading "AppventiX AppEngine" (`ap_title`), then the named groups |

What it does **not** hide: anybody with the URL can open the pages, and anybody who can read this repository can read their source. The pages are not protected; they are only not advertised.

The AppEngine pages are written from the product repository (its customer guides and its code). A change to operator-facing behaviour there updates these pages too.

The tester pages (`tester-kit.md`, `tester-kit-instructions.md` and the download) are for people who test a version before its release. Until release day they have a sidebar entry, **Feedback & Troubleshooting > Report findings with an AI** (product CH-1702). On release day (product BL-502 part 3) the product owner decides whether it stays. No customer page links to them: do not add such a link.

`docs/AppEngine/tester-kit-instructions.md` and `docs/AppEngine/downloads/appengine-tester-kit.zip` are generated from the product's `tester-kit/`: never edit them by hand. Commit the change there, then run `.\scripts\Update-AutomatedPackagingTesterKit.ps1`.

`docs/AppEngine/error-codes.md` is generated: never edit it by hand. The product generates its register, `docs/reference/error-codes.md`, from `ApCodes.cs`. Commit the change there, then copy it here:

```powershell
.\scripts\Update-AutomatedPackagingErrorCodes.ps1
# or, for a checkout somewhere else
.\scripts\Update-AutomatedPackagingErrorCodes.ps1 -ProductRepo 'C:\path\to\AutomatedPackaging'
```

`docs/AppEngine/known-applications.md` is generated in the same way, from the product's built-in recipes. After `docs/reference/known-applications.md` changes there, commit it and run `.\scripts\Update-AutomatedPackagingKnownApplications.ps1`.

Where a task can be done in the application window and on the command line, a page shows both as tabs labelled exactly `GUI` and `CLI`; `content.tabs.link` links the tabs of a page, but each page of the section opens on `GUI` (`overrides/partials/javascripts/content.html`).

### Versions of AppEngine (BL-540)

The pages in `docs/AppEngine/` are the **Latest** version. A frozen version is a folder `docs/AppEngine/<major.minor>/` with a copy of them, made at a release by the product's release steps:

```powershell
.\scripts\New-AutomatedPackagingVersion.ps1 -Version 1.1.0
```

Nothing else lists the versions: `hooks.py` takes each folder whose name is `x.y` as a frozen version. Then:

- `overrides/main.html` shows a **Version** menu in the sidebar of every AppEngine page (it shows once a copy exists), the banner "An earlier version" on a frozen page, and the sidebar of that version, with the entries whose page the copy has.
- A frozen page is left out of both search indexes, the sitemap and search engines (`noindex`). A search finds the latest version only.
- The copy has no `release-notes/`, `downloads/` or tester kit pages. A frozen version is changed by hand, in its folder, and only to correct it.
- `ae-releases.json`, which the product reads at `https://docs.appventix.com/ae-releases.json`, is `docs/ae-releases.json`, outside the folder that is copied. The build puts each file of `docs/` at the root of the site.

The release notes are `docs/AppEngine/release-notes/<x-y-z>.md`, one file for each version, with `index.md` as the list. The product's `scripts/New-ReleaseNotesDraft.ps1` drafts a file and adds the line to the index; the form is in the product's `guides/releasing.md`.

### Bring a hidden section into the site

1. Add its pages to `nav:` in `properdocs.yml`. For AppEngine, the groups of `extra.automated_packaging_nav` (Get started, Workers, Packages, Automation, Reference, Feedback & Troubleshooting) can move there as they are: they are Material's own nested form, a group name with a list of `Title: path` entries under it. Add the heading "AppventiX AppEngine" as the section name above them.
2. Remove its line under `not_in_nav`, and its prefix under `extra.hidden_url_prefixes`.
3. For AppEngine, keep `extra.automated_packaging_nav` and `overrides/main.html`: they carry the version menu and the sidebar of the frozen versions. Replace `/AppEngine/` under `not_in_nav` with `/AppEngine/[0-9]*/`, so that the frozen copies stay out of `nav:`. `hooks.py` keeps the frozen pages out of search, the sitemap and search engines, hidden section or not.
4. Remove the note "Preview. This section describes version 1.0…" from `docs/AppEngine/index.md`. The product owner decides on release day whether the entry **Report findings with an AI** stays in the sidebar (product CH-1702). Link the section from the home page.
5. Optional: add a section label for the Pagefind filter in `SECTION_BY_URL_PREFIX` in `hooks.py`.
6. Run `python -m properdocs build --strict` and check that the pages are now in `sitemap.xml` and in search.

## Preview of the next version

`docs-preview/` holds the documentation of the next release (AppventiX 6), built with `properdocs.preview.yml` and published at `/preview/`. It is a complete copy of the site, not a section of it: the main site in `docs/` keeps describing the current release until the new one ships.

- Build it locally with `python -m properdocs build --strict -f properdocs.preview.yml` (output in `site/preview/`). The deploy workflow builds it after the main site and after Pagefind, so the main search never indexes it.
- Every page is hidden in the same way as a hidden section: the empty prefix under `extra.hidden_url_prefixes` matches all of them. Anybody with the URL can still open the pages.
- Search in the preview uses the Pagefind index of the main site (`/pagefind/`), so it returns pages of the current release.

On release: replace `docs/` with `docs-preview/` (keep `docs/CNAME` and `docs/AppEngine/`), make `properdocs.preview.yml` the new `properdocs.yml` (remove `docs_dir`, `site_dir`, the `/preview/` part of `site_url` and the empty hidden prefix, and put back the AppEngine settings), and remove the preview step from `.github/workflows/deploy.yml`.

## Kept text

To keep a decision of the product owner about a page, add a rule with the finding that asks for it to `scripts/kept-text.json`; CI and the hook in `.githooks` (`git config core.hooksPath .githooks`) run `python scripts/check_kept_text.py`, and a rule is removed or weakened only on the product owner's word.

## Deployment

Pushing to the `main` branch automatically triggers a GitHub Actions workflow that builds and deploys the site to GitHub Pages at [docs.appventix.com](https://docs.appventix.com).
