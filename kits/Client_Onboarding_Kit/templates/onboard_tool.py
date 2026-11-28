"""onboard_tool.py: reads and updates the New Client Onboarding tracker safely (New Client Onboarding Kit by Jhosua).

Claude copies this file to my-business/tracker/ in setup and runs it with the kit's Python (my-business/.venv, openpyxl).
openpyxl reads formulas, not their results, so this tool works out Intake items, Received, Missing, Next intake reminder,
Day-7 and Day-30 check-in dates, Stage and Next date itself, with exactly the same rules as the tracker's formulas.

Commands (SHEET = full path to the .xlsx):
  status        SHEET [--today YYYY-MM-DD] [--client C-001]   clients as JSON (actions due first), each with its missing items
  add-client    SHEET --json '{"Client (name or business)": "...", "Service or package": "...", "Email": "...",
                "Yes date": "2027-03-01", "How the yes came": "Owner told Claude"}'          next free row, next Client ID
  add-items     SHEET --client C-001 --json '[{"What we need": "Brand files", "Secure route only?": ""}, ...]'   status Missing
  update-item   SHEET --client C-001 --item 3 --json '{"Status": "Received", "Date received": "2027-03-04", "How it arrived": "Form"}'
                (Status "Not needed", or moving a Received item back, needs --owner-words "the owner's exact words")
  update-client SHEET --client C-001 --json '{"Client folder link": "...", "Welcome sent": "2027-03-01"}'
                (Start date, Paused?, and lowering Intake reminders sent need --owner-words)
  log           SHEET --client C-001 --message "Welcome" --approved "OK 1" --sent-by Owner [--date YYYY-MM-DD] [--notes "..."]
It never deletes rows, refuses to write while Excel has the file open, and makes a dated backup before every write."""
import sys, os, re, json, shutil, datetime, argparse
from openpyxl import load_workbook

CF, CL, IF_, IL = 5, 304, 5, 2004
DATES = {"Yes date", "Welcome sent", "Intake sent", "Last intake reminder", "Kickoff date", "Start date",
         "Day-7 check-in sent", "Day-30 check-in sent", "Date received"}
C_IN = ["Client ID", "Client (name or business)", "Service or package", "Email", "Yes date", "How the yes came", "Client folder link",
        "Welcome sent", "Intake sent", "Intake reminders sent", "Last intake reminder", "Kickoff date", "Kickoff confirmed?",
        "Start date", "Day-7 check-in sent", "Day-30 check-in sent", "Paused?", "Notes"]
OWNER_ONLY = {"Start date", "Paused?"}
I_IN = ["Client ID", "Item #", None, "What we need", "Secure route only?", "Status", "Date received", "How it arrived", "Notes"]
ITEM_ST = {"Missing", "Received", "Not needed"}
YES_HOW = {"Owner told Claude", "Signed or accepted email", "Client email (owner confirmed)", "Paste", "Other"}
HOW = {"Form", "Email", "Drive folder", "Call or chat", "Other"}
ORDER = ["Owner to call", "Intake reminder due", "Day-7 check-in due", "Day-30 check-in due", "Welcome to send", "New: make folder",
         "Kickoff to book", "Waiting on intake", "Ready to start", "Settling in", "Paused", "Complete"]
BANNED = ("password is", "password:", "passcode", "pin:", "card number", "cvv", "iban", "routing number", "account number", "account no",
          "ssn", "passport no", "passport number", "tax number", "tax id")
LONG_NUMBER = re.compile(r"\d[\d \-]{10,}\d")


def die(msg): print(json.dumps({"error": msg})); sys.exit(1)


def as_date(v):
    if v in (None, ""): return None
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    try: return datetime.date.fromisoformat(str(v)[:10])
    except ValueError: die(f"not a date (use YYYY-MM-DD): {v}")


def locked(path):
    d, f = os.path.split(path)
    return os.path.exists(os.path.join(d, "~$" + f)) or os.path.exists(os.path.join(d, "~$" + f[2:]))


