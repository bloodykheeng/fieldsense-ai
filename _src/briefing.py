"""Write briefing.html from BRIEFING.md, so the presenter's briefing has one source.

Handles the Markdown the briefing uses: headings, paragraphs, lists, tables, blockquotes, code blocks, links,
bold, italics and inline code. Heading ids follow GitHub's rules so the contents links work in both places.
"""
from __future__ import annotations

import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """
  :root {
    --bg:#F5F6FA; --card:#FFFFFF; --ink:#1B1C3A; --ink2:#4B4D6B; --muted:#6E7190; --line:#E4E5EF;
    --brand:#044994; --brand-bg:#E6EEF7; --yellow:#F18514; --yellow-ink:#A65400; --yellow-bg:#FDEEDD;
    --code-bg:#032B57; --code-ink:#E6EEF7;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg:#0B1424; --card:#131F33; --ink:#EAF2F5; --ink2:#C3D0E0; --muted:#94A6BD; --line:#24344D;
      --brand:#8DB8F0; --brand-bg:#12284A; --yellow:#F18514; --yellow-ink:#F7A54A; --yellow-bg:#2E2010;
      --code-bg:#071A33; --code-ink:#E6EEF7;
    }
  }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--ink); font:16px/1.6 "Segoe UI", system-ui, sans-serif; }
  .top { background:#032B57; color:#fff; }
  .top .in { max-width:960px; margin:0 auto; padding:28px 16px 30px; }
  .brand { display:flex; align-items:center; gap:10px; font-weight:800; font-size:24px; }
  .brand b { color:#F18514; }
  .tag { display:inline-block; margin-top:14px; font-size:12px; font-weight:700; letter-spacing:.08em;
         text-transform:uppercase; color:#032B57; background:#F18514; border-radius:999px; padding:2px 10px; }
  .wrap { max-width:960px; margin:0 auto; padding:8px 16px 80px; }
  h1 { font-size:32px; line-height:1.2; margin:10px 0 0; color:#fff; }
  h2 { font-size:22px; margin:44px 0 12px; padding-top:10px; border-top:1px solid var(--line); }
  h3 { font-size:17px; margin:22px 0 6px; }
  p { margin:8px 0; color:var(--ink2); }
  a { color:var(--brand); font-weight:600; }
  strong { color:var(--ink); }
  ul, ol { color:var(--ink2); padding-left:22px; }
  li { margin:4px 0; }
  hr { display:none; }
  blockquote { margin:14px 0; background:var(--brand-bg); border-radius:12px; padding:12px 18px; }
  blockquote p { color:var(--ink); }
  .toc a { display:inline-block; font-size:13.5px; background:var(--card); border:1px solid var(--line);
           border-radius:999px; padding:3px 12px; margin:3px 2px; text-decoration:none; color:var(--ink);
           font-weight:500; }
  .table { overflow-x:auto; margin:12px 0; border:1px solid var(--line); border-radius:12px; background:var(--card); }
  table { width:100%; border-collapse:collapse; font-size:14.5px; }
  th, td { text-align:left; vertical-align:top; padding:9px 12px; border-bottom:1px solid var(--line); }
  th { font-size:12px; text-transform:uppercase; letter-spacing:.05em; color:var(--muted); background:var(--bg); }
  tr:last-child td { border-bottom:0; }
  td { color:var(--ink2); }
  pre { background:var(--code-bg); color:var(--code-ink); border-radius:12px; padding:14px 16px; overflow-x:auto;
        font:12.5px/1.5 Consolas, "Cascadia Mono", monospace; }
  code { font-family:Consolas, "Cascadia Mono", monospace; font-size:.92em; background:var(--brand-bg);
         padding:1px 5px; border-radius:5px; }
  pre code { background:none; padding:0; }
  @media (max-width:640px) { h1 { font-size:26px; } body { font-size:15.5px; } }
"""

