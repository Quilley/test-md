---
name: internal-doc-design
description: The Mind, Model and Machines look for documents - Pagella and Gillius, black on white, one regular weight, space instead of lines, nothing decorative. Use it whenever you write or restyle any document (Claude Doc, HTML page, report, memo, plan, spec, note, Word file, PDF or slides), even when nobody mentions design, and load it alongside the docs connector or a format skill such as docx, pdf or pptx. Its rules for look and shape override theirs. Skip it for chat replies and code, or when the person asks for another look or a template has to be matched.
---

# Internal doc design

The reading design of mindmodelmachines.com, for documents. A document is a title, a date and text. Anything else has to earn its place.

Where another skill, a connector guide or a format's default disagrees about look or shape, this wins. What the person asks for wins over this.

## Look

- White page, ink #191919. Grey #5d5d5d for the date, table heads and captions; #373737 for quotes. No other colour, no dark mode.
- One weight, regular. Never bold. Size and space make a title; italic for the rare stress.
- Two faces, always both. Serif for what is read (title, text, lists, table cells): Pagella, else Palatino. Sans for what is scanned (section names, date, table heads, captions, list numbers, words in figures): Gillius, else Gill Sans. Reading text is never sans.
- The title is twice the text size, a section name 19/15 of it, small type 13/15. Line height 1.5, about 65 characters a line.
- Space separates: no rules, borders, boxes, callouts, badges, icons or emoji.
- Ragged right, left aligned. No justification, capitals or letter-spacing.
- No logo, cover page, header, footer or table of contents unless asked.

## Shape

1. Title: what it is about, in sentence case.
2. Date (and author only where the format has a byline).
3. The answer in the first sentence, then only what supports it.

Name a section only where a reader would jump to it: one level, a few words. Lists for parallel items, a table for rows and columns, a picture only when the shape is the point. No closing summary or key takeaways. Stop when the content stops.

## Words

Plain words, short sentences, numbers over adjectives. No em dashes (use a hyphen), no rhetorical questions, no "not just X but Y", no "very", "actually" or "really". Text a person wrote goes in as written.

## By format

### Claude Doc

The docs connector says how to make the calls; this says how the doc looks. Right after the doc is created, and before filling it, set both fonts in one call:

```
update(ref={"object":"project","id":"DOC_ID"}, payload={"kind":"patch","patch":[
  {"op":"set","path":["display","textFont"],"value":"serif"},
  {"op":"set","path":["display","headingFont"],"value":"sans"}]})
```

A Claude Doc cannot load Pagella or Gillius, so its serif and sans stand in. It has one face for all headings, so the title is sans there too. Sections are `##`. No bold, colour, highlight or `---`. In a chart or diagram, words are `var(--cds-text-primary)`, marks `var(--cds-chart-muted)`, with no accent colour and no weight above 400. Leave page width and text size alone.

### HTML

Write only the content to `body.html`:

```html
<h1>Title</h1>
<p class="meta">12 December 2026</p>
<p>The answer.</p>
<h2>Section name</h2>
<p>Text with a <a href="https://example.com">link</a>.</p>
<div class="wide"><table><tr><th>Item</th><th>Cost</th></tr><tr><td>Fonts</td><td>0</td></tr></table></div>
```

Then build it, where `SKILL_DIR` is this skill's folder:

```sh
python3 SKILL_DIR/build.py body.html out.html
```

The result is one offline file with the fonts inside. Write no CSS, styles or scripts of your own. A figure is `<figure>` holding an SVG and a `<figcaption>`: draw it at most 360 wide with 14px text, in ink and greys.

If you cannot run code, paste `page.css` into a `<style>` tag and put the content inside `<main>`; Palatino and Gill Sans stand in.

### PDF

Build the HTML and print it.

### Word, slides, spreadsheets, anything else

Text in Palatino Linotype 11pt at 1.5 spacing, title 22pt. Section names in Gill Sans MT 14pt; date, table heads and captions in Gill Sans MT 9.5pt, #5d5d5d. Ink #191919. No bold, theme colours, fills or borders. Slides: text 20pt, title 40pt, one idea a slide.

## Before handing over

Look at the result once. Cut anything bold, coloured, boxed or said twice.
