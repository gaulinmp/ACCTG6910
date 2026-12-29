# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown", "pyyaml"]
# ///
"""Rebuild the README, course site, PDF status, and Canvas pages from docs/plan.md. Writes local files only."""
import html
import re
import sys
import zipfile
from datetime import date, timedelta
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).parent.parent
SYLLABUS = "docs/ACCTG-6910 Syllabus.docx"
PAPER_LINK = re.compile(r"\]\(#([a-z]+\d+[a-z]?)\)")
errors, warnings = [], []


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, text):
    path, text = ROOT / path, text.rstrip() + "\n"
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    print("updated", path.relative_to(ROOT).as_posix())


def fill(path, **blocks):
    """Replace the text between each pair of <!-- plan:name --> markers."""
    text = read(path)
    for name, block in blocks.items():
        pattern = rf"(<!-- plan:{name} -->\n).*?(<!-- /plan:{name} -->)"
        text, n = re.subn(pattern, lambda m: f"{m[1]}\n{block.strip()}\n\n{m[2]}", text, flags=re.S)
        if n != 1:
            sys.exit(f"{path}: expected one plan:{name} block, found {n}")
    write(path, text)


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower().replace("&", "and")).strip("-")


def day(d):
    return f"{d:%b} {d.day}"


def table(header, rows):
    line = lambda cells: "| " + " | ".join(cells) + " |"
    return "\n".join([line(header), "|" + "---|" * len(header), *map(line, rows)])


# --- Load -------------------------------------------------------------------

papers = yaml.safe_load(read("docs/papers.yml"))
_, settings, outline = read("docs/plan.md").split("---\n", 2)
settings = yaml.safe_load(settings)
breaks = settings["no_class"]
outline = re.sub(r"<!--.*?-->", "", outline, flags=re.S).split("# Parking lot")[0]


def parse_plan():
    parts, weeks, when = [], [], settings["first_class"]
    for line in filter(None, map(str.strip, outline.splitlines())):
        if m := re.fullmatch(r"# (Part (\w+): .+)", line):
            parts.append({"title": m[1], "numeral": m[2], "blurb": "", "weeks": []})
        elif m := re.fullmatch(r"## Week (\d+): (.+)", line):
            while when in breaks:
                when += timedelta(7)
            week = {"n": int(m[1]), "title": m[2], "date": when, "part": parts[-1]["numeral"],
                    "teams": {}, "required": [], "optional": [], "lead": "", "read": "—", "due": []}
            weeks.append(week)
            parts[-1]["weeks"].append(week)
            if week["n"] != len(weeks):
                errors.append(f"docs/plan.md: found Week {week['n']} where Week {len(weeks)} belongs")
            when += timedelta(7)
        elif line.startswith("> "):
            parts[-1]["blurb"] = line[2:]
        elif m := re.fullmatch(r"- (lead|read|due|note): (.+)", line):
            if m[1] == "due":
                week["due"].append(m[2])
            elif m[1] != "note":
                week[m[1]] = m[2]
        elif m := re.fullmatch(r"- (\w+)(?: (\?)| @(Team \d+))?", line):
            week["optional" if m[2] else "required"].append(m[1])
            if m[3]:
                week["teams"][m[1]] = m[3]
        else:
            errors.append(f"docs/plan.md: can't read {line!r}")
    return parts, weeks


def load_session(week):
    """Attach the topic, slug, and body from weeks/week-NN-<topic>.md."""
    files = list((ROOT / "docs/weeks").glob(f"week-{week['n']:02}-*.md"))
    if len(files) != 1:
        errors.append(f"docs/weeks/: expected one week-{week['n']:02}-*.md, found {len(files)}")
        return
    heading, body = files[0].read_text(encoding="utf-8").split("\n", 1)
    week["topic"] = heading.removeprefix("# ").strip()
    week["slug"] = f"week-{week['n']:02}-{slugify(week['topic'])}"
    if files[0].stem != week["slug"]:
        errors.append(f"docs/weeks/{files[0].name}: heading and filename differ; expected {week['slug']}.md")
    for key in re.findall(r"\{lead:(\w+)\}", body):
        if key not in week["teams"]:
            errors.append(f"docs/weeks/{files[0].name}: {{lead:{key}}} has no team in docs/plan.md")
    for key in PAPER_LINK.findall(body):
        if key not in papers:
            errors.append(f"docs/weeks/{files[0].name}: unknown paper {key}")
    week["body"] = re.sub(r"\{lead:(\w+)\}", lambda m: week["teams"].get(m[1], "?"), body).strip()


parts, weeks = parse_plan()
for week in weeks:
    load_session(week)


def leads(week, style=lambda team: team.removeprefix("Team ")):
    teams = list(week["teams"].values())
    if not teams:
        return week["lead"]
    return ("Teams " if len(teams) > 1 else "Team ") + " & ".join(map(style, teams))


# --- Check ------------------------------------------------------------------

def surname(key):
    return re.split(r",| &| et al| \(", papers[key]["cite"])[0]