# The mark: the same vectors as _src/kit.py triangle().
MARK = ('<svg width="30" height="30" viewBox="0 0 36 36" aria-hidden="true"><rect width="36" height="36" rx="9" fill="#044994"/><path d="M14 30.5 C14 30.5 6 22.4 6 16 A8 8 0 1 1 22 16 C22 22.4 14 30.5 14 30.5 Z" fill="#FFFFFF"/><circle cx="14" cy="16" r="3.3" fill="#F18514"/><path d="M22.55 8.30 A11.5 11.5 0 0 1 24.15 21.40" fill="none" stroke="#F18514" stroke-width="2.5" stroke-linecap="round"/><path d="M26.26 4.96 A16.5 16.5 0 0 1 28.57 23.75" fill="none" stroke="#F18514" stroke-width="2.5" stroke-linecap="round"/></svg>')


def slug(text):
    t = re.sub(r"<[^>]+>", "", text).lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r'(?<!["=>])(https://[^\s<]+[^\s<.,)])', r'<a href="\1">\1</a>', t)
    return t


def convert(md):
    lines = md.split("\n")
    out, i, title = [], 0, ""
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif ln.startswith("# "):
            title = ln[2:].strip()
            i += 1
        elif re.match(r"#{2,3} ", ln):
            level = len(ln.split(" ")[0])
            text = ln[level + 1:].strip()
            out.append(f'<h{level} id="{slug(text)}">{inline(text)}</h{level}>')
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            t = "<div class=\"table\"><table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + \
                "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(t + "</tbody></table></div>")
        elif ln.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].strip())
                i += 1
            paras = [p for p in "\n".join(block).split("\n\n") if p.strip()]
            out.append("<blockquote>" + "".join(f"<p>{inline(' '.join(p.split()))}</p>" for p in paras) +
                       "</blockquote>")
        elif re.match(r"(- |\d+\. )", ln):
            ordered = bool(re.match(r"\d+\. ", ln))
            items = []
            while i < len(lines) and re.match(r"(- |\d+\. )", lines[i]):
                item = re.sub(r"^(- |\d+\. )", "", lines[i])
                i += 1
                # An item wrapped over several indented lines is one item.
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    item += " " + lines[i].strip()
                    i += 1
                items.append(item)
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        elif ln.strip() == "---":
            i += 1
        elif not ln.strip():
            i += 1
        else:
            para = [ln]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|\||>|- |\d+\. |```|---)", lines[i]):
                para.append(lines[i])
                i += 1
            text = " ".join(para)
            cls = ' class="toc"' if text.startswith("**Contents:**") else ""
            if cls:
                text = text.replace(" · ", " ")
            out.append(f"<p{cls}>{inline(text)}</p>")
    return title, "\n".join(out)


def main():
    md = open(os.path.join(ROOT, "BRIEFING.md"), encoding="utf-8").read()
    title, body = convert(md)
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FieldSense AI Presenter Briefing</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#044994">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="description" content="For FieldSense AI presenters: how the product works, how to drive the prototype, what to say, what to promise.">
<meta property="og:title" content="FieldSense AI: presenter's briefing">
<meta property="og:description" content="The pitch, the walkthrough script, what you can promise, and the questions to ask.">
<meta property="og:image" content="https://sales-core-field-force.vercel.app/og-image.png">
<style>{CSS}</style>
</head>
<body>
<div class="top"><div class="in">
<div class="brand">{MARK}<span>FieldSense <b>AI</b></span></div>
<h1>{html.escape(title.replace("FieldSense AI ", ""))}</h1>
<span class="tag">For presenters · not for clients</span>
</div></div>
<div class="wrap">
{body}
</div>
</body>
</html>
"""
    open(os.path.join(ROOT, "briefing.html"), "w", encoding="utf-8").write(page)
    print("briefing.html", len(page) // 1024, "KB")


if __name__ == "__main__":
    main()
