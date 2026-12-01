# Reading Time Header

Long documents get skimmed, or not read at all. This plugin puts an honest reading-time and word-count line at the top of every document Claude writes, so readers know what they are signing up for and writers see the cost of length before they share.

```
⏱ 7 min read · 1,380 words
```

## What it does

- **Adds a header** directly under the title of any document of 200 words or more: Docs artifacts, Markdown files, HTML pages and Word files. The line is written in the document's language (for example, Turkish documents get `⏱ 7 dk okuma · 1.380 kelime`).
- **Keeps it current.** On every revision Claude recounts the whole document and replaces the line in place, so there is never a stale count or a second header.
- **Nudges, never cuts.** If a document runs over a sensible target (3 min for memos and status updates, 10 min for proposals, reports and specs, 5 min for everything else), Claude mentions it once in the chat and offers a shorter version or a TL;DR. It never shortens anything unless you ask. The header in the document stays neutral.

The header stays in the shared version on purpose: when everyone in a team sees "18 min read" at the top, shorter documents become the norm.

## How the count works

Reading speed is 200 words per minute, the pace of careful reading that business documents need. Minutes round up, minimum 1. The count skips the header itself, YAML frontmatter, code blocks, HTML markup and raw URLs.

You can change the defaults in plain language, for example "use 230 words per minute" or "our memo target is 2 minutes". A target you or your organization states always wins over the built-in defaults.

To turn the header off for a document, delete it or ask Claude to drop it. Claude will not add it back to that document.

## Usage

There is nothing to run. Once the plugin is added, the skill applies automatically whenever Claude creates or revises a document. Slides, spreadsheets, dashboards, code and short chat drafts (emails, Slack messages) are skipped.

## What it runs and what it accesses

- The plugin contains only instructions (Markdown) and an icon. It ships no executable files.
- `SKILL.md` includes a short Python snippet that Claude saves and runs in its own sandbox to count the words in the document it is writing. The snippet reads only that document's text, uses only the Python standard library, and makes no network calls.
- The plugin sends no data anywhere, stores nothing, and uses no connectors or credentials.

## License

MIT. See [LICENSE](LICENSE).