def check_plan():
    seen = {}
    for week in weeks:
        for key in week["required"] + week["optional"]:
            if key not in papers:
                errors.append(f"docs/plan.md: Week {week['n']} lists unknown paper {key}")
            if key in seen:
                errors.append(f"docs/plan.md: {key} is in Weeks {seen[key]} and {week['n']}")
            seen[key] = week["n"]
    warnings.extend(f"docs/papers.yml: {key} is not in docs/plan.md" for key in papers.keys() - seen.keys())
    for key, paper in papers.items():
        if "pdf" in paper and not (ROOT / "papers" / paper["pdf"]).exists():
            warnings.append(f"papers/{paper['pdf']} is missing")


def check_teams():
    midpoint = min(breaks)
    for team, turns in team_weeks().items():
        if [w["date"] > midpoint for w in turns] != [False, True]:
            warnings.append(f"{team} leads in Weeks {[w['n'] for w in turns]}, not once on each side of the break")


def check_syllabus():
    """Report where the hand-edited Word schedule disagrees with the plan."""
    if not (ROOT / SYLLABUS).exists():
        return
    xml = zipfile.ZipFile(ROOT / SYLLABUS).read("word/document.xml").decode()
    text = html.unescape(re.sub(r"<[^>]+>", "", xml.replace("</w:p>", "\n")))
    sections = {int(m[1]): m for m in re.finditer(
        r"^WEEK (\d+) \((.+?)\):(.*?)(?=^WEEK |^SPRING BREAK|^READING DAY|\Z)", text, re.M | re.S)}
    for week in weeks:
        flag = lambda issue: warnings.append(f"syllabus, Week {week['n']}: {issue}")
        if not (section := sections.get(week["n"])):
            flag("missing")
            continue
        if section[2] != day(week["date"]):
            flag(f"says {section[2]}, plan says {day(week['date'])}")
        if week["teams"] and f"Lead: {leads(week)}" not in section[3]:
            flag(f"lead should be {leads(week)}")
        listed = re.findall(r"^(?:Read|Optional):\n(.*?)(?=^(?:Read|Optional|In class|Due|Lead):|\Z)", section[3], re.M | re.S)
        lines = "".join(listed).split("\n")
        names = {surname(key).lower(): key for key in week["required"] + week["optional"]}
        for name, key in names.items():
            if not any(l.lower().startswith(name) for l in lines):
                flag(f"missing {papers[key]['short']}")
        for line in filter(None, lines):
            if not line.startswith("revisit") and not line.lower().startswith(tuple(names)):
                flag(f"lists {line!r}, which is not in the plan")


def team_weeks():
    teams = {}
    for week in weeks:
        for team in week["teams"].values():
            teams.setdefault(team, []).append(week)
    return dict(sorted(teams.items()))


check_plan()
if errors:
    sys.exit("Nothing written:\n  " + "\n  ".join(errors))
check_teams()
check_syllabus()


# --- Render: course site and README -----------------------------------------

def cite_link(key):
    return f"[{papers[key]['short']}](#{key})"


def source_links(key):
    return " · ".join(f"[{name}]({url})" for name, url in papers[key]["links"].items())


def with_breaks(row, break_row):
    rows = [(w["date"], row(w)) for w in weeks] + [(d, break_row(d, name)) for d, name in breaks.items()]
    return [cells for _, cells in sorted(rows, key=lambda r: r[0])]


def site_schedule():
    def row(w):
        cells = [f"**{cite_link(k)}**" if k in w["teams"] else cite_link(k) for k in w["required"]]
        return [f"[{w['n']}](#week-{w['n']})", day(w["date"]), w["part"], w["title"], "; ".join(cells) or w["read"], leads(w)]
    return table(["Wk", "Date", "Part", "Topic", "Papers", "Leads"],
                 with_breaks(row, lambda d, name: ["—", day(d), "", f"*{name}, no class*", "", ""]))


def site_week(w):
    optional = "; ".join(map(cite_link, w["optional"]))
    return "\n\n".join(filter(None, [
        f"## Week {w['n']} · {day(w['date'])}: {w['topic']} {{#week-{w['n']}}}",
        *(f"**Due:** {due}" for due in w["due"]),
        w["body"],
        optional and f"*Optional:* {optional}.",
    ]))


def site_part(part):
    first, last = part["weeks"][0]["n"], part["weeks"][-1]["n"]
    return "\n\n".join([f"# {part['title']} (Weeks {first}–{last})", f"*{part['blurb']}*", *map(site_week, part["weeks"])])


def bibliography():
    return "\n".join(f'- <span id="{k}"></span>{p["cite"]} {source_links(k)}' for k, p in
                     sorted(papers.items(), key=lambda item: item[1]["cite"].lower()))


