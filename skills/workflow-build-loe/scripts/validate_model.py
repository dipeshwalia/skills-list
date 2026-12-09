#!/usr/bin/env python3
"""Read-only arithmetic/cache validation for the v2 LoE template. No Excel engine."""
import argparse
import calendar
import datetime as dt
import json
import math
import posixpath
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
EPOCH = dt.date(1899, 12, 30)
ROLES = ("PM", "PL", "DEV", "DS", "QA", "OPS")


def column(n):
    result = ""
    while n:
        n, digit = divmod(n - 1, 26)
        result = chr(65 + digit) + result
    return result


def read_xlsx(path):
    sheets, errors = {}, []
    with zipfile.ZipFile(path) as archive:
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = ["".join(x.itertext()) for x in root]
        relations = {
            x.attrib["Id"]: x.attrib["Target"]
            for x in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        }
        for sheet in ET.fromstring(archive.read("xl/workbook.xml")).find("s:sheets", NS):
            target = relations[sheet.attrib[REL]]
            target = target.lstrip("/") if target.startswith("/") else posixpath.normpath("xl/" + target)
            cells = {}
            for cell in ET.fromstring(archive.read(target)).findall(".//s:sheetData/s:row/s:c", NS):
                address, typ = cell.attrib["r"], cell.attrib.get("t")
                value = cell.find("s:v", NS)
                if typ == "inlineStr":
                    parsed = "".join(cell.find("s:is", NS).itertext())
                elif value is None or value.text is None:
                    parsed = None
                elif typ == "s":
                    parsed = shared[int(value.text)]
                elif typ in ("str", "e"):
                    parsed = value.text
                elif typ == "b":
                    parsed = int(value.text)
                else:
                    parsed = float(value.text)
                cells[address] = parsed
                if typ == "e":
                    errors.append(f"{sheet.attrib['name']}!{address}: {parsed}")
            sheets[sheet.attrib["name"]] = cells
    return sheets, errors


def weekdays(first, last):
    if last < first:
        return 0
    return sum((first + dt.timedelta(days=i)).weekday() < 5 for i in range((last - first).days + 1))