def backup(path):
    bdir = os.path.join(os.path.dirname(path), "backups"); os.makedirs(bdir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    shutil.copy2(path, os.path.join(bdir, os.path.basename(path).replace(".xlsx", f"_{stamp}.xlsx")))


def settings(wb, today_arg):
    s = wb["Start"]
    num = lambda cell, dflt: s[cell].value if isinstance(s[cell].value, (int, float)) else dflt
    t = as_date(today_arg) if today_arg else (as_date(s["B6"].value) if not str(s["B6"].value or "").startswith("=") else datetime.date.today())
    return dict(today=t or datetime.date.today(), gap=num("B7", 3), mx=num("B8", 3), d7=num("B9", 7), d30=num("B10", 30))


def read(wb):
    cl, it = [], []
    w = wb["Clients"]
    for r in range(CF, CL + 1):
        if not w.cell(row=r, column=1).value: continue
        c = {"_row": r}
        for i, h in enumerate(C_IN, start=1):
            v = w.cell(row=r, column=i).value
            c[h] = as_date(v) if h in DATES else v
        cl.append(c)
    t = wb["Intake items"]
    for r in range(IF_, IL + 1):
        if not t.cell(row=r, column=1).value: continue
        x = {"_row": r}
        for i, h in enumerate(I_IN, start=1):
            if h: x[h] = as_date(t.cell(row=r, column=i).value) if h in DATES else t.cell(row=r, column=i).value
        it.append(x)
    return cl, it


def work_out(c, items, s):
    """the same rules as the tracker formulas"""
    td, today = datetime.timedelta, s["today"]
    mine = [x for x in items if x["Client ID"] == c["Client ID"]]
    needed = sum(1 for x in mine if x.get("Status") != "Not needed")
    rec = sum(1 for x in mine if x.get("Status") == "Received")
    miss = needed - rec
    paused = c.get("Paused?") == "Yes"; d30s = c.get("Day-30 check-in sent"); intake = c.get("Intake sent")
    sent = c.get("Intake reminders sent") or 0; last = c.get("Last intake reminder")
    nxt = (last or intake) + td(days=s["gap"]) if (not paused and not d30s and intake and miss > 0 and sent < s["mx"]) else None
    base = c.get("Start date") or c.get("Kickoff date")
    w7 = base + td(days=s["d7"]) if base else None; w30 = base + td(days=s["d30"]) if base else None
    d7s = c.get("Day-7 check-in sent")
    if paused: st = "Paused"
    elif d30s: st = "Complete"
    elif not c.get("Client folder link"): st = "New: make folder"
    elif not c.get("Welcome sent"): st = "Welcome to send"
    elif miss > 0 and sent >= s["mx"]: st = "Owner to call"
    elif nxt and nxt <= today: st = "Intake reminder due"
    elif not d7s and w7 and w7 <= today: st = "Day-7 check-in due"
    elif d7s and w30 and w30 <= today: st = "Day-30 check-in due"
    elif c.get("Kickoff confirmed?") != "Yes": st = "Kickoff to book"
    elif miss > 0: st = "Waiting on intake"
    elif d7s: st = "Settling in"
    else: st = "Ready to start"
    if paused or d30s: nd = None
    elif not d7s: nd = min([x for x in (nxt, w7) if x], default=None)
    else: nd = min([x for x in (nxt, w30) if x], default=None)
    iso = lambda d: d.isoformat() if d else None
    return {"client_id": c["Client ID"], "client": c["Client (name or business)"], "service": c["Service or package"], "email": c["Email"],
            "stage": st, "next_date": iso(nd), "next_intake_reminder": iso(nxt), "day7_date": iso(w7), "day30_date": iso(w30),
            "intake_items": needed, "received": rec, "missing": miss, "reminders_sent": sent,
            "missing_items": [f'#{x["Item #"]} {x["What we need"]}' + (" (secure route only)" if x.get("Secure route only?") == "Yes" else "")
                              for x in mine if x.get("Status") == "Missing"],
            "kickoff": iso(c.get("Kickoff date")), "kickoff_confirmed": c.get("Kickoff confirmed?") == "Yes",
            "folder": c.get("Client folder link"), "notes": c.get("Notes")}


def clean(d):
    for k, v in d.items():
        if isinstance(v, str) and (any(b in v.lower() for b in BANNED) or LONG_NUMBER.search(v)):
            die(f"refused: '{k}' looks like it holds a password, card, bank, ID or tax number. Item names and status only.")


def put(ws, r, col, val, h):
    if h in DATES: val = as_date(val)
    ws.cell(row=r, column=col, value=val)


def main():
    p = argparse.ArgumentParser(); p.add_argument("cmd"); p.add_argument("sheet")
    for a in ("--today", "--client", "--json", "--item", "--owner-words", "--message", "--approved", "--sent-by", "--date", "--notes"): p.add_argument(a)
    a = p.parse_args()
    if not os.path.exists(a.sheet): die("tracker not found: " + a.sheet)
    wb = load_workbook(a.sheet); s = settings(wb, a.today); cl, it = read(wb)
    byid = {c["Client ID"]: c for c in cl}

    if a.cmd == "status":
        out = [work_out(c, it, s) for c in cl if not a.client or c["Client ID"] == a.client]
        out.sort(key=lambda o: (ORDER.index(o["stage"]), o["next_date"] or "9999"))
        print(json.dumps({"today": s["today"].isoformat(), "clients": out}, indent=1)); return

    if locked(a.sheet): die("the tracker is open in Excel; ask the owner to close it, then try again")
    data = json.loads(a.json) if a.json else {}
    if isinstance(data, dict): clean(data)
    else: [clean(x) for x in data]

    if a.cmd == "add-client":
        email = (data.get("Email") or "").strip().lower()
        for c in cl:
            if email and (c.get("Email") or "").strip().lower() == email and c.get("Day-30 check-in sent") is None:
                die(f"already onboarding: {c['Client ID']} has this email")
        if data.get("How the yes came") and data["How the yes came"] not in YES_HOW: die("How the yes came must be one of " + ", ".join(sorted(YES_HOW)))
        if any(k in OWNER_ONLY for k in data) and not a.owner_words: die("Start date and Paused? need --owner-words")
        nums = [int(str(c["Client ID"]).split("-")[1]) for c in cl if str(c["Client ID"]).startswith("C-") and str(c["Client ID"]).split("-")[1].isdigit()]
        cid = f"C-{(max(nums) + 1) if nums else 1:03d}"
        w = wb["Clients"]; r = next((r for r in range(CF, CL + 1) if not w.cell(row=r, column=1).value), None)
        if not r: die("no free client rows left")
        backup(a.sheet); w.cell(row=r, column=1, value=cid)
        for k, v in data.items():
            if k not in C_IN or k == "Client ID": die("unknown or formula column: " + k)
            put(w, r, C_IN.index(k) + 1, v, k)
        if not data.get("Intake reminders sent"): w.cell(row=r, column=C_IN.index("Intake reminders sent") + 1, value=0)
        wb.save(a.sheet); print(json.dumps({"ok": True, "client_id": cid, "row": r})); return

    if a.client not in byid: die("client not found: " + str(a.client))
    c = byid[a.client]

    if a.cmd == "add-items":
        t = wb["Intake items"]; mine = [x for x in it if x["Client ID"] == a.client]
        n = max([int(x["Item #"] or 0) for x in mine], default=0)
        rows = [r for r in range(IF_, IL + 1) if not t.cell(row=r, column=1).value][:len(data)]
        if len(rows) < len(data): die("not enough free item rows")
        backup(a.sheet); added = []
        for r, x in zip(rows, data):
            if not x.get("What we need"): die("each item needs 'What we need'")
            n += 1; t.cell(row=r, column=1, value=a.client); t.cell(row=r, column=2, value=n)
            t.cell(row=r, column=4, value=x["What we need"]); t.cell(row=r, column=5, value="Yes" if x.get("Secure route only?") == "Yes" else None)
            t.cell(row=r, column=6, value="Missing"); added.append(n)
        wb.save(a.sheet); print(json.dumps({"ok": True, "items": added})); return

    if a.cmd == "update-item":
        x = next((x for x in it if x["Client ID"] == a.client and str(x["Item #"]) == str(a.item)), None)
        if not x: die("item not found")
        st = data.get("Status")
        if st and st not in ITEM_ST: die("Status must be Missing, Received or Not needed")
        if (st == "Not needed" or (x.get("Status") == "Received" and st == "Missing")) and not a.owner_words:
            die("only the owner decides this: add --owner-words with their exact words")
        if data.get("How it arrived") and data["How it arrived"] not in HOW: die("How it arrived must be one of " + ", ".join(sorted(HOW)))
        t = wb["Intake items"]; backup(a.sheet)
        for k, v in data.items():
            if k not in I_IN or k in ("Client ID", "Item #"): die("unknown column: " + k)
            put(t, x["_row"], I_IN.index(k) + 1, v, k)
        if a.owner_words: t.cell(row=x["_row"], column=9, value=((x.get("Notes") or "") + f' [owner: "{a.owner_words}"]').strip())
        wb.save(a.sheet); print(json.dumps({"ok": True})); return

    if a.cmd == "update-client":
        if any(k in OWNER_ONLY for k in data) and not a.owner_words: die("Start date and Paused? need --owner-words")
        if "Intake reminders sent" in data and int(data["Intake reminders sent"] or 0) < int(c.get("Intake reminders sent") or 0) and not a.owner_words:
            die("lowering Intake reminders sent needs --owner-words")
        w = wb["Clients"]; backup(a.sheet)
        for k, v in data.items():
            if k not in C_IN or k == "Client ID": die("unknown or formula column: " + k)
            put(w, c["_row"], C_IN.index(k) + 1, v, k)
        if a.owner_words:
            col = C_IN.index("Notes") + 1
            w.cell(row=c["_row"], column=col, value=((c.get("Notes") or "") + f' [owner: "{a.owner_words}"]').strip())
        wb.save(a.sheet); print(json.dumps({"ok": True})); return

    if a.cmd == "log":
        if not a.message or not a.approved or a.sent_by not in ("Owner", "Claude"): die("log needs --message, --approved and --sent-by Owner|Claude")
        m = wb["Messages"]; r = 5
        while m.cell(row=r, column=1).value: r += 1
        backup(a.sheet)
        for col, v in enumerate([as_date(a.date) or s["today"], a.client, a.message, a.approved, a.sent_by, a.notes], start=1): m.cell(row=r, column=col, value=v)
        wb.save(a.sheet); print(json.dumps({"ok": True, "row": r})); return

    die("unknown command: " + a.cmd)


if __name__ == "__main__":
    main()