def readme_schedule():
    turns = team_weeks()

    def reading(w, key):
        p = papers[key]
        optional = key in w["optional"]
        return " ".join(filter(None, [
            f"*Optional:* {p['short']}." if optional else ("\\*" if key in w["teams"] else "") + p["cite"],
            "origin" in p and f"[{p['origin']}]",
            "note" in p and f"({p['note']})",
        ]))

    def row(w):
        nth = lambda team: f"{team.removeprefix('Team ')} *({['1st', '2nd', '3rd'][turns[team].index(w)]})*"
        cells = [reading(w, k) for k in w["required"] + w["optional"]] or [w["read"]]
        cells += [f"**Due:** {due}" for due in w["due"]]
        return [str(w["n"]), day(w["date"]), f"**{w['title'].replace('**', '')}**", "<br>".join(cells), leads(w, nth)]

    return table(["Wk", "Date", "Topic", "Readings", "Who leads"],
                 with_breaks(row, lambda d, name: ["—", day(d), f"*{name}*", "*No class*", "—"]))


def pdf_summary():
    missing = [p["short"] for p in papers.values() if "pdf" not in p]
    return (f"**{len(papers) - len(missing)} of {len(papers)} papers in the plan have a PDF in `papers/`.** "
            f"Without one: {'; '.join(missing)}.")


def pdf_status():
    def row(w, key):
        role = w["teams"].get(key) or ("Optional" if key in w["optional"] else "Required")
        file = f"`{papers[key]['pdf']}`" if "pdf" in papers[key] else "*(no PDF)*"
        return [str(w["n"]), papers[key]["cite"], role, f"{file} · {source_links(key)}"]
    rows = [row(w, k) for w in weeks for k in w["required"] + w["optional"]]
    return "\n\n".join(["# Reading list PDF status", "_Generated by `build.py` from `plan.md` and `papers.yml`._",
                        pdf_summary(), table(["Wk", "Paper", "Role", "File / links"], rows)])


# --- Render: Canvas ---------------------------------------------------------

def to_html(text):
    text = PAPER_LINK.sub(lambda m: f"]({next(iter(papers[m[1]]['links'].values()))})", text)
    out = markdown.markdown(text, extensions=["tables"])
    out = out.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    return out.replace("<table>", '<table class="ic-Table ic-Table--striped">')


def canvas_block(icon, heading, text):
    return f"""  <div class="dp-content-block kl_custom_block_0">
    <h3 class="dp-has-icon"><i class="dp-icon fas fa-{icon}" aria-hidden="true"><span class="dp-icon-content" style="display: none;">&nbsp;</span></i>{heading}</h3>
{to_html(text)}
  </div>"""


def canvas_page(title, blocks):
    title = html.escape(title, quote=False).replace("–", "&ndash;")
    return "\n".join([
        '<div id="dp-wrapper" class="dp-wrapper dp-flat-sections">',
        '  <header class="dp-header dp-flat-sections variation-2">',
        f'    <h2 class="dp-heading"><span class="dp-header-title">{title}</span></h2>',
        "  </header>", *blocks, "</div>"])


def canvas_week(w):
    def reading(key):
        mark = f" **({w['teams'][key]} leads)**" if key in w["teams"] else " *(optional)*" if key in w["optional"] else ""
        return f"- {papers[key]['cite']} {source_links(key)}{mark}"
    session, _, roles = w["body"].partition("| Role |")
    readings = "\n".join(map(reading, w["required"] + w["optional"])) or (w["read"] if w["read"] != "—" else "")
    blocks = [("calendar-check", "Deliverables", "\n".join(f"- {d[0].upper()}{d[1:]}" for d in w["due"])),
              ("book-open", "Readings", readings),
              ("comments", "Session plan", session),
              ("users", "Role prompts", roles and "| Role |" + roles)]
    return canvas_page(f"Week {w['n']:02} – {w['topic']}", [canvas_block(*b) for b in blocks if b[2]])


def teams_page(roster):
    lines = [f"- **{team}** (Weeks {' & '.join(str(w['n']) for w in turns)}): {', '.join(roster.get(team) or ['TBD'])}"
             for team, turns in team_weeks().items()]
    return canvas_page("Teams", [canvas_block("users", "Team presentations", "\n".join(lines))])


# --- Write ------------------------------------------------------------------

fill("docs/index.md", schedule=site_schedule(), weeks="\n\n---\n\n".join(map(site_part, parts)), bibliography=bibliography())
fill("README.md", schedule=readme_schedule(), pdfs=pdf_summary(), teams="\n".join(
    f"- **{team}:** Wks {' & '.join(str(w['n']) for w in turns)}" for team, turns in team_weeks().items()))
write("papers/PDF_STATUS.md", pdf_status())
for week in weeks:
    write(f"canvas/pages/{week['slug']}.html", canvas_week(week))
for page in (ROOT / "canvas/pages").glob("week-*.html"):
    if page.stem not in {w["slug"] for w in weeks}:
        warnings.append(f"canvas/pages/{page.name} no longer matches a week; delete it, and rename its Canvas page")
if (ROOT / "docs/roster.yml").exists() and any((roster := yaml.safe_load(read("docs/roster.yml"))).values()):
    write("canvas/pages/teams.html", teams_page(roster))

print("\n".join(f"warning: {w}" for w in warnings) or "no warnings")
