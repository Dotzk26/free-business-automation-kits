"""make_update_pdf.py (Job Progress Updates Kit, made by Jhosua)

Builds a simple progress update PDF: a header, the update text in short sections, and the picked photos
2 per row with captions. Photos are shrunk so the PDF stays email-friendly.

Usage (with the kit's venv Python; needs reportlab and pillow):
  python make_update_pdf.py --spec "<kit>/my-business/jobs/<id>/<date>-pdf.json" --out "<job>/Updates/<id>_<date>_update.pdf"
  python make_update_pdf.py --example > example-spec.json     (prints an example spec)

The spec is JSON:
{
  "business": "Business name", "contact": "one short contact line (no full address)",
  "job": "Job short name", "client": "Client first name", "date": "2026-11-20",
  "title": "Progress update, week of Nov 16",
  "sections": [{"heading": "Done this week", "lines": ["...", "..."]}, ...],
  "photos": [{"file": "full path to a working copy", "caption": "one short line"}, ...],
  "footer": "optional last line"
}
Text comes only from the update Claude wrote from the owner's facts (blocks/P4_write_update.md).
"""
import argparse, json, os, sys, tempfile

try:
    from PIL import Image, ImageOps
    from reportlab.lib.colors import HexColor, white
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfbase.pdfmetrics import stringWidth
    from reportlab.pdfgen import canvas
except ImportError:
    sys.exit("Missing packages. Install in the kit's venv: python -m pip install reportlab pillow")

NAVY, TEAL, BODY, PALE = HexColor("#1F3A5F"), HexColor("#2A9D8F"), HexColor("#374151"), HexColor("#E6F4F1")
W, H = A4
M = 42

EXAMPLE = {
    "business": "Example Builders", "contact": "hello@example.com", "job": "Example kitchen", "client": "Sam",
    "date": "2026-11-20", "title": "Progress update, week of Nov 16",
    "sections": [{"heading": "Done this week", "lines": ["Wall tiles finished behind the sink."]},
                 {"heading": "Next week", "lines": ["Grouting planned for Monday."]},
                 {"heading": "Your decisions", "lines": ["Nothing needed from you this week."]},
                 {"heading": "Schedule", "lines": ["On track."]}],
    "photos": [{"file": "C:/path/to/working-copy.jpg", "caption": "Wall tiles behind the sink"}],
    "footer": "Questions? Just reply to this email."}


def wrap(text, font, size, width):
    out, cur = [], ""
    for wd in str(text).split():
        t = (cur + " " + wd).strip()
        if stringWidth(t, font, size) <= width or not cur:
            cur = t
        else:
            out.append(cur); cur = wd
    if cur: out.append(cur)
    return out or [""]


