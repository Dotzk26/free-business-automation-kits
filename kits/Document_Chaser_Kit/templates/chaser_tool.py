"""chaser_tool.py: reads and updates the Client Document Chaser tracker safely (Client Document Chaser Kit by Jhosua).

Claude copies this file to my-business/chaser/ in setup and runs it with the kit's Python (my-business/.venv, openpyxl).
openpyxl reads formulas, not their results, so this tool works out Items needed, Received, To confirm, Missing,
Next reminder date, Reminder due? and Status itself, with exactly the same rules as the tracker's formulas.

Commands (SHEET = full path to the .xlsx):
  status        SHEET [--today YYYY-MM-DD] [--client C-001]     clients as JSON (most urgent first), each with its missing
                                                               and to-confirm document names
  add-client    SHEET --json '{"Client (name or reference)": "...", "Service": "...", ...}'   next free row, next ID
  add-items     SHEET --client C-001 --json '[{"Document": "...", "Detail (period, which account; never numbers)": "...",
                "Required?": "Required", "Sensitive: portal or folder only": "Yes"}, ...]'      status starts as Missing
  update-item   SHEET --client C-001 --item 3 --json '{"Status": "Received", "Date received": "2027-02-01",
                "Where it arrived": "Drive folder", "File name (shortened, no numbers)": "bank-jan.pdf", "Checked by": "Claude match"}'
                (moving a "To confirm" item to Received, or any item to "Not needed", needs --owner-words "the owner's exact words")
  update-client SHEET --client C-001 --json '{"Notes": "..."}'
                (Deadline, Reminder every, Max reminders, un-pausing and resetting Reminders sent need --owner-words)
  confirm       SHEET --json '{"Client ID": "C-001", "Item # or document": "#4 ...", "File name (shortened)": "...",
                "Where": "Gmail", "Why unclear": "..."}'                                   adds a To confirm line
  log-reminder  SHEET --client C-001 --number 2 --items "Bank statements; Payslips" --deadline-line Yes
                --approved "OK 2" --sent-by Owner [--date YYYY-MM-DD]
                (number 0 = the first request; sets First request sent, or Reminders sent and Last reminder sent)
It never deletes rows, never stores document contents, masks long numbers in file names, and refuses to write
while Excel has the file open. Every write makes a dated backup first."""
import sys, os, re, json, shutil, datetime, argparse
from openpyxl import load_workbook

FIRST = 5
C_IN = {"Client ID", "Client (name or reference)", "Service", "Checklist used", "Email", "Upload route", "Folder or portal link",
        "First request sent", "Reminders sent", "Last reminder sent", "Paused?", "Notes"}
C_OWNER = {"Deadline for documents", "Reminder every (days, blank = Start)", "Max reminders (blank = Start)"}
I_IN = {"Document", "Detail (period, which account; never numbers)", "Required?", "Sensitive: portal or folder only", "Status",
        "Date received", "Where it arrived", "File name (shortened, no numbers)", "Checked by", "Notes"}
DATES = {"Deadline for documents", "First request sent", "Last reminder sent", "Date received"}
ITEM_ST = {"Missing", "Received", "To confirm", "Not needed"}
ORDER = {"Overdue": 0, "Owner to call": 1, "Reminder due": 2, "Confirm files": 3, "Not requested": 4, "Waiting": 5,
         "No checklist": 6, "Paused": 7, "Complete": 8}


def die(msg):
    print(json.dumps({"error": msg})); sys.exit(1)


def to_date(v):
    if v is None or v == "": return None
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    try: return datetime.date.fromisoformat(str(v)[:10])
    except ValueError: die(f"not a date in YYYY-MM-DD: {v!r}")


def mask(text):
    """long digit runs (ID, account or tax numbers) never go into the tracker"""
    def keep(g):
        if len(re.sub(r"\D", "", g)) < 6: return True
        return bool(re.fullmatch(r"(19|20)\d\d[- ]?(0[1-9]|1[0-2])([- ]?(0[1-9]|[12]\d|3[01]))?", g.strip()))   # dates stay
    return re.sub(r"\d[\d\s-]{4,}\d", lambda m: m.group(0) if keep(m.group(0)) else "[number removed]", str(text or ""))


