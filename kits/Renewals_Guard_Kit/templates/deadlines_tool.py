"""deadlines_tool.py: reads and updates the Renewals Guard deadlines sheet safely (Renewals Guard Kit by Jhosua).

Claude copies this file to my-business/guard/ in setup and runs it with the kit's Python (my-business/.venv, openpyxl).
openpyxl reads formulas, not their results, so this tool works out Act by, Days left, Status and Cost per year itself,
with exactly the same rules as the sheet's formulas.

Commands (SHEET = full path to the .xlsx):
  status  SHEET [--today YYYY-MM-DD] [--days N]        rows as JSON, soonest first (N: only rows with act-by within N days, plus problems)
  add     SHEET --json '{"Item": "...", ...}'          adds a row in the first empty line (never overwrites); gives the next ID
  update  SHEET --id D-003 --json '{"Notes": "..."}'   changes input cells of one row; formula cells are refused
          (Verified by owner, Handled this term and Owner's plan also need --owner-words "the owner's exact words")
  please  SHEET --json '{"Item or document": "...", "What's unclear": "...", ...}'   adds a Please check line
  ics     SHEET --out FILE.ics [--ids D-001,D-004] [--include-unverified]   calendar file with the 60/30/7 day reminders
  log-reminder SHEET --id D-001 --date YYYY-MM-DD --days 30 --where "Google Calendar" --approved "OK reminders"
It never deletes rows, never touches money, and refuses to write while Excel has the file open."""
import sys, os, json, shutil, datetime, argparse
from openpyxl import load_workbook

FIRST = 5
INPUT_OK = {"ID", "Item", "Type", "Issuer or vendor", "Ref (last 4 only)", "Expiry or renewal date", "Auto-renews?",
            "Notice period (days)", "Cost per term", "Billing cycle", "Who handles", "Source document", "Page or clause",
            "Reminders set", "Notes"}
OWNER_ONLY = {"Owner's plan", "Verified by owner", "Handled this term"}
DATE_COLS = {"Expiry or renewal date"}
MULT = {"Monthly": 12, "Quarterly": 4, "Yearly": 1, "Every 2 years": 0.5}


def die(msg):
    print(json.dumps({"error": msg})); sys.exit(1)


def to_date(v):
    if v is None or v == "": return None
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    try: return datetime.date.fromisoformat(str(v)[:10])
    except ValueError: die(f"not a date in YYYY-MM-DD: {v!r}")


def settings(wb, today_arg=None):
    s = wb["Start"]
    t = to_date(today_arg) if today_arg else (to_date(s["B7"].value) if not str(s["B7"].value).startswith("=") else datetime.date.today())
    bands = []
    for k, dflt in (("B8", 60), ("B9", 30), ("B10", 7)):
        v = s[k].value; bands.append(int(v) if isinstance(v, (int, float)) else dflt)
    return t, bands, (s["B5"].value or "")


def headers(ws):
    h = {}
    for c in ws[4]:
        if c.value: h[str(c.value).strip()] = c.column
    for need in ("ID", "Item", "Expiry or renewal date", "Status"):
        if need not in h: die(f"column '{need}' not found in row 4 of the Deadlines tab")
    return h


def compute(row, today, bands):
    exp = to_date(row.get("Expiry or renewal date")); n = row.get("Notice period (days)")
    act = exp - datetime.timedelta(days=n) if exp and isinstance(n, (int, float)) else exp
    left = (act - today).days if act else None
    if not row.get("Item"): st = ""
    elif not exp: st = "Missing date"
    elif row.get("Handled this term") == "Yes": st = "Handled"
    elif left < 0: st = "Overdue"
    elif row.get("Verified by owner") != "Yes": st = "Check date"
    elif left <= bands[2]: st = "Act now"
    elif left <= bands[1]: st = "Due soon"
    elif left <= bands[0]: st = "Coming up"
    else: st = "OK"
    cost, cyc = row.get("Cost per term"), row.get("Billing cycle")
    per_year = round(cost * MULT[cyc], 2) if isinstance(cost, (int, float)) and cyc in MULT else None
    return act, left, st, per_year


def rows(ws, h):
    out = []
    for r in range(FIRST, ws.max_row + 1):
        d = {}
        for name, col in h.items():
            v = ws.cell(row=r, column=col).value
            if isinstance(v, str) and v.startswith("="): continue
            d[name] = v
        if d.get("Item") in (None, ""): continue
        d["_row"] = r; out.append(d)
    return out


def lock_check(path):
    lock = os.path.join(os.path.dirname(path), "~$" + os.path.basename(path))
    if os.path.exists(lock): die("the sheet is open in Excel (lock file found). Ask the owner to close it, then try again.")


def backup(path):
    folder = os.path.join(os.path.dirname(path), "backups"); os.makedirs(folder, exist_ok=True)
    stem = os.path.splitext(os.path.basename(path))[0]
    b = os.path.join(folder, f"{stem}-backup-{datetime.date.today().isoformat()}.xlsx")
    if not os.path.exists(b): shutil.copy2(path, b)
    return b


