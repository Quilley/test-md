#!/usr/bin/env python3
"""python3 build.py body.html out.html: wrap a document's content in the design, fonts inside."""
import base64
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
source, out = sys.argv[1:3]
body = Path(source).read_text(encoding="utf-8")
h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S) or sys.exit("The content needs an <h1> title.")
title = re.sub(r"<[^>]+>", "", h1[1]).strip()


def inline(font):
    data = base64.b64encode((here / font[1]).read_bytes()).decode("ascii")
    return f"url(data:font/woff2;base64,{data})"


css = re.sub(r'url\("(fonts/[^"]+)"\)', inline, (here / "page.css").read_text(encoding="utf-8"))
Path(out).write_text(
    '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    f"<title>{title}</title>\n<style>\n{css}</style>\n<main>\n{body}</main>\n</html>\n",
    encoding="utf-8",
)
print(Path(out).resolve())