def settings(wb, today_arg=None):
    s = wb["Start"]; v = s["B6"].value
    t = to_date(today_arg) if today_arg else (to_date(v) if v and not str(v).startswith("=") else datetime.date.today())
    every = s["B7"].value if isinstance(s["B7"].value, (int, float)) else 5
    mx = s["B8"].value if isinstance(s["B8"].value, (int, float)) else 4
    return t, int(every), int(mx)


def headers(ws, need):
    h = {}
    for c in ws[4]:
        if c.value: h[str(c.value).strip()] = c.column
    for n in need:
        if n not in h: die(f"column '{n}' not found in row 4 of the {ws.title} tab")
    return h


def read(ws, h, key):
    out = []
    for r in range(FIRST, ws.max_row + 1):
        d = {}
        for name, col in h.items():
            v = ws.cell(row=r, column=col).value
            if isinstance(v, str) and v.startswith("="): continue
            d[name] = v
        if d.get(key) in (None, ""): continue
        d["_row"] = r; out.append(d)
    return out


def compute(c, items, today, every_d, max_d):
    mine = [x for x in items if str(x.get("Client ID")) == str(c.get("Client ID"))]
    needed = [x for x in mine if x.get("Status") != "Not needed"]
    rec = [x for x in mine if x.get("Status") == "Received"]
    conf = [x for x in mine if x.get("Status") == "To confirm"]
    miss = [x for x in needed if x.get("Status") not in ("Received", "To confirm")]
    dl, first, last = to_date(c.get("Deadline for documents")), to_date(c.get("First request sent")), to_date(c.get("Last reminder sent"))
    sent = c.get("Reminders sent") if isinstance(c.get("Reminders sent"), (int, float)) else 0
    every = c.get("Reminder every (days, blank = Start)"); every = every if isinstance(every, (int, float)) else every_d
    mx = c.get("Max reminders (blank = Start)"); mx = mx if isinstance(mx, (int, float)) else max_d
    paused = c.get("Paused?") == "Yes"
    nxt = (last or first) + datetime.timedelta(days=int(every)) if (miss and not paused and first and sent < mx) else None
    due = None if nxt is None else ("Yes" if nxt <= today else "No")
    if paused: st = "Paused"
    elif not needed: st = "No checklist"
    elif not miss and not conf: st = "Complete"
    elif not miss: st = "Confirm files"
    elif not first: st = "Not requested"
    elif dl and dl < today: st = "Overdue"
    elif sent >= mx: st = "Owner to call"
    elif due == "Yes": st = "Reminder due"
    else: st = "Waiting"
    return {"needed": len(needed), "received": len(rec), "to_confirm": len(conf), "missing": len(miss),
            "days_to_deadline": (dl - today).days if dl else None, "next_reminder": str(nxt or ""), "reminder_due": due,
            "status": st, "reminders_sent": int(sent), "max_reminders": int(mx), "reminder_every": int(every),
            "missing_items": [{"item": x.get("Item #"), "document": x.get("Document"), "detail": x.get("Detail (period, which account; never numbers)"),
                               "required": x.get("Required?"), "sensitive": x.get("Sensitive: portal or folder only") == "Yes"} for x in miss],
            "to_confirm_items": [{"item": x.get("Item #"), "document": x.get("Document"), "file": x.get("File name (shortened, no numbers)")} for x in conf]}


def lock_check(path):
    lock = os.path.join(os.path.dirname(path), "~$" + os.path.basename(path))
    if os.path.exists(lock): die("the tracker is open in Excel (lock file found). Ask the owner to close it, then try again.")


def backup(path):
    folder = os.path.join(os.path.dirname(path), "backups"); os.makedirs(folder, exist_ok=True)
    stem = os.path.splitext(os.path.basename(path))[0]
    b = os.path.join(folder, f"{stem}-backup-{datetime.date.today().isoformat()}.xlsx")
    if not os.path.exists(b): shutil.copy2(path, b)
    return b


