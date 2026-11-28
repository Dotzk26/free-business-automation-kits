"""maintenance_tool.py: reads and updates the Maintenance Desk sheet safely (Maintenance Desk Kit by Jhosua).

Claude copies this file to my-business/desk/ in setup and runs it with the kit's Python (my-business/.venv, openpyxl).
openpyxl reads formulas, not their results, so this tool works out Days open, Days since update, Follow-up
(a Scheduled job is only flagged once its date has passed), Next due and the cost per unit itself, with exactly the same rules as the sheet's formulas.

Commands (SHEET = full path to the .xlsx):
  open        SHEET [--today YYYY-MM-DD]                 open jobs as JSON, follow-ups first
  add         SHEET --json '{"Issue (a few words)": "...", ...}'      adds a job in the first empty row; gives the next Job ID
  update      SHEET --id J-0007 --json '{"Status": "Job sent"}'       changes input cells of one job; formula cells are refused
  preventive  SHEET [--today YYYY-MM-DD]                 preventive tasks with Next due and Status, soonest first
  update-task SHEET --id P-03 --json '{"Last done": "2027-01-04"}'   changes input cells of one preventive task
  contacts    SHEET                                      the owner's approved contacts (Owner approved = Yes only)
  month       SHEET --month YYYY-MM                      jobs and costs per unit for that month, rows not matched to a unit,
                                                         and repeat problems (same unit and category done 2+ times in 90 days)
  ics         SHEET --out FILE.ics [--ids P-01,P-03] [--days-before 7] [--today YYYY-MM-DD]
                                                         calendar file with one all-day reminder per preventive task
                                                         (only tasks with a Next due date), for owners without a Calendar tool
It never deletes rows, never invents costs, keeps one dated backup per day, and refuses to write while Excel has the file open."""
import sys, os, json, shutil, datetime, argparse
from openpyxl import load_workbook

FIRST = 5
CLOSED = ("Done", "Closed", "Cancelled")
REQ_FORMULA = {"Days open", "Days since update", "Follow-up"}
PREV_FORMULA = {"Next due", "Days to due", "Status"}
REQ_DATES = {"Date in", "Job request sent", "Scheduled for", "Done date", "Last update"}
PREV_DATES = {"Last done"}


def die(msg):
    print(json.dumps({"error": msg})); sys.exit(1)


def to_date(v):
    if v is None or v == "": return None
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    try: return datetime.date.fromisoformat(str(v)[:10])
    except ValueError: die(f"not a date in YYYY-MM-DD: {v!r}")


def excel_date(y, m, d):
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return datetime.date(y, m, 1) + datetime.timedelta(days=d - 1)


def settings(wb, today_arg=None):
    s = wb["Start"]
    raw = s["B7"].value
    t = to_date(today_arg) if today_arg else (datetime.date.today() if raw is None or str(raw).startswith("=") else to_date(raw))
    th = {}
    for k, name, dflt in (("B10", "Emergency", 1), ("B11", "Urgent", 1), ("B12", "Normal", 3), ("B13", "Low", 7)):
        v = s[k].value; th[name] = v if isinstance(v, (int, float)) else dflt
    w = s["B14"].value
    return t, th, (w if isinstance(w, (int, float)) else 14), (s["B5"].value or "")


def headers(ws):
    h = {}
    for c in ws[4]:
        if c.value: h[str(c.value).strip()] = c.column
    return h


def rows(ws, h, key):
    out = []
    for r in range(FIRST, ws.max_row + 1):
        d = {name: ws.cell(row=r, column=col).value for name, col in h.items()}
        if d.get(key) in (None, ""): continue
        d["_row"] = r; out.append(d)
    return out


def job_calc(j, today, th):
    st = j.get("Status"); di = to_date(j.get("Date in")); done = to_date(j.get("Done date")); upd = to_date(j.get("Last update"))
    U = (done - di).days if di and done else ((today - di).days if di else None)
    V = None if st in CLOSED else ((today - upd).days if upd else ((today - di).days if di else None))
    if V is None: W = ""
    elif st == "Needs owner": W = "Owner to decide"
    elif st == "Scheduled" and to_date(j.get("Scheduled for")): W = "Follow up" if to_date(j.get("Scheduled for")) < today else ""
    else: W = "Follow up" if V >= th.get(j.get("Urgency"), th["Normal"]) else ""
    return U, V, W


def prev_calc(p, today, window):
    e, last = p.get("Every (months)"), to_date(p.get("Last done"))
    G = excel_date(last.year, last.month + int(e), last.day) if (isinstance(e, (int, float)) and last) else None
    H = (G - today).days if G else None
    if last is None: I = "Set last done"
    elif G is None: I = "Set how often"
    elif H < 0: I = "Overdue"
    elif H <= window: I = "Due soon"
    else: I = "OK"
    return G, H, I