class Doc:
    def __init__(self, path, spec):
        self.c = canvas.Canvas(path, pagesize=A4)
        self.c.setTitle(spec.get("title", "Progress update"))
        self.c.setAuthor(spec.get("business", ""))
        self.spec = spec; self.page = 0; self.y = 0
        self.tmp = tempfile.mkdtemp(prefix="jpu_")
        self.new_page(first=True)

    def new_page(self, first=False):
        if not first:
            self.footer(); self.c.showPage()
        self.page += 1
        c, s = self.c, self.spec
        hh = 92 if first else 46
        c.setFillColor(NAVY); c.rect(0, H - hh, W, hh, fill=1, stroke=0)
        c.setFillColor(white)
        if first:
            c.setFont("Helvetica-Bold", 20); c.drawString(M, H - 40, s.get("title", "Progress update")[:70])
            c.setFont("Helvetica", 10.5)
            line = "  |  ".join(x for x in [s.get("job", ""), "For " + s["client"] if s.get("client") else "", s.get("date", "")] if x)
            c.drawString(M, H - 62, line[:110])
            c.setFont("Helvetica-Bold", 10.5); c.drawRightString(W - M, H - 40, s.get("business", "")[:40])
            c.setFont("Helvetica", 9); c.drawRightString(W - M, H - 62, s.get("contact", "")[:60])
        else:
            c.setFont("Helvetica-Bold", 11); c.drawString(M, H - 29, (s.get("job", "") + "  |  " + s.get("date", ""))[:90])
            c.setFont("Helvetica", 9); c.drawRightString(W - M, H - 29, s.get("business", "")[:40])
        self.y = H - hh - 26

    def footer(self):
        c = self.c
        c.setFillColor(TEAL); c.rect(0, 0, W, 6, fill=1, stroke=0)
        c.setFillColor(BODY); c.setFont("Helvetica", 8)
        c.drawRightString(W - M, 16, f"Page {self.page}")
        if self.spec.get("footer"):
            c.drawString(M, 16, self.spec["footer"][:110])

    def need(self, h):
        if self.y - h < 40:
            self.new_page()

    def sections(self):
        c = self.c
        for sec in self.spec.get("sections", []):
            lines = []
            for ln in sec.get("lines", []):
                lines.append(wrap(ln, "Helvetica", 10.5, W - 2 * M - 16))
            h = 20 + sum(14 * len(x) + 3 for x in lines)
            self.need(h)
            c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 12); c.drawString(M, self.y, sec.get("heading", ""))
            self.y -= 17
            c.setFont("Helvetica", 10.5); c.setFillColor(BODY)
            for wrapped in lines:
                c.setFillColor(TEAL); c.circle(M + 4, self.y + 3.5, 2, fill=1, stroke=0); c.setFillColor(BODY)
                for k, t in enumerate(wrapped):
                    c.drawString(M + 14, self.y, t); self.y -= 14
                self.y -= 3
            self.y -= 8

    def photos(self):
        ph = self.spec.get("photos", [])
        if not ph:
            return
        c = self.c
        self.need(40)
        c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 12); c.drawString(M, self.y, "Photos"); self.y -= 12
        gap = 14; cw = (W - 2 * M - gap) / 2; ih = cw * 0.75
        for i in range(0, len(ph), 2):
            pair = ph[i:i + 2]
            caps = [wrap(p.get("caption", ""), "Helvetica", 9, cw - 4) for p in pair]
            rowh = ih + 8 + 11 * max(len(x) for x in caps) + 12
            self.need(rowh)
            for k, p in enumerate(pair):
                x = M + k * (cw + gap); top = self.y
                c.setFillColor(PALE); c.rect(x, top - ih, cw, ih, fill=1, stroke=0)
                try:
                    with Image.open(p["file"]) as im:
                        im = ImageOps.exif_transpose(im).convert("RGB")
                        im.thumbnail((1400, 1400))
                        tmp = os.path.join(self.tmp, f"p{i + k}.jpg"); im.save(tmp, "JPEG", quality=78)
                        iw, ihh = im.size
                    sc = min(cw / iw, ih / ihh); dw, dh = iw * sc, ihh * sc
                    c.drawImage(ImageReader(tmp), x + (cw - dw) / 2, top - ih + (ih - dh) / 2, dw, dh)
                except Exception as e:
                    c.setFillColor(BODY); c.setFont("Helvetica", 9)
                    c.drawString(x + 8, top - ih / 2, "Photo could not be opened: " + os.path.basename(str(p.get("file", "")))[:40])
                    print("WARNING: photo not opened:", p.get("file"), type(e).__name__)
                c.setFillColor(BODY); c.setFont("Helvetica", 9)
                for n, t in enumerate(caps[k]):
                    c.drawString(x + 2, top - ih - 12 - 11 * n, t)
            self.y -= rowh

    def save(self):
        self.footer(); self.c.save()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec"); ap.add_argument("--out"); ap.add_argument("--example", action="store_true")
    a = ap.parse_args()
    if a.example:
        print(json.dumps(EXAMPLE, indent=2)); return
    if not a.spec or not a.out:
        ap.error("--spec and --out are required (or use --example)")
    with open(a.spec, encoding="utf-8") as f:
        spec = json.load(f)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    d = Doc(a.out, spec); d.sections(); d.photos(); d.save()
    size = os.path.getsize(a.out) / 1e6
    print(f"saved {a.out} ({d.page} page{'s' if d.page > 1 else ''}, {size:.1f} MB)")
    if size > 8:
        print("WARNING: over 8 MB, may be too big for some email. Use fewer photos.")


if __name__ == "__main__":
    main()