def put(ws, r, col, name, val):
    c = ws.cell(row=r, column=col)
    if isinstance(c.value, str) and c.value.startswith("="): die(f"'{name}' is a formula column; not changed")
    if name in DATES and val not in (None, ""): val = to_date(val); c.number_format = "yyyy-mm-dd"
    if name in ("Reminders sent", "Reminder every (days, blank = Start)", "Max reminders (blank = Start)") and val not in (None, ""): val = int(val)
    if name in ("File name (shortened, no numbers)", "Detail (period, which account; never numbers)", "Notes", "Document"): val = mask(val) if val else val
    if name == "Status" and val not in ITEM_ST: die(f"Status must be one of {sorted(ITEM_ST)}")
    c.value = val if val != "" else None


def load(path):
    wb = load_workbook(path)
    cw, iw = wb["Clients"], wb["Items"]
    ch = headers(cw, ("Client ID", "Client (name or reference)", "Status")); ih = headers(iw, ("Client ID", "Item #", "Document", "Status"))
    return wb, cw, iw, ch, ih


def find_client(cw, ch, cid):
    hit = [d for d in read(cw, ch, "Client (name or reference)") if str(d.get("Client ID")) == cid]
    if len(hit) != 1: die(f"Client ID {cid} found {len(hit)} times")
    return hit[0]


def cmd_status(a):
    wb, cw, iw, ch, ih = load(a.sheet); today, every, mx = settings(wb, a.today)
    items = read(iw, ih, "Client ID"); res = []
    for c in read(cw, ch, "Client (name or reference)"):
        if a.client and str(c.get("Client ID")) != a.client: continue
        v = compute(c, items, today, every, mx)
        res.append({"row": c["_row"], "id": c.get("Client ID"), "client": c.get("Client (name or reference)"), "service": c.get("Service"),
                    "email": c.get("Email"), "upload_route": c.get("Upload route"), "link": c.get("Folder or portal link"),
                    "deadline": str(to_date(c.get("Deadline for documents")) or ""), "first_request": str(to_date(c.get("First request sent")) or ""),
                    "last_reminder": str(to_date(c.get("Last reminder sent")) or ""), "notes": c.get("Notes"), **v})
    res.sort(key=lambda x: (ORDER.get(x["status"], 9), x["deadline"] or "9999"))
    orphans = sorted({str(x.get("Client ID")) for x in items} - {str(c.get("Client ID")) for c in read(cw, ch, "Client (name or reference)")})
    print(json.dumps({"today": str(today), "default_every": every, "default_max": mx, "clients": res, "items_with_unknown_client": orphans}, indent=1, default=str))


def cmd_add_client(a):
    lock_check(a.sheet); data = json.loads(a.json)
    bad = [k for k in data if k not in C_IN | C_OWNER]
    if bad: die(f"these fields can't be set: {bad} (formula columns)")
    if not data.get("Client (name or reference)"): die("Client (name or reference) is required")
    wb, cw, iw, ch, ih = load(a.sheet); existing = read(cw, ch, "Client (name or reference)")
    for d in existing:
        if str(d.get("Client (name or reference)")).strip().lower() == str(data["Client (name or reference)"]).strip().lower() and \
           str(d.get("Service") or "").strip().lower() == str(data.get("Service") or "").strip().lower():
            die(f"looks like a duplicate of {d.get('Client ID')} (same client and service); not added")
    r = FIRST
    while cw.cell(row=r, column=ch["Client (name or reference)"]).value not in (None, ""): r += 1
    if "Client ID" not in data:
        nums = [int(str(d["Client ID"])[2:]) for d in existing if str(d.get("Client ID", "")).startswith("C-") and str(d["Client ID"])[2:].isdigit()]
        data["Client ID"] = f"C-{(max(nums) + 1) if nums else 1:03d}"
    b = backup(a.sheet)
    for k, v in data.items(): put(cw, r, ch[k], k, v)
    wb.save(a.sheet); print(json.dumps({"added": data["Client ID"], "row": r, "backup": b}))


