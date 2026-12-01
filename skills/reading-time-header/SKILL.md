---
name: reading-time-header
description: Adds and keeps updated a reading-time and word-count line at the top of any document Claude writes or revises (Docs artifacts, Markdown, HTML pages, Word files).
---

# Reading time header

Every document gets an honest "how long will this take to read" line at the top. The reader sees what they are signing up for, and the writer sees the cost of length before sharing. The line stays in the shared version on purpose.

## When to apply

Apply whenever you create or revise a document-like output of 200 words or more:
- Docs artifacts, Markdown files, hand-built HTML pages, Word (.docx) files
- Memos, reports, proposals, PRDs, specs, briefs, write-ups, guides

Skip: slides, spreadsheets, dashboards, code files, chat replies, and drafts the user will paste elsewhere (emails, Slack messages). Skip any document where the user has asked for no header.

## How to count

Count the final text you are about to publish, not an earlier draft. Save this script to a file once per session (for example `count_words.py` in your working directory), then run it on the document file or pipe its text in:

```python
import html, math, re, sys
# Usage: python3 count_words.py [file] [--wpm N]   (reads stdin if no file)
args = sys.argv[1:]
WPM = 200
if "--wpm" in args:
    i = args.index("--wpm"); WPM = max(1, int(args[i + 1])); del args[i:i + 2]
text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
text = re.sub(r"<!-- reading-time:start -->.*?<!-- reading-time:end -->", " ", text, flags=re.S)
text = re.sub(r"^[>\s*_]*⏱[^\n]*\n?", "", text, flags=re.M)
text = re.sub(r"\A---\n.*?\n---\n", " ", text, flags=re.S)
text = re.sub(r"```.*?```", " ", text, flags=re.S)
text = re.sub(r"<(script|style)\b.*?</\1>", " ", text, flags=re.S | re.I)
text = re.sub(r"<[^>]+>", " ", text)
text = re.sub(r"\]\([^)]*\)", "]", text)
text = re.sub(r"https?://\S+", " ", text)
text = html.unescape(text)
words = re.findall(r"[^\W_]+(?:['’.,\-][^\W_]+)*", text)
n = len(words)
print(f"words={n} minutes={max(1, math.ceil(n / WPM))}")
```

It prints `words=<n> minutes=<m>`. If the user or their organization has stated a different reading speed, add `--wpm <number>`.

Rules the script follows (apply them by hand if you cannot run code):
- Exclude the existing header, YAML frontmatter, code blocks, HTML tags, scripts and styles, and raw URLs.
- Include headings, body text, lists and table cells.
- Reading speed is 200 words per minute, the pace of careful reading that business documents need (not skimming). Round minutes up, minimum 1. Example: 800 words = 4 min.
- For a .docx, extract the text first (for example with pandoc or python-docx), then count.

## The header

One line, placed directly under the document title. If there is no title, put it first (after any YAML frontmatter). Write it in the document's language with that language's number format:

- English: `⏱ 7 min read · 1,380 words`
- Turkish: `⏱ 7 dk okuma · 1.380 kelime`
- Other languages: translate the same two parts naturally.

Format by output:

**Markdown**
```
<!-- reading-time:start -->
> ⏱ **7 min read** · 1,380 words
<!-- reading-time:end -->
```

**HTML page**
```
<!-- reading-time:start -->
<p class="reading-time" style="font-size:0.9em;opacity:0.75;margin:0.25em 0 1.5em">⏱ <strong>7 min read</strong> · 1,380 words</p>
<!-- reading-time:end -->
```

**Docs artifact**: a short paragraph directly under the title, starting with ⏱, styled small or muted if the type allows. No HTML comments.

**Word file**: the first paragraph after the title, starting with ⏱, in a smaller muted style.

## On every revision

- Recount the full revised document and replace the existing header in place. Find it by the `reading-time` markers or by the paragraph that starts with ⏱.
- Never leave two headers. Never leave a stale count.
- If the user deleted the header or asked to drop it for this document, do not add it back.

## The nudge

The point of the header is to make length visible so writers shorten on their own. Compare the reading time to a target:

1. A target the user or their organization has stated always wins.
2. Otherwise use these defaults: status updates, memos and one-pagers 3 min; proposals, reports, PRDs and specs 10 min; everything else 5 min.

If the document is over its target, add one line to your reply after delivering it, for example:

> This runs 14 min, over the usual 5 min for a memo. Want a 5-minute version, or a TL;DR at the top?

Rules for the nudge:
- Say it once per document per conversation. Mention it again only if a revision makes the document noticeably longer.
- Never shorten or cut content unless the user asks.
- Keep the header itself neutral (time and words only). The target comparison goes in your reply, not in the document.
- If the user asks for a shorter version, aim for the target time and update the header to match.
