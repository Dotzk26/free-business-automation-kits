"""photo_check.py (Job Progress Updates Kit, made by Jhosua)

Scores site photos for brightness and sharpness and makes smaller working copies for Claude to look at.
Originals are never changed, moved or deleted.

Usage (with the kit's venv Python):
  python photo_check.py "<job folder>/Photos" --out "<kit>/my-business/work/<job id>/<date>" [--since YYYY-MM-DD] [--convert]

  --since    only photos with a file date (or photo date) on or after this day
  --convert  also try HEIC/HEIF files (needs: pip install pillow-heif)

Writes <out>/photo_scores.csv and one JPG working copy per photo (2000 px on the long side at most).
Scores are a helper only. Claude still looks at every photo before picking it (blocks/P3_pick_best_photos.md).
  brightness: 0 (black) to 255 (white). Under about 60 is usually too dark for a client.
  sharpness:  higher is sharper. Compare photos of the same job with each other; very low means blurry or shaky.
"""
import argparse, csv, datetime, os, sys

try:
    from PIL import Image, ImageFilter, ImageOps, ImageStat
except ImportError:
    sys.exit("Pillow is missing. Install it in the kit's venv: python -m pip install pillow")

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}
SKIP_DIRS = {"not for client"}


def photo_date(path, im):
    """EXIF DateTimeOriginal if present, else the file's modified time"""
    try:
        exif = im.getexif()
        raw = exif.get_ifd(0x8769).get(36867) or exif.get(306)
        if raw:
            return datetime.datetime.strptime(str(raw)[:19], "%Y:%m:%d %H:%M:%S"), "photo"
    except Exception:
        pass
    return datetime.datetime.fromtimestamp(os.path.getmtime(path)), "file"


def scores(im):
    g = ImageOps.grayscale(im)
    g.thumbnail((800, 800))
    bright = ImageStat.Stat(g).mean[0]
    edges = g.filter(ImageFilter.FIND_EDGES)
    sharp = ImageStat.Stat(edges).var[0]
    return round(bright, 1), round(sharp, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--out", required=True)
    ap.add_argument("--since")
    ap.add_argument("--convert", action="store_true")
    a = ap.parse_args()
    if a.convert:
        try:
            from pillow_heif import register_heif_opener
            register_heif_opener()
        except ImportError:
            print("pillow-heif is not installed; HEIC files will be listed as 'cannot open'.")
    since = datetime.datetime.strptime(a.since, "%Y-%m-%d") if a.since else None
    os.makedirs(a.out, exist_ok=True)
    rows = []
    for root, dirs, files in os.walk(a.folder):
        dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS]
        for fn in sorted(files):
            if os.path.splitext(fn)[1].lower() not in IMG_EXT:
                continue
            src = os.path.join(root, fn)
            rel = os.path.relpath(src, a.folder)
            row = {"file": rel, "date": "", "date_from": "", "width": "", "height": "",
                   "brightness": "", "sharpness": "", "working_copy": "", "note": ""}
            try:
                with Image.open(src) as im:
                    im = ImageOps.exif_transpose(im)
                    when, src_kind = photo_date(src, im)
                    row["date"], row["date_from"] = when.strftime("%Y-%m-%d %H:%M"), src_kind
                    if since and when < since:
                        continue
                    row["width"], row["height"] = im.size
                    rgb = im.convert("RGB")
                    row["brightness"], row["sharpness"] = scores(rgb)
                    rgb.thumbnail((2000, 2000))
                    name = rel.replace(os.sep, "__")
                    dst = os.path.join(a.out, os.path.splitext(name)[0] + ".jpg")
                    rgb.save(dst, "JPEG", quality=85)
                    row["working_copy"] = dst
                    notes = []
                    if row["brightness"] < 60: notes.append("dark")
                    if row["brightness"] > 235: notes.append("very bright")
                    row["note"] = ", ".join(notes)
            except Exception as e:
                row["note"] = "cannot open: " + type(e).__name__
            rows.append(row)
    if rows:
        sh = sorted(r["sharpness"] for r in rows if r["sharpness"] != "")
        if sh:
            low = sh[len(sh) // 4]  # bottom quarter of this batch
            for r in rows:
                if r["sharpness"] != "" and r["sharpness"] <= low and len(sh) >= 4:
                    r["note"] = (r["note"] + ", " if r["note"] else "") + "softest quarter of this batch"
    out_csv = os.path.join(a.out, "photo_scores.csv")
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["file"])
        w.writeheader(); w.writerows(rows)
    ok = sum(1 for r in rows if r["working_copy"])
    print(f"{len(rows)} photos found, {ok} working copies made. Scores: {out_csv}")
    for r in rows:
        print(f"  {r['file']}: brightness {r['brightness']}, sharpness {r['sharpness']} {('(' + r['note'] + ')') if r['note'] else ''}")


if __name__ == "__main__":
    main()
