"""Generate the AppventiX 6 settings reference (docs-preview/admin-guide/settings-*) from the
extracted "settings and tooltips" docx. The pages are generated: never edit them by hand.

    python scripts/generate_settings_reference.py "<settings and tooltips.docx>" docs-preview/admin-guide
"""
import re, sys, pathlib, collections
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

SRC, OUT = sys.argv[1], pathlib.Path(sys.argv[2])
d = docx.Document(SRC)

SETTING = {"Check box", "Radio button", "Text box", "Drop-down list", "List", "Password box", "Slider",
           "Ribbon editor", "Color picker", "Text box with button", "Text box (multi-line)", "Date box",
           "Script / text editor"}
ACTION = {"Button", "Ribbon button", "Ribbon button (with menu)", "Menu item"}
DROP_PREFIX = ("Code comment", "Editor:", "Triggers:", "Tooltip set in code (expression)", "Text set in code",
               "Note from the extraction", "RowStyle", "Radio group:", "Link:",
               "Help icon", "Placeholder text:", "Registry:", "Options:", "Tooltip when ", "NullText when ")
# Lines that are code expressions in the extract, not product text
CODEY = re.compile(r"=>|==|!=|&&|\|\||\{bound|RowData\.|\w\.\w+\(|\?\s*\"")

def clean_tip(s):
    out = []
    for line in s.split("\n"):
        line = line.strip()
        if not line or line == "no tooltip" or line.startswith(DROP_PREFIX):
            continue
        if line.startswith("Tooltip set in code:"):
            line = line.split(":", 1)[1].strip()
        if CODEY.search(line):
            continue
        out.append(line)
    return " ".join(out)

def clean_label(s):
    first = s.split("\n")[0].strip()
    if first.startswith("(") or "{bound" in first:
        return ""
    return first

def clean_default(s, kind):
    for line in s.split("\n"):
        line = line.strip()
        if line.startswith("Default:"):
            v = line.split(":", 1)[1].strip()
            if kind in ("Check box", "Radio button"):
                v = {"false": "Off", "true": "On"}.get(v.lower(), v)
            if CODEY.search(v) or v in ("null", '""', "0001-01-01"):
                return ""
            return v.strip('"')
        if line == "checked":
            return "On"
    return ""

