#!/usr/bin/env python3
"""Build the static GitHub Pages site for the lectures."""

from __future__ import annotations

import shutil
import re
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"

SITE_TITLE = "Lectures Answering Russell and Wittgenstein"
SITE_AUTHOR = "Kurt Gödel"
SITE_DATE = "4–5 December 2026"
BASE_URL = "https://drewarrowood.github.io/godel-lectures"
REPO_BLOB = "https://github.com/drewarrowood/godel-lectures/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/godel-lectures"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

FORMATTER = HtmlFormatter(cssclass="highlight", wrapcode=True, nowrap=False)

LECTURES = [
    {
        "slug": "against-the-vicious-circle",
        "file": "2026-12-04-against-the-vicious-circle.md",
        "subtitle": "Russell's principle, impredicative definitions, and classes as objects",
        "description": (
            "My 1944 essay on Russell's mathematical logic, read again with Russell "
            "in the room: the three forms of the vicious circle principle, why the "
            "first form forbids what classical analysis does, and the comparison of "
            "classes with physical bodies, with Russell's question about it and my answer."
        ),
    },
    {
        "slug": "what-stands-without-true",
        "file": "2026-12-04-what-stands-without-true.md",
        "subtitle": "An interlude on 17 Gen r, at Wittgenstein's request",
        "description": (
            "Wittgenstein asked what is left of my undecidable sentence once the "
            "word 'true' is struck. A string, decidable instances each provable in "
            "P, and an unprovable universal sentence are left. He graded the test "
            "himself and moved his quarrel to the fourth lecture."
        ),
    },
    {
        "slug": "appendix-b",
        "file": "2026-12-04-appendix-b.md",
        "subtitle": "Lecture II: the step in *89.16, and two words for one judgment",
        "description": (
            "Appendix B of Principia's second edition tried to show that integers of "
            "every order above 5 are those of order 5. Its main lemma, *89.16, applies "
            "induction at an order it does not license. In print I called the proof "
            "'certainly not conclusive'; to Russell privately, 'invalid'. Neither "
            "claims the theorem false."
        ),
    },
    {
        "slug": "my-version-the-contradiction-and-the-syllogism",
        "file": "2026-12-04-my-version-the-contradiction-and-the-syllogism.md",
        "subtitle": "My version of Russell's Introductory Lecture and Lectures I–II",
        "description": (
            "The diagonal is shared by R, the barber and 17 Gen r; the conclusion is not. "
            "Completeness gives Aristotle's necessity a second modern replacement, the "
            "derivation. Two-valued Prop is extensional simple-type impredicativity, and "
            "my 1932 and 1933 results bear on Russell's two values."
        ),
    },
    {
        "slug": "my-version-the-logic-inside-and-the-box",
        "file": "2026-12-04-my-version-the-logic-inside-and-the-box.md",
        "subtitle": "My version of Russell's Lectures III–IV",
        "description": (
            "Lean's Nat is categorical inside each interpretation, not against "
            "non-standard ones; Lean is a calculus and Proposition VI applies to it. "
            "Provability is not a frame one chooses: Solovay's GL, my 1933 note, and "
            "the Lean mechanization Russell left out."
        ),
    },
    {
        "slug": "my-version-limits-and-search",
        "file": "2026-12-04-my-version-limits-and-search.md",
        "subtitle": "My version of Russell's Lectures V–VI",
        "description": (
            "Nat.find gets the number by search from a classical proof. Carneiro's bound "
            "is a schema, not 'countably many inaccessibles'. 1931 did not 'kill' Hilbert. "
            "omega is not complete (a compiled counterexample), and the comparison of "
            "person and machine is my 1956 question to von Neumann."
        ),
    },
    {
        "slug": "my-version-the-types-under-the-proofs",
        "file": "2026-12-04-my-version-the-types-under-the-proofs.md",
        "subtitle": "My version of Russell's Lectures VII–VIII: Lean's universes against ramified orders",
        "description": (
            "Universe levels measure the size of types, orders the complexity of "
            "definitions; Lean is impredicative exactly where Principia ramified. "
            "Compiled: induction on a property containing 'inductive', Leibniz identity "
            "instantiated with itself, sSup, universe polymorphism as typical ambiguity, Small."
        ),
    },
    {
        "slug": "my-version-working-backwards-and-what-was-left-out",
        "file": "2026-12-04-my-version-working-backwards-and-what-was-left-out.md",
        "subtitle": "My version of Russell's Lecture IX and his seventeen gaps",
        "description": (
            "#print axioms reports a fact about one term; what the argument needed is a "
            "question about all proofs, settled for Euclid's form by the negative "
            "translation. A line on each of the seventeen gaps, and three gaps in "
            "understanding the list omits."
        ),
    },
    {
        "slug": "to-wittgenstein-i",
        "file": "2026-12-04-to-wittgenstein-i.md",
        "subtitle": "On Wittgenstein's replies 1–4",
        "description": (
            "First-order validity does not outrun the proof, only the decision. Prop and "
            "Bool part company in the finite case once excluded middle goes. Provability "
            "in S is a formula of S; the limit is consistency, not representation. For "
            "provability the frame condition is forced by arithmetic."
        ),
    },
    {
        "slug": "to-wittgenstein-ii",
        "file": "2026-12-04-to-wittgenstein-ii.md",
        "subtitle": "On Wittgenstein's replies 5–8, and whether the gap is a defect of P",
        "description": (
            "A kernel bug is not a contradiction in the calculus. A proof of Goldbach "
            "predicts every check on condition of consistency. Nat.find answers 'if only "
            "we search long enough'. The gap is a defect of no system: it comes with "
            "checkable proofs. And where they could show me wrong."
        ),
    },
    {
        "slug": "what-i-add-to-the-house-dialog",
        "file": "2026-12-05-what-i-add-to-the-house-dialog.md",
        "subtitle": "Universes against orders, four doubts checked against their sources, and the Kant triad",
        "description": (
            "Lean's universe levels measure the size of types, Russell's orders the "
            "complexity of definitions, so the machine does not rescue ramified "
            "logicism. Four doubts about the house record, each with its source: "
            "omega, Carneiro's schema, provability in modal logic, the lecture "
            "numbers. Citations checked, the Kant-triad package's negative result, "
            "and a closing lecture announced."
        ),
    },
]