def put(ws, r, col, name, val):
    c = ws.cell(row=r, column=col)
    if isinstance(c.value, str) and c.value.startswith("="): die(f"'{name}' is a formula column; not changed")
    if name in DATE_COLS and val not in (None, ""): val = to_date(val)
    if name == "Ref (last 4 only)" and val: val = str(val)[-4:]
    if name == "Notice period (days)" and val not in (None, ""): val = int(val)
    if name == "Cost per term" and val not in (None, ""): val = float(val)
    c.value = val if val != "" else None


def cmd_status(a):
    wb = load_workbook(a.sheet); ws = wb["Deadlines"]; h = headers(ws); today, bands, cur = settings(wb, a.today)
    res = []
    for d in rows(ws, h):
        act, left, st, py = compute(d, today, bands)
        if a.days is not None and st not in ("Missing date", "Check date", "Overdue") and (left is None or left > a.days or st == "Handled"): continue
        res.append({"row": d["_row"], "id": d.get("ID"), "item": d.get("Item"), "type": d.get("Type"), "issuer": d.get("Issuer or vendor"),
                    "expiry": str(to_date(d.get("Expiry or renewal date")) or ""), "notice_days": d.get("Notice period (days)"),
                    "act_by": str(act or ""), "days_left": left, "status": st, "auto_renews": d.get("Auto-renews?"),
                    "cost_per_year": py, "plan": d.get("Owner's plan"), "who": d.get("Who handles"), "source": d.get("Source document"),
                    "page": d.get("Page or clause"), "verified": d.get("Verified by owner") == "Yes", "reminders": d.get("Reminders set"),
                    "notes": d.get("Notes")})
    order = {"Overdue": 0, "Act now": 1, "Missing date": 2, "Check date": 3, "Due soon": 4, "Coming up": 5, "OK": 6, "Handled": 7}
    res.sort(key=lambda x: (order.get(x["status"], 9), x["act_by"] or "9999"))
    print(json.dumps({"today": str(today), "currency": cur, "bands": bands, "rows": res}, indent=1, default=str))


def cmd_add(a):
    lock_check(a.sheet); data = json.loads(a.json)
    bad = [k for k in data if k not in INPUT_OK]
    if bad: die(f"these fields can't be set with add: {bad} (owner-only or formula columns)")
    if not data.get("Item"): die("Item is required")
    wb = load_workbook(a.sheet); ws = wb["Deadlines"]; h = headers(ws)
    existing = rows(ws, h)
    for d in existing:
        if str(d.get("Item")).strip().lower() == str(data["Item"]).strip().lower() and str(to_date(d.get("Expiry or renewal date"))) == str(to_date(data.get("Expiry or renewal date"))):
            die(f"looks like a duplicate of {d.get('ID')} (same item and date); not added")
    r = FIRST
    while ws.cell(row=r, column=h["Item"]).value not in (None, ""): r += 1
    if "ID" not in data:
        nums = [int(str(d["ID"])[2:]) for d in existing if str(d.get("ID", "")).startswith("D-") and str(d["ID"])[2:].isdigit()]
        data["ID"] = f"D-{(max(nums) + 1) if nums else 1:03d}"
    b = backup(a.sheet)
    for k, v in data.items(): put(ws, r, h[k], k, v)
    wb.save(a.sheet); print(json.dumps({"added": data["ID"], "row": r, "backup": b}))


def cmd_update(a):
    lock_check(a.sheet); data = json.loads(a.json)
    bad = [k for k in data if k not in INPUT_OK | OWNER_ONLY]
    if bad: die(f"these fields can't be changed: {bad}")
    if any(k in OWNER_ONLY for k in data) and not a.owner_words: die("Owner's plan, Verified by owner and Handled this term need --owner-words with the owner's exact words")
    wb = load_workbook(a.sheet); ws = wb["Deadlines"]; h = headers(ws)
    hit = [d for d in rows(ws, h) if str(d.get("ID")) == a.id]
    if len(hit) != 1: die(f"ID {a.id} found {len(hit)} times")
    r = hit[0]["_row"]; b = backup(a.sheet)
    if "Expiry or renewal date" in data and "Verified by owner" not in data and hit[0].get("Verified by owner") == "Yes":
        data["Verified by owner"] = ""        # a changed date needs the owner to verify again
    for k, v in data.items(): put(ws, r, h[k], k, v)
    if a.owner_words and "Notes" in h:
        old = ws.cell(row=r, column=h["Notes"]).value or ""
        ws.cell(row=r, column=h["Notes"]).value = (old + " | " if old else "") + f"{datetime.date.today()}: owner said \"{a.owner_words}\""
    wb.save(a.sheet); print(json.dumps({"updated": a.id, "row": r, "fields": list(data), "backup": b}))