def cmd_add_items(a):
    lock_check(a.sheet); rows = json.loads(a.json)
    if not isinstance(rows, list) or not rows: die("--json must be a list of documents")
    wb, cw, iw, ch, ih = load(a.sheet); find_client(cw, ch, a.client)
    items = read(iw, ih, "Client ID"); mine = [x for x in items if str(x.get("Client ID")) == a.client]
    have = {str(x.get("Document")).strip().lower() + "|" + str(x.get("Detail (period, which account; never numbers)") or "").strip().lower() for x in mine}
    n = max([int(x["Item #"]) for x in mine if isinstance(x.get("Item #"), (int, float))] or [0])
    r = FIRST
    while iw.cell(row=r, column=ih["Document"]).value not in (None, "") or iw.cell(row=r, column=ih["Client ID"]).value not in (None, ""): r += 1
    b = backup(a.sheet); added, skipped = [], []
    for d in rows:
        bad = [k for k in d if k not in I_IN]
        if bad: die(f"these item fields can't be set: {bad}")
        if not d.get("Document"): die("each item needs a Document name")
        key = str(d["Document"]).strip().lower() + "|" + str(d.get("Detail (period, which account; never numbers)") or "").strip().lower()
        if key in have: skipped.append(d["Document"]); continue
        n += 1; d.setdefault("Status", "Missing"); d.setdefault("Required?", "Required")
        put(iw, r, ih["Client ID"], "Client ID", a.client); put(iw, r, ih["Item #"], "Item #", n)
        for k, v in d.items(): put(iw, r, ih[k], k, v)
        added.append({"item": n, "document": d["Document"], "row": r}); have.add(key); r += 1
        while iw.cell(row=r, column=ih["Document"]).value not in (None, ""): r += 1
    wb.save(a.sheet); print(json.dumps({"client": a.client, "added": added, "skipped_duplicates": skipped, "backup": b}))


def cmd_update_item(a):
    lock_check(a.sheet); data = json.loads(a.json)
    bad = [k for k in data if k not in I_IN]
    if bad: die(f"these item fields can't be changed: {bad}")
    wb, cw, iw, ch, ih = load(a.sheet)
    hit = [x for x in read(iw, ih, "Client ID") if str(x.get("Client ID")) == a.client and str(x.get("Item #")) == str(a.item)]
    if len(hit) != 1: die(f"item {a.client} #{a.item} found {len(hit)} times")
    x = hit[0]; new = data.get("Status")
    if new == "Not needed" and not a.owner_words: die("only the owner can mark an item Not needed: add --owner-words")
    if new == "Received" and x.get("Status") == "To confirm" and not a.owner_words: die("this item is To confirm: only the owner's words can move it to Received")
    if new == "Received" and data.get("Checked by") != "Owner" and not a.owner_words and not data.get("File name (shortened, no numbers)") and not x.get("File name (shortened, no numbers)"):
        die("Received needs the file name (or the owner's words)")
    b = backup(a.sheet); r = x["_row"]
    for k, v in data.items(): put(iw, r, ih[k], k, v)
    if a.owner_words:
        old = iw.cell(row=r, column=ih["Notes"]).value or ""
        iw.cell(row=r, column=ih["Notes"]).value = (old + " | " if old else "") + f"{datetime.date.today()}: owner said \"{mask(a.owner_words)}\""
    wb.save(a.sheet); print(json.dumps({"updated": f"{a.client} #{a.item}", "row": r, "fields": list(data), "backup": b}))


def cmd_update_client(a):
    lock_check(a.sheet); data = json.loads(a.json)
    bad = [k for k in data if k not in C_IN | C_OWNER or k == "Client ID"]
    if bad: die(f"these client fields can't be changed: {bad}")
    wb, cw, iw, ch, ih = load(a.sheet); c = find_client(cw, ch, a.client)
    needs_owner = [k for k in data if k in C_OWNER]
    if c.get("Paused?") == "Yes" and "Paused?" in data and data["Paused?"] != "Yes": needs_owner.append("un-pause")
    if "Reminders sent" in data and isinstance(c.get("Reminders sent"), (int, float)) and int(data["Reminders sent"] or 0) < c["Reminders sent"]: needs_owner.append("reset reminders")
    if needs_owner and not a.owner_words: die(f"{needs_owner} need --owner-words with the owner's exact words")
    b = backup(a.sheet); r = c["_row"]
    for k, v in data.items(): put(cw, r, ch[k], k, v)
    if a.owner_words:
        old = cw.cell(row=r, column=ch["Notes"]).value or ""
        cw.cell(row=r, column=ch["Notes"]).value = (old + " | " if old else "") + f"{datetime.date.today()}: owner said \"{mask(a.owner_words)}\""
    wb.save(a.sheet); print(json.dumps({"updated": a.client, "row": r, "fields": list(data), "backup": b}))