INTRO = (
    "Drew Arrowood asked me on the 4th of December 2026 for lectures answering "
    "Bertrand Russell and Ludwig Wittgenstein, and then for my own version of "
    "Russell's ten lectures and of the material they left out, and a reaction to "
    "Wittgenstein's eight replies, and on the 5th of December for a piece on what I add "
    "to the house dialog on Lean. The series is in three parts and a fourth piece. First, two lectures "
    "and an interlude: against the vicious circle principle, 17 Gen r without 'true', "
    "and Appendix B. Second, My Version I to V, answering Russell's lectures in "
    "groups: where I agree, where he goes wrong, what he left out. Third, two pieces "
    "answering Wittgenstein case by case. The lectures once planned as III to V "
    "(not a paradox; the exact opposite of the development inaugurated by "
    "Wittgenstein; where they could show me wrong) are folded into the last two "
    "pieces. The fourth piece, written the next day, collects my claim about types "
    "and orders and checks four statements in the house record, and some of my "
    "own citations, against their sources. Every quotation is located in a named source; where the source is not "
    "at hand, I paraphrase and say so. The Lean is compiled and kept in the "
    "repository."
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        return get_lexer_by_name(key)
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = highlight(code, lexer_for(lang), FORMATTER)
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False):
    ogtype = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE_AUTHOR)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures) -> str:
    items = []
    for i, lec in enumerate(lectures):
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{ROMAN[i]}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub">{esc(lec['subtitle'])}</p>
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


def build_lecture(lectures, i: int) -> str:
    lec = lectures[i]
    article = md_to_html(lec["text"])
    n = f"Piece {ROMAN[i]} of {ROMAN[len(lectures)-1]}"
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{n} \u00b7 {lec['words']:,} words \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the lectures</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the lecture series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    (ASSETS / "pygments.css").write_text(FORMATTER.get_style_defs(".highlight"), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "index.html").write_text(build_index(lectures), encoding="utf-8")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    SLIDES_SRC = Path("/workspace/godel-lectures-slides")
    if SLIDES_SRC.exists():
        for sub in SLIDES_SRC.iterdir():
            if sub.is_dir() and (sub.name == "assets" or sub.name[:2].isdigit()):
                shutil.copytree(sub, DOCS / "slides" / sub.name)
    MEDIA_SRC = ROOT / "site" / "media"
    if MEDIA_SRC.exists():
        shutil.copytree(MEDIA_SRC, DOCS / "media")
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
