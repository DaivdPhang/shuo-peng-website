from html.parser import HTMLParser
from pathlib import Path
import base64
import binascii
import json

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "public" / "index.html"
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}

class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.ids, self.links, self.images = [], [], [], []
        self.sections, self.title, self.h1 = [], 0, 0
    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag not in VOID: self.stack.append(tag)
        if "id" in attr: self.ids.append(attr["id"])
        if tag == "a": self.links.append(attr)
        if tag == "img": self.images.append(attr)
        if tag == "section": self.sections.append(attr.get("id"))
        if tag == "title": self.title += 1
        if tag == "h1": self.h1 += 1
        if tag == "script": assert attr.get("type") == "application/ld+json", "Unexpected executable script"
    def handle_endtag(self, tag):
        if tag not in VOID:
            assert self.stack and self.stack.pop() == tag, "Unbalanced HTML: " + tag

text = PAGE.read_text(encoding="utf-8")
assert text.lstrip().lower().startswith("<!doctype html>")
audit = PageAudit()
audit.feed(text)
assert not audit.stack, "Unclosed HTML elements"
assert audit.title == 1 and audit.h1 == 1, "Expected one page title and one main heading"
assert len(audit.ids) == len(set(audit.ids)), "Duplicate element IDs"
assert audit.sections.index("online") < audit.sections.index("activities"), "Activity section order changed"
for link in audit.links:
    href = link.get("href", "")
    assert href, "Empty link"
    if href.startswith("#"):
        assert href[1:] in audit.ids, "Missing anchor: " + href
        assert link.get("target") == "_self", "Section navigation must stay on the page"
    else:
        assert href.startswith(("https://", "http://", "mailto:")), "Unexpected link scheme"
        assert link.get("target") == "_blank", "External links must open separately"
        assert {"noopener", "noreferrer"} <= set(link.get("rel", "").split())
for img in audit.images:
    assert "alt" in img, "Missing image alternative text"
    src = img.get("src", "")
    assert src.startswith("data:image/") and ";base64," in src, "Unexpected image dependency"
    try: assert base64.b64decode(src.split(",", 1)[1], validate=True)
    except binascii.Error as error: raise AssertionError("Invalid embedded image") from error
assert "democratic-party-of-china/id6843531420?see-all=books" in text, "Apple Books link regressed"
assert "纪念白纸运动四周年 在沙漠中浇筑自由" in text, "Latest synced article missing"
print(json.dumps({"status":"passed","bytes":PAGE.stat().st_size,"links":len(audit.links),"images":len(audit.images),"sections":len(audit.sections)}, ensure_ascii=False))