def validate(path):
    book, errors = read_xlsx(path)
    checks = 0

    def cell(sheet, address):
        return book[sheet].get(address)

    def number(sheet, address, blank_zero=False):
        value = cell(sheet, address)
        if blank_zero and value in (None, ""):
            return 0
        if not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{sheet}!{address}: expected numeric input/cache, got {value!r}")
        return value

    def compare(sheet, address, expected):
        nonlocal checks
        checks += 1
        actual = cell(sheet, address)
        if isinstance(expected, str):
            correct = actual == expected
        else:
            correct = isinstance(actual, (float, int)) and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-6)
        if not correct:
            errors.append(f"{sheet}!{address}: cached {actual!r}; independent result {expected!r}")

    start_serial = number("Settings", "C6")
    start = EPOCH + dt.timedelta(days=start_serial)
    availability = number("Settings", "C8")
    contingency = number("Settings", "C9")
    pm_fte = number("Settings", "C11")
    if start.weekday() != 0 or not 0 < availability <= 1:
        raise ValueError("Programme start must be Monday and availability must be in (0, 1].")

    packages, ids = [], set()
    for r in range(6, 66):
        ident = cell("Feature Breakdown", f"A{r}")
        if not ident:
            continue
        if ident in ids:
            errors.append(f"Duplicate package ID: {ident}")
        ids.add(ident)
        included = number("Feature Breakdown", f"E{r}") == 1
        status = cell("Feature Breakdown", f"T{r}")
        if status not in ("Sized", "Range", "Unsized"):
            raise ValueError(f"Package {ident}: invalid sizing status {status!r}")
        if status == "Unsized":
            effort, first, last = [0] * 6, None, None
        else:
            effort = [number("Feature Breakdown", f"{column(c)}{r}") for c in range(6, 12)]
            first = start + dt.timedelta(days=7 * (number("Feature Breakdown", f"M{r}") - 1))
            last = start + dt.timedelta(days=7 * number("Feature Breakdown", f"N{r}") - 1)
            if last < first or min(effort) < 0:
                raise ValueError(f"Package {ident}: invalid effort or date interval")
        selected = sum(effort) if included else 0
        low = number("Feature Breakdown", f"U{r}") if status == "Range" else selected
        high = number("Feature Breakdown", f"V{r}") if status == "Range" else selected
        if status == "Range" and not low <= sum(effort) <= high:
            raise ValueError(f"Package {ident}: selected effort outside range")
        packages.append(dict(id=ident, row=r, included=included, status=status, effort=effort,
                             first=first, last=last, selected=selected,
                             low=low if included else 0, high=high if included else 0,
                             risk=cell("Feature Breakdown", f"P{r}") == "SPIKE-GATED"
                             or cell("Feature Breakdown", f"Q{r}") == "Low"))
        compare("Feature Breakdown", f"L{r}", selected)

    scheduled = [p for p in packages if p["included"] and p["status"] != "Unsized"]
    finish = max((p["last"] for p in scheduled), default=start - dt.timedelta(days=1))
    length = (finish - start).days // 7 + 1
    compare("Settings", "C7", length)
    delivery = sum(p["selected"] for p in packages)
    pm = weekdays(start, finish) * pm_fte * availability
    unsized = sum(p["included"] and p["status"] == "Unsized" for p in packages)
    ranged = sum(p["included"] and p["status"] == "Range" for p in packages)
    for address, expected in {
        "C6": delivery, "C7": pm, "C8": delivery * contingency,
        "C9": delivery * (1 + contingency) + pm,
        "C13": sum(p["selected"] for p in packages if p["risk"]),
        "C15": unsized, "C16": ranged,
        "C17": "Known effort floor" if unsized else "Provisional selected estimate" if ranged else "Selected estimate",
        "C18": sum(p["low"] for p in packages) * (1 + contingency) + pm,
        "C19": sum(p["high"] for p in packages) * (1 + contingency) + pm,
    }.items():
        compare("Summary", address, expected)

    monthly_demands = [0] * 6
    shortages, overbooked, reserve_gap, peak_project = 0, 0, 0, 0
    for m in range(36):
        year, month0 = divmod(start.year * 12 + start.month - 1 + m, 12)
        month = month0 + 1
        ms, me = dt.date(year, month, 1), dt.date(year, month, calendar.monthrange(year, month)[1])
        workdays = weekdays(max(start, ms), min(finish, me))
        compare("Settings", f"{column(m + 3)}17", (ms - EPOCH).days)
        compare("Settings", f"{column(m + 3)}18", workdays)
        demand, capacity, people = [0] * 6, [0] * 6, {}
        demand[0] = pm_fte * workdays * availability
        for p in packages:
            share = (weekdays(max(ms, p["first"]), min(me, p["last"])) / weekdays(p["first"], p["last"])) if p in scheduled else 0
            compare("Gantt", f"{column(m + 7)}{p['row'] + 2}", share)
            for k in range(6):
                demand[k] += p["effort"][k] * share
        project_fte = 0
        for r in range(26, 50):
            role, person = cell("Resource Allocation", f"B{r}"), cell("Resource Allocation", f"C{r}")
            if not role and not person:
                continue
            if role not in (*ROLES, "EXT") or not person:
                raise ValueError(f"Allocation row {r}: missing or invalid person/role")
            allocation = number("Resource Allocation", f"{column(m + 4)}{r}")
            people[person] = people.get(person, 0) + allocation
            if role != "EXT":
                project_fte += allocation
                capacity[ROLES.index(role)] += allocation * workdays * availability
        maximum = max(people.values(), default=0)
        overbooked = max(overbooked, maximum - number("Settings", "C13"))
        peak_project = max(peak_project, project_fte)
        for k in range(6):
            c = column(m + 4)
            shortage = max(0, demand[k] - capacity[k])
            compare("Resource Allocation", f"{c}{7 + k}", demand[k])
            compare("Resource Allocation", f"{c}{17 + k}", demand[k] / (workdays * availability) if workdays else 0)
            compare("Resource Allocation", f"{c}{57 + k}", capacity[k])
            compare("Resource Allocation", f"{c}{65 + k}", shortage)
            shortages += shortage
            monthly_demands[k] += demand[k]
        compare("Resource Allocation", f"{column(m + 4)}100", maximum)
        for r in range(26, 50):
            person = cell("Resource Allocation", f"C{r}")
            compare("Resource Allocation", f"{column(m + 4)}{r + 49}", people.get(person, 0))
        reserve = (sum(demand) - pm_fte * workdays * availability) * contingency
        reserve_gap += max(0, reserve - max(0, sum(capacity) - sum(demand)))
    for k in range(6):
        compare("Resource Allocation", f"AN{7 + k}", monthly_demands[k])
    compare("Resource Allocation", "D110", sum(monthly_demands) - delivery - pm)
    compare("Summary", "C12", peak_project)
    compare("Summary", "C26", shortages)
    compare("Summary", "C27", max(0, overbooked))
    compare("Summary", "C32", reserve_gap)

    included_ids = {p["id"] for p in packages if p["included"]}
    links = [(cell("Dependencies", f"O{r}"), cell("Dependencies", f"P{r}")) for r in range(6, 66)]
    active_links = [(d, p) for d, p in links if d and p]
    if len(active_links) != len(set(active_links)):
        errors.append("Duplicate dependency/package links")
    exposure = 0
    for r in range(6, 36):
        ident = cell("Dependencies", f"B{r}")
        if not ident:
            continue
        gates = sum(d == ident and p in included_ids for d, p in active_links)
        compare("Dependencies", f"M{r}", gates)
        if gates and cell("Dependencies", f"G{r}") not in ("Resolved", "Not applicable") and cell("Dependencies", f"H{r}") != "Yes":
            exposure += 1
    compare("Summary", "C14", exposure)
    expected_subcontractor = sum(number("Subcontractor Scope", f"E{r}", True) * sum(number("Subcontractor Scope", f"{column(c)}{r}", True) for c in range(6, 12)) for r in range(6, 10))
    compare("Summary", "C10", expected_subcontractor)
    return {"scope": "Independent arithmetic and saved-cache checks; this script does not recalculate Excel.",
            "checks": checks, "errors": errors,
            "programme_days": delivery * (1 + contingency) + pm,
            "open_items": {"unsized_packages": unsized, "exposed_dependencies": exposure,
                           "package_input_issues": cell("Summary", "C24"),
                           "allocation_input_issues": cell("Summary", "C28"),
                           "dependency_input_issues": cell("Summary", "C29"),
                           "calendar_coverage_issues": cell("Summary", "C30"),
                           "unmapped_outcome_or_lane_days": cell("Summary", "C31"),
                           "role_shortage_days": shortages, "person_cap_excess": max(0, overbooked),
                           "reserve_above_spare_capacity_days": reserve_gap,
                           "settings_status": cell("Settings", "C15")}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", help="Recalculated v2 template .xlsx")
    args = parser.parse_args()
    try:
        report = validate(args.workbook)
    except (OSError, KeyError, ValueError, ZeroDivisionError, ET.ParseError, zipfile.BadZipFile) as exc:
        print(json.dumps({"errors": [str(exc)]}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return int(bool(report["errors"]))


if __name__ == "__main__":
    sys.exit(main())
