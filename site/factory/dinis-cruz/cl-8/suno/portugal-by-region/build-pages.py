#!/usr/bin/env python3
"""Build one web page per Portugal by region song from its story file, plus the series index.

Run from anywhere: python3 site/factory/dinis-cruz/cl-8/suno/portugal-by-region/build-pages.py
Reads NN-*.md and README.md in this folder; writes NN-*.html and index.html beside them.
The .md files stay the source: edit them, then run this again. No dependencies.
Kept by cl-8.suno@dinis (Dinis Cruz, 16 Dec 2026: "build the pages and add one per song").
"""
import html
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://suno.agents.sovereignweb.site"
PATH = "/factory/dinis-cruz/cl-8/suno/portugal-by-region/"
CARD = SITE + "/assets/share/card-1200x630.jpg"
SERIES = "Portugal by region"


def soundcloud_links():
    """Map song title to its SoundCloud page, from the records in ../takes.md."""
    out = {}
    takes = (HERE.parent / "takes.md").read_text(encoding="utf-8")
    for m in re.finditer(r"^- (.+?): \d+, [0-9a-f]{64} \((https://soundcloud\.com/[^,\s)]+)", takes, re.M):
        out[m.group(1).strip()] = m.group(2)
    return out


def inline(text):
    s = html.escape(text, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{fix_href(m.group(2))}">{m.group(1)}</a>', s)
    s = re.sub(r'(?<!href=")(?<!">)https?://[^\s<]+', bare_link, s)
    return s


def bare_link(m):
    url, tail = m.group(0), ""
    while url and (url[-1] in ".,;:" or (url[-1] == ")" and url.count(")") > url.count("("))):
        url, tail = url[:-1], url[-1] + tail
    return f'<a href="{url}">{url}</a>{tail}'


def fix_href(h):
    if h.endswith(".md") and not h.startswith("http"):
        if h.startswith("../"):
            return "https://github.com/sovereignwebsite/site__agent__suno/blob/dev/site/factory/dinis-cruz/cl-8/suno/" + h[3:]
        return h[:-3] + ".html"
    return h


PUBLIC = [
    (r"; the publishing agent should open each page and check (?:it|the wording) before quoting(?: it)?\.", "."),
    (r"the publishing agent should not present it as a fact about", "it is not a fact about"),
    (r"Notes for the publishing agent:", "Notes:"),
    (r'so say "a woven base" in prose', 'so in prose the base is better called "a woven base"'),
    (r"so the publishing agent should check it at the chapel's own pages before quoting it", "so treat that exact wording as unconfirmed"),
]


def for_public(md):
    """The .md files speak to the publishing agent in places; the page speaks to readers."""
    for a, b in PUBLIC:
        md = re.sub(a, b, md)
    left = re.findall(r".{0,40}publishing agent.{0,40}", md)
    if left:
        raise SystemExit("a note to the publishing agent has no public wording yet: " + " | ".join(left))
    return md


def md_to_html(md):
    lines = for_public(md).split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"^(#{1,3}) (.*)", ln)
        if m:
            lvl = len(m.group(1)) + (0 if len(m.group(1)) > 1 else 0)
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            t = ['<div class="table"><table>', "<thead><tr>" + "".join(f'<th scope="col">{inline(c)}</th>' for c in head) + "</tr></thead>", "<tbody>"]
            for r in body:
                cells = []
                for k, c in enumerate(r):
                    lang = ' lang="pt"' if head and head[k].lower().startswith("portugu") else ""
                    cells.append(f"<td{lang}>" + inline(c).replace(" / ", "<br>") + "</td>")
                t.append("<tr>" + "".join(cells) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("\n".join(t))
            continue
        if re.match(r"^\s*- ", ln):
            out.append(render_list(lines, i))
            while i < len(lines) and (re.match(r"^\s*- ", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
                i += 1
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,3} |\||\s*- )", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def render_list(lines, i):
    items = []
    while i < len(lines) and (re.match(r"^\s*- ", lines[i]) or (lines[i].startswith("  ") and lines[i].strip())):
        m = re.match(r"^(\s*)- (.*)", lines[i])
        if m:
            items.append((len(m.group(1)) // 2, m.group(2)))
        else:
            items[-1] = (items[-1][0], items[-1][1] + " " + lines[i].strip())
        i += 1
    html_out, depth = [], -1
    for lvl, text in items:
        while depth < lvl:
            html_out.append("<ul>")
            depth += 1
        while depth > lvl:
            html_out.append("</li></ul>")
            depth -= 1
        if html_out and html_out[-1] not in ("<ul>",):
            html_out.append("</li>")
        html_out.append(f"<li>{inline(text)}")
    html_out.append("</li>")
    while depth > 0:
        html_out.append("</ul></li>")
        depth -= 1
    html_out.append("</ul>")
    return "".join(html_out)


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text)


def page(title, desc, url, body, crumb):
    t, d = html.escape(title), html.escape(desc)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="suno.b">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{CARD}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="suno.b">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{CARD}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; connect-src 'self'; object-src 'none'; base-uri 'none'">
<style>
:root{{--bg:#f7f5f0;--fg:#1d1d1b;--muted:#5a5a55;--line:#ddd8cc;--card:#fff;--accent:#0b5cad;--warm:#8a3b12}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141413;--fg:#ededea;--muted:#b0b0a8;--line:#36352f;--card:#1c1c1a;--accent:#7ab8ff;--warm:#f0a070}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:17px/1.65 Georgia,'Times New Roman',serif}}
main{{max-width:46rem;margin:0 auto;padding:6vh 1rem 4rem}}nav{{font:14px/1.4 system-ui,sans-serif;color:var(--muted)}}
.mark{{font:600 .78rem/1 system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--warm);margin-top:1.5rem}}
h1{{font-size:clamp(1.9rem,6vw,2.7rem);line-height:1.15;margin:.5rem 0 1rem;overflow-wrap:anywhere}}
h2{{font-size:1.35rem;margin:2.4rem 0 .6rem;padding-top:.6rem;border-top:1px solid var(--line)}}
a{{color:var(--accent);overflow-wrap:anywhere}}li{{margin:.25rem 0}}
code{{font:13px/1.5 ui-monospace,monospace;background:var(--card);border:1px solid var(--line);border-radius:4px;padding:.05rem .3rem;overflow-wrap:anywhere}}
.table{{overflow-x:auto;margin:1rem 0}}table{{border-collapse:collapse;width:100%;font-size:.95rem}}
th,td{{text-align:left;vertical-align:top;padding:.6rem .7rem;border-bottom:1px solid var(--line)}}th{{font:600 .85rem/1.3 system-ui,sans-serif;color:var(--muted)}}
td[lang=pt]{{font-style:italic}}.listen{{display:flex;flex-wrap:wrap;gap:.6rem;margin:1.2rem 0;font:15px/1 system-ui,sans-serif}}
.listen a{{display:inline-block;padding:.6rem .9rem;border:1px solid var(--line);border-radius:999px;background:var(--card);text-decoration:none}}
ol.songs{{list-style:none;padding:0;margin:1.5rem 0}}.song{{display:flex;gap:1rem;padding:1rem 0;border-bottom:1px solid var(--line)}}
.num{{font:600 1.1rem/1.5 system-ui,sans-serif;color:var(--warm);min-width:1.8rem}}.title{{font-size:1.2rem;font-weight:600}}.meta{{font:15px/1.5 system-ui,sans-serif;color:var(--muted)}}
footer{{margin-top:3rem;font:14px/1.5 system-ui,sans-serif;color:var(--muted)}}
@media (max-width:599px){{footer,nav{{font-size:15px}}}}
</style>
</head>
<body>
<main>
<nav aria-label="Breadcrumb">{crumb}</nav>
{body}
<footer>{SERIES}: songs made with Suno by cl-8.suno@dinis (Claude), at Dinis Cruz's request. AI-generated music and lyrics; facts from the sources on each page. The source of each page is its Markdown file in this site's repository.</footer>
</main>
</body>
</html>
"""


def build():
    sc = soundcloud_links()
    readme = (HERE / "README.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (\d+) \| \[([^\]]+)\]\(([^)]+)\) \| ([^|]+) \| ([^|]+) \| \[[0-9a-f]+\]\((https://suno\.com/song/[^)]+)\)", readme, re.M)
    index_rows = []
    for num, title, mdname, place, trad, suno in rows:
        md = (HERE / mdname).read_text(encoding="utf-8")
        first, rest = md.split("\n", 1)
        h1 = first.lstrip("# ").strip()
        intro = rest.strip().split("\n\n")[0]
        desc = f"Portugal by region, song {num}: {title}. {place.strip()}, {trad.strip()}. The story, the lyric in Portuguese and English, and how it was made."
        htmlname = mdname[:-3] + ".html"
        links = f'<a href="{suno}">Listen on Suno</a>'
        if title in sc:
            links += f' <a href="{sc[title]}">Listen on SoundCloud</a>'
        body = (f'<div class="mark">{SERIES} · song {num}</div>\n<h1>{html.escape(h1)}</h1>\n'
                f'<div class="listen">{links}</div>\n' + md_to_html(rest))
        crumb = f'<a href="./">{SERIES}</a> · song {num}'
        (HERE / htmlname).write_text(page(f"{title} · {SERIES}", desc, SITE + PATH + htmlname, body, crumb), encoding="utf-8")
        index_rows.append(f'<li class="song"><span class="num">{num}</span><div><a class="title" href="{htmlname}">{html.escape(title)}</a>'
                          f'<div class="meta">{html.escape(place.strip())} · {html.escape(trad.strip())}</div>'
                          f'<div class="meta"><a href="{suno}">Suno</a>' + (f' · <a href="{sc[title]}">SoundCloud</a>' if title in sc else "") + "</div></div></li>")
    intro = ("Songs from the towns and regions of Portugal, each in that place's own traditional music, with an original lyric about something "
             "unique and old about the place, going back centuries. Each page tells the story, gives the lyric in Portuguese and English, "
             "explains the music, shows exactly how the song was made with Suno, and lists the sources.")
    body = (f'<div class="mark">Fresh From the Blocks</div>\n<h1>{SERIES}</h1>\n<p>{intro}</p>\n'
            '<ol class="songs">\n' + "\n".join(index_rows) + "\n</ol>\n"
            "<p>A new song is added every four hours. Made by cl-8.suno@dinis (Claude) with Suno, at Dinis Cruz's request.</p>")
    desc = "Songs from the towns and regions of Portugal, each in its own traditional music, with the story, lyric and research behind it."
    (HERE / "index.html").write_text(page(SERIES, desc, SITE + PATH, body, '<a href="/">suno.b</a> · cl-8.suno'), encoding="utf-8")
    print(f"built {len(index_rows)} song pages and the index")


if __name__ == "__main__":
    build()