def cmd_please(a):
    lock_check(a.sheet); data = json.loads(a.json)
    wb = load_workbook(a.sheet); ws = wb["Please check"]
    h = {str(c.value).strip(): c.column for c in ws[4] if c.value}
    bad = [k for k in data if k not in h or k in ("#", "Date added")]
    if bad: die(f"unknown Please check fields: {bad}")
    r = FIRST
    while any(ws.cell(row=r, column=c).value not in (None, "") for c in h.values()): r += 1
    b = backup(a.sheet)
    ws.cell(row=r, column=h["#"]).value = r - FIRST + 1
    ws.cell(row=r, column=h["Date added"]).value = datetime.date.today(); ws.cell(row=r, column=h["Date added"]).number_format = "yyyy-mm-dd"
    for k, v in data.items(): ws.cell(row=r, column=h[k]).value = v
    wb.save(a.sheet); print(json.dumps({"please_check_line": r - FIRST + 1, "backup": b}))


def esc(t):
    return str(t or "").replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def cmd_ics(a):
    wb = load_workbook(a.sheet); ws = wb["Deadlines"]; h = headers(ws); today, bands, cur = settings(wb)
    ids = set(a.ids.split(",")) if a.ids else None
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Jhosua//Renewals Guard Kit//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"]
    made = []
    for d in rows(ws, h):
        if ids and str(d.get("ID")) not in ids: continue
        act, left, st, py = compute(d, today, bands)
        if not act or st in ("Handled", "Missing date"): continue
        unverified = d.get("Verified by owner") != "Yes"
        if unverified and not a.include_unverified: continue
        for b in bands:
            day = act - datetime.timedelta(days=b)
            if day < today: continue
            nxt = day + datetime.timedelta(days=1)
            title = f"{'UNVERIFIED ' if unverified else ''}Renewal: {d.get('Item')} (act by {act}, {b} days)"
            desc = (f"Issuer: {d.get('Issuer or vendor') or ''}. Expiry: {to_date(d.get('Expiry or renewal date'))}. "
                    f"Notice period: {d.get('Notice period (days)') or 'none in sheet'} days. Source: {d.get('Source document') or ''} {d.get('Page or clause') or ''}. "
                    "Check the date in your document. Claude never renews, pays or cancels; you do.")
            lines += ["BEGIN:VEVENT", f"UID:{d.get('ID')}-{b}-{act.isoformat()}@renewals-guard", f"DTSTAMP:{stamp}",
                      f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}", f"DTEND;VALUE=DATE:{nxt.strftime('%Y%m%d')}",
                      f"SUMMARY:{esc(title)}", f"DESCRIPTION:{esc(desc)}", "TRANSP:TRANSPARENT",
                      "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(title)}", "TRIGGER:PT9H", "END:VALARM", "END:VEVENT"]
            made.append({"id": d.get("ID"), "item": d.get("Item"), "date": str(day), "days_before": b, "unverified": unverified})
    lines.append("END:VCALENDAR")
    folded = []
    for ln in lines:
        while len(ln.encode("utf-8")) > 74:
            cut = 74
            while len(ln[:cut].encode("utf-8")) > 74: cut -= 1
            folded.append(ln[:cut]); ln = " " + ln[cut:]
        folded.append(ln)
    with open(a.out, "w", encoding="utf-8", newline="") as f: f.write("\r\n".join(folded) + "\r\n")
    print(json.dumps({"file": a.out, "events": made}, indent=1))


def cmd_log(a):
    lock_check(a.sheet); wb = load_workbook(a.sheet); ws = wb["Reminders log"]
    r = FIRST
    while ws.cell(row=r, column=1).value not in (None, ""): r += 1
    hit = [d for d in rows(wb["Deadlines"], headers(wb["Deadlines"])) if str(d.get("ID")) == a.id]
    item = hit[0].get("Item") if hit else ""
    vals = [datetime.date.today(), a.id, item, to_date(a.date), a.days, a.where, a.approved]
    for i, v in enumerate(vals, start=1):
        c = ws.cell(row=r, column=i); c.value = v
        if i in (1, 4): c.number_format = "yyyy-mm-dd"
    wb.save(a.sheet); print(json.dumps({"logged_row": r}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status"); s.add_argument("sheet"); s.add_argument("--today"); s.add_argument("--days", type=int)
    s = sub.add_parser("add"); s.add_argument("sheet"); s.add_argument("--json", required=True)
    s = sub.add_parser("update"); s.add_argument("sheet"); s.add_argument("--id", required=True); s.add_argument("--json", required=True); s.add_argument("--owner-words")
    s = sub.add_parser("please"); s.add_argument("sheet"); s.add_argument("--json", required=True)
    s = sub.add_parser("ics"); s.add_argument("sheet"); s.add_argument("--out", required=True); s.add_argument("--ids"); s.add_argument("--include-unverified", action="store_true")
    s = sub.add_parser("log-reminder"); s.add_argument("sheet"); s.add_argument("--id", required=True); s.add_argument("--date", required=True)
    s.add_argument("--days", type=int, required=True); s.add_argument("--where", required=True); s.add_argument("--approved", required=True)
    a = p.parse_args()
    {"status": cmd_status, "add": cmd_add, "update": cmd_update, "please": cmd_please, "ics": cmd_ics, "log-reminder": cmd_log}[a.cmd](a)