def cmd_confirm(a):
    lock_check(a.sheet); data = json.loads(a.json)
    wb = load_workbook(a.sheet); ws = wb["To confirm"]
    h = {str(c.value).strip(): c.column for c in ws[4] if c.value}
    bad = [k for k in data if k not in h or k in ("#", "Date added")]
    if bad: die(f"unknown To confirm fields: {bad}")
    r = FIRST
    while any(ws.cell(row=r, column=c).value not in (None, "") for c in h.values()): r += 1
    b = backup(a.sheet)
    ws.cell(row=r, column=h["#"]).value = r - FIRST + 1
    ws.cell(row=r, column=h["Date added"]).value = datetime.date.today(); ws.cell(row=r, column=h["Date added"]).number_format = "yyyy-mm-dd"
    for k, v in data.items(): ws.cell(row=r, column=h[k]).value = mask(v)
    wb.save(a.sheet); print(json.dumps({"to_confirm_line": r - FIRST + 1, "backup": b}))


def cmd_log(a):
    lock_check(a.sheet)
    if not a.approved.strip(): die("--approved needs the owner's approval words")
    wb, cw, iw, ch, ih = load(a.sheet); c = find_client(cw, ch, a.client)
    day = to_date(a.date) if a.date else datetime.date.today()
    b = backup(a.sheet); ws = wb["Reminders log"]
    r = FIRST
    while ws.cell(row=r, column=1).value not in (None, ""): r += 1
    vals = [day, a.client, c.get("Client (name or reference)"), a.number, mask(a.items), a.deadline_line, a.approved, a.sent_by]
    for i, v in enumerate(vals, start=1):
        x = ws.cell(row=r, column=i); x.value = v
        if i == 1: x.number_format = "yyyy-mm-dd"
    cr = c["_row"]
    if a.number == 0:
        put(cw, cr, ch["First request sent"], "First request sent", day)
    else:
        put(cw, cr, ch["Reminders sent"], "Reminders sent", a.number)
        put(cw, cr, ch["Last reminder sent"], "Last reminder sent", day)
    wb.save(a.sheet); print(json.dumps({"logged_row": r, "client": a.client, "number": a.number, "backup": b}))


if __name__ == "__main__":
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("status"); s.add_argument("sheet"); s.add_argument("--today"); s.add_argument("--client")
    s = sub.add_parser("add-client"); s.add_argument("sheet"); s.add_argument("--json", required=True)
    s = sub.add_parser("add-items"); s.add_argument("sheet"); s.add_argument("--client", required=True); s.add_argument("--json", required=True)
    s = sub.add_parser("update-item"); s.add_argument("sheet"); s.add_argument("--client", required=True); s.add_argument("--item", required=True)
    s.add_argument("--json", required=True); s.add_argument("--owner-words")
    s = sub.add_parser("update-client"); s.add_argument("sheet"); s.add_argument("--client", required=True); s.add_argument("--json", required=True); s.add_argument("--owner-words")
    s = sub.add_parser("confirm"); s.add_argument("sheet"); s.add_argument("--json", required=True)
    s = sub.add_parser("log-reminder"); s.add_argument("sheet"); s.add_argument("--client", required=True); s.add_argument("--number", type=int, required=True)
    s.add_argument("--items", required=True); s.add_argument("--deadline-line", choices=["Yes", "No"], default="No")
    s.add_argument("--approved", required=True); s.add_argument("--sent-by", choices=["Owner", "Claude"], required=True); s.add_argument("--date")
    a = p.parse_args()
    {"status": cmd_status, "add-client": cmd_add_client, "add-items": cmd_add_items, "update-item": cmd_update_item,
     "update-client": cmd_update_client, "confirm": cmd_confirm, "log-reminder": cmd_log}[a.cmd](a)