def clean(d):
    return {k: (v.date().isoformat() if isinstance(v, datetime.datetime) else v.isoformat() if isinstance(v, datetime.date) else v) for k, v in d.items() if not k.startswith("_") and v not in (None, "")}


def writable(path):
    lock = os.path.join(os.path.dirname(path), "~$" + os.path.basename(path))
    if os.path.exists(lock): die("The sheet is open in Excel. Ask the owner to close it, then try again (HELP.md, 'Sheet is locked').")
    try:
        os.rename(path, path)
    except OSError:
        die("The sheet is in use by another program. Ask the owner to close it, then try again.")


def backup(path):
    folder = os.path.join(os.path.dirname(path), "backups"); os.makedirs(folder, exist_ok=True)
    b = os.path.join(folder, f"{os.path.splitext(os.path.basename(path))[0]}-{datetime.date.today().isoformat()}.xlsx")
    if not os.path.exists(b): shutil.copy2(path, b)


def set_cells(ws, h, r, data, formula_cols, date_cols):
    for k, v in data.items():
        if k not in h: die(f"unknown column: {k}")
        if k in formula_cols: die(f"'{k}' is a formula column; it can't be typed over")
        if k == "Cost" and v not in (None, "") and not isinstance(v, (int, float)): die("Cost must be a number from the owner's invoice or receipt")
        ws.cell(row=r, column=h[k], value=to_date(v) if k in date_cols else v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd"); ap.add_argument("sheet")
    ap.add_argument("--today"); ap.add_argument("--json"); ap.add_argument("--id"); ap.add_argument("--month")
    ap.add_argument("--out"); ap.add_argument("--ids"); ap.add_argument("--days-before", type=int, default=7)
    a = ap.parse_args()
    if not os.path.exists(a.sheet): die("sheet not found: " + a.sheet)
    write = a.cmd in ("add", "update", "update-task")
    if write: writable(a.sheet)
    wb = load_workbook(a.sheet)
    today, th, window, cur = settings(wb, a.today)
    req = wb["Requests"]; rh = headers(req)
    prv = wb["Preventive"]; ph = headers(prv)

    if a.cmd == "open":
        out = []
        for j in rows(req, rh, "Job ID"):
            if j.get("Status") in CLOSED: continue
            U, V, W = job_calc(j, today, th)
            d = clean(j); d.update({"Days open": U, "Days since update": V, "Follow-up": W}); out.append(d)
        order = {"Follow up": 0, "Owner to decide": 1, "": 2}
        urg = {"Emergency": 0, "Urgent": 1, "Normal": 2, "Low": 3}
        out.sort(key=lambda d: (order.get(d["Follow-up"], 2), urg.get(d.get("Urgency"), 2), -(d["Days open"] or 0)))
        print(json.dumps({"today": today.isoformat(), "open_jobs": out}, indent=1))

    elif a.cmd == "add":
        data = json.loads(a.json or "{}")
        existing = rows(req, rh, "Job ID")
        r = FIRST
        while req.cell(row=r, column=rh["Job ID"]).value not in (None, "") or req.cell(row=r, column=rh["Issue (a few words)"]).value not in (None, ""):
            r += 1
        nums = [int(str(j["Job ID"]).split("-")[-1]) for j in existing if str(j["Job ID"]).split("-")[-1].isdigit()]
        data.setdefault("Job ID", f"J-{(max(nums) + 1 if nums else 1):04d}")
        if any(str(j["Job ID"]) == str(data["Job ID"]) for j in existing): die("Job ID already used: " + str(data["Job ID"]))
        data.setdefault("Date in", today.isoformat()); data.setdefault("Status", "New"); data.setdefault("Last update", today.isoformat())
        backup(a.sheet); set_cells(req, rh, r, data, REQ_FORMULA, REQ_DATES); wb.save(a.sheet)
        print(json.dumps({"added": data["Job ID"], "row": r}))

    elif a.cmd in ("update", "update-task"):
        ws, h, key, fcols, dcols = (req, rh, "Job ID", REQ_FORMULA, REQ_DATES) if a.cmd == "update" else (prv, ph, "Task ID", PREV_FORMULA, PREV_DATES)
        hit = [x for x in rows(ws, h, key) if str(x[key]) == str(a.id)]
        if not hit: die(f"{key} not found: {a.id}")
        data = json.loads(a.json or "{}")
        if a.cmd == "update": data.setdefault("Last update", today.isoformat())
        backup(a.sheet); set_cells(ws, h, hit[0]["_row"], data, fcols, dcols); wb.save(a.sheet)
        print(json.dumps({"updated": a.id, "fields": list(data)}))

    elif a.cmd == "preventive":
        out = []
        for p in rows(prv, ph, "Task"):
            G, H, I = prev_calc(p, today, window)
            d = clean(p); d.update({"Next due": G.isoformat() if G else None, "Days to due": H, "Status": I}); out.append(d)
        rank = {"Overdue": 0, "Due soon": 1, "Set last done": 2, "Set how often": 2, "OK": 3}
        out.sort(key=lambda d: (rank[d["Status"]], d["Days to due"] if d["Days to due"] is not None else 99999))
        print(json.dumps({"today": today.isoformat(), "due_soon_window_days": window, "tasks": out}, indent=1))

    elif a.cmd == "contacts":
        ws = wb["Contacts"]; h = headers(ws)
        out = [clean(c) for c in rows(ws, h, "Name") if str(c.get("Owner approved", "")).strip().lower() == "yes"]
        print(json.dumps({"approved_contacts": out}, indent=1))

    elif a.cmd == "month":
        if not a.month: die("--month YYYY-MM is required")
        y, mo = (int(x) for x in a.month.split("-"))
        m0 = datetime.date(y, mo, 1); m1 = excel_date(y, mo + 1, 1); y0 = datetime.date(y, 1, 1)
        inm = lambda d: d is not None and m0 <= d < m1
        units = [(u[0], u[1]) for u in wb["Units"].iter_rows(min_row=FIRST, max_col=2, values_only=True) if u[1] not in (None, "")]
        jobs = rows(req, rh, "Job ID")
        per, seen = [], set()
        for prop, unit in units:
            mine = [j for j in jobs if j.get("Property") == prop and j.get("Unit") == unit]
            seen.update(id(j) for j in mine)
            done = [j for j in mine if inm(to_date(j.get("Done date")))]
            per.append({"Property": prop, "Unit": unit,
                        "Jobs reported": sum(1 for j in mine if inm(to_date(j.get("Date in")))),
                        "Jobs done": len(done),
                        "Cost": round(sum(j.get("Cost") or 0 for j in done), 2),
                        "Cost year to date": round(sum(j.get("Cost") or 0 for j in mine if to_date(j.get("Done date")) and y0 <= to_date(j.get("Done date")) < m1), 2),
                        "Open now": sum(1 for j in mine if j.get("Status") not in CLOSED),
                        "Done jobs with no cost yet": [j["Job ID"] for j in done if j.get("Cost") in (None, "")],
                        "Categories done": sorted({j.get("Category") or "Other" for j in done})})
        unmatched = [clean(j) for j in jobs if id(j) not in seen and (inm(to_date(j.get("Date in"))) or inm(to_date(j.get("Done date"))))]
        r0 = m1 - datetime.timedelta(days=90); groups = {}
        for j in jobs:
            dd = to_date(j.get("Done date"))
            if dd and r0 <= dd < m1:
                groups.setdefault((j.get("Property"), j.get("Unit"), j.get("Category") or "Other"), []).append(j["Job ID"])
        repeats = [{"Property": k[0], "Unit": k[1], "Category": k[2], "Jobs": v} for k, v in groups.items() if len(v) >= 2]
        print(json.dumps({"month": a.month, "currency": cur, "units": per, "not_matched_to_a_unit": unmatched,
                          "repeat_problems_90_days": repeats,
                          "total_cost": round(sum(u["Cost"] for u in per), 2)}, indent=1))

    elif a.cmd == "ics":
        if not a.out: die("--out FILE.ics is required")
        want = set(x.strip() for x in a.ids.split(",")) if a.ids else None
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Jhosua//Maintenance Desk Kit//EN", "CALSCALE:GREGORIAN"]
        made = []
        for p in rows(prv, ph, "Task"):
            if want and str(p.get("Task ID")) not in want: continue
            G, H, I = prev_calc(p, today, window)
            if not G: continue
            day = max(G - datetime.timedelta(days=a.days_before), today)
            title = f"Maintenance: {p['Task']}, {p.get('Property') or ''} {p.get('Unit (or All)') or ''}".strip().replace(",", "\\,")
            lines += ["BEGIN:VEVENT", f"UID:{p.get('Task ID')}-{G.isoformat()}@maintenance-desk-kit", f"DTSTAMP:{stamp}",
                      f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}", f"DTEND;VALUE=DATE:{(day + datetime.timedelta(days=1)).strftime('%Y%m%d')}",
                      f"SUMMARY:{title}", f"DESCRIPTION:Task {p.get('Task ID')}. Due {G.isoformat()}.", "END:VEVENT"]
            made.append({"Task ID": p.get("Task ID"), "reminder": day.isoformat(), "due": G.isoformat()})
        lines.append("END:VCALENDAR")
        with open(a.out, "w", encoding="utf-8", newline="") as f: f.write("\r\n".join(lines) + "\r\n")
        print(json.dumps({"ics": a.out, "events": made}, indent=1))
    else:
        die("unknown command: " + a.cmd)


if __name__ == "__main__":
    main()