def cell(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()

SLUGS = {
    "Main window and general dialogs": "settings-main-window",
    "Machine groups and agent settings": "settings-machine-groups-agent",
    "Machines, inventory and agent installation": "settings-machines-inventory",
    "App Delivery: publishing tasks, package options and content stores": "settings-app-delivery",
    "Local Installed Apps": "settings-local-installed-apps",
    "Import, convert, create and edit packages": "settings-packages",
    "Workspace Control (user settings)": "settings-workspace-control",
    "App Protect (App Control, AppLocker) and App Masking": "settings-app-protect-masking",
    "Reports, Workspace Analyzer and audit trail": "settings-reports-analyzer",
    "Management Console settings, Azure storage and branding": "settings-console-settings",
    "Azure Virtual Desktop": "settings-avd",
    "Agent GUI": "settings-agent-gui",
    "Self-service window": "settings-self-service",
    "User State Tracker": "settings-user-state-tracker",
    "Workspace Refresh": "settings-workspace-refresh",
    "License tool": "settings-license-tool",
    "Wrapper": "settings-wrapper",
    "Logon handler and logoff handler": "settings-logon-logoff-handler",
    "AppGo Capture Tool": "settings-appgo-capture-tool",
    "AppGo standalone package": "settings-appgo-standalone",
}

def window_title(h):
    if re.match(r"^AppventiX \(MainWindow\.xaml\)", h):
        return "Main window"
    return re.sub(r"\s*\([^()]*\.(xaml|cs|resx)[^()]*\)\s*$", "", h).strip()

def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s

# Walk the body in order
chapters = []          # [(h1, h2, [blocks])]
cur = None
heads = {}
stats = collections.Counter()
body = d.element.body
for el in body.iterchildren():
    tag = el.tag.split("}")[1]
    if tag == "p":
        p = Paragraph(el, d)
        st = p.style.name
        if st.startswith("Heading "):
            lvl = int(st.split()[1]); txt = p.text.strip()
            heads[lvl] = txt
            for k in list(heads):
                if k > lvl: del heads[k]
            if lvl == 1:
                h1 = txt
            if lvl == 2 and heads.get(1) not in (None, "Contents") and not heads[1].startswith(("How to read", "Appendix")):
                cur = [heads[1], txt, []]; chapters.append(cur)
            elif lvl == 1:
                cur = None
            elif cur is not None and lvl >= 3:
                cur[2].append(("h", lvl, txt))
    elif tag == "tbl" and cur is not None:
        t = Table(el, d)
        hdr = [c.text.strip() for c in t.rows[0].cells]
        if hdr[:3] != ["Type", "Shown text", "Tooltip / explanation"]:
            continue
        rows = []
        for r in t.rows[1:]:
            c = [x.text.strip() for x in r.cells]
            kind = c[0]
            label, tip, dflt = clean_label(c[1]), clean_tip(c[2]), clean_default(c[3], kind)
            if kind in SETTING:
                stats["settings"] += 1
                if not label and not tip:
                    stats["skipped_unlabeled"] += 1
                    continue
                if not tip:
                    stats["settings_without_tip"] += 1
                rows.append((label or "(no label)", kind, tip, dflt))
            elif kind in ACTION and tip and label:
                stats["actions"] += 1
                rows.append((label, kind, tip, ""))
        if rows:
            cur[2].append(("t", rows))

# Correct the swapped App Control / AppLocker tooltips (ConfigureAgentWindow)
for ch in chapters:
    for b in ch[2]:
        if b[0] != "t": continue
        rows = b[1]
        idx = {r[0]: i for i, r in enumerate(rows)}
        a, l = "Enable App Control (machine wide policies)", "Enable App Locker (user group based rules)"
        if a in idx and l in idx:
            ra, rl = rows[idx[a]], rows[idx[l]]
            rows[idx[a]] = (ra[0], ra[1], rl[2], ra[3]); rows[idx[l]] = (rl[0], rl[1], ra[2], rl[3])
            stats["swapped_fixed"] += 1

# Render one page per chapter (H2)
OUT.mkdir(parents=True, exist_ok=True)
pages = []
for h1, h2, blocks in chapters:
    # drop headings that have no table below them before the next heading of same or higher level
    keep = [False] * len(blocks)
    for i, b in enumerate(blocks):
        if b[0] == "t":
            keep[i] = True
            lvl_needed = 99
            for j in range(i - 1, -1, -1):
                if blocks[j][0] == "h" and blocks[j][1] < lvl_needed:
                    keep[j] = True; lvl_needed = blocks[j][1]
    lines = []
    for b, k in zip(blocks, keep):
        if not k: continue
        if b[0] == "h":
            lvl, txt = b[1], b[2]
            if lvl == 3: txt = window_title(txt)
            txt = re.sub(r"^(Ribbon tab|Ribbon group|Ribbon menu|Group|Tab|Menu of|Template \(resource\)):\s*", "", txt)
            txt = re.sub(r"^Table \w+$", "Table", txt)
            lines += ["", "#" * (lvl - 1) + " " + txt, ""]
        else:
            lines += ["| Setting | Type | Explanation | Default |", "|---|---|---|---|"]
            lines += [f"| {cell(a)} | {cell(t)} | {cell(e)} | {cell(f)} |" for a, t, e, f in b[1]]
    if not any(b[0] == "t" for b in blocks):
        continue
    area = "Agent and tools" if h1.startswith("AppventiX Agent") else "Management Console"
    s = SLUGS[h2]
    title = h2
    page = [f"# {title}", "",
            f"Settings in the {'AppventiX Agent and its tools' if area != 'Management Console' else 'AppventiX Management Console'} for this area, with the explanation the product shows as a tooltip. "
            "A setting without an explanation has no tooltip in the product yet.", ""]
    page += lines[1:] if lines and lines[0] == "" else lines
    folder = OUT / s
    folder.mkdir(exist_ok=True)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(page)).rstrip() + "\n"
    (folder / "index.md").write_text(text, encoding="utf-8", newline="\n")
    pages.append((area, title, s))

ov = ["# Settings Reference", "",
      "The settings of the AppventiX 6 Management Console, the AppventiX Agent and its tools, grouped by area and listed in the order of the screen. "
      "Controls that have neither a label nor a tooltip in the product are left out. "
      "The explanation is the tooltip the product shows. A setting without an explanation has no tooltip in the product yet.", ""]
for area in ("Management Console", "Agent and tools"):
    ov += [f"## {area}", ""]
    for a, title, s in pages:
        if a == area:
            ov.append(f"- [{title}](../{s}/index.md)")
    ov.append("")
(OUT / "settings-reference").mkdir(exist_ok=True)
(OUT / "settings-reference" / "index.md").write_text("\n".join(ov).rstrip() + "\n", encoding="utf-8", newline="\n")
print(dict(stats))
for p in pages: print(p)


