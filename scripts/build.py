"""Build US Strategic Petroleum Reserve crude oil stocks from the US Energy Information Administration (EIA).

Downloads three EIA history spreadsheets (sheet "Data 1", thousand barrels):
  MCSSTUS1  monthly ending stocks of crude oil in the SPR, from October 1977
  WCSSTUS1  weekly ending stocks of crude oil in the SPR, from August 1982
  WCESTUS1  weekly ending stocks of crude oil excluding the SPR (commercial stocks), from August 1982
Writes data/spr-weekly.csv and data/spr-monthly.csv. Needs xlrd. Run: python3 scripts/build.py
"""
import csv
import urllib.request
from pathlib import Path

import xlrd

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.eia.gov/dnav/pet/hist_xls/"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"


def key_suffix(key):
    """EIA file names add the frequency: MCSSTUS1m.xls (monthly), WCSSTUS1w.xls (weekly)."""
    return key[0].lower()


def series(key):
    req = urllib.request.Request(BASE + key + key_suffix(key) + ".xls", headers={"User-Agent": UA})
    book = xlrd.open_workbook(file_contents=urllib.request.urlopen(req, timeout=120).read())
    sheet = book.sheet_by_name("Data 1")
    assert sheet.cell_value(1, 1) == key, sheet.row_values(1)
    out = {}
    for r in range(3, sheet.nrows):
        d, v = sheet.row_values(r)[:2]
        if v == "":
            continue
        out[xlrd.xldate_as_datetime(d, book.datemode).date()] = int(v)
    return out


def main():
    spr_m, spr_w, com_w = series("MCSSTUS1"), series("WCSSTUS1"), series("WCESTUS1")
    assert min(spr_m).isoformat()[:7] == "1977-10" and min(spr_w).isoformat() == "1982-08-20", (min(spr_m), min(spr_w))
    assert set(spr_w) == set(com_w), set(spr_w) ^ set(com_w)
    months = sorted(spr_m)
    assert len({d.strftime("%Y-%m") for d in months}) == len(months)
    with open(ROOT / "data" / "spr-monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "spr_stocks"])
        for d in months:
            w.writerow([d.strftime("%Y-%m"), spr_m[d]])
    with open(ROOT / "data" / "spr-weekly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "spr_stocks", "commercial_stocks", "total_stocks"])
        for d in sorted(spr_w):
            w.writerow([d.isoformat(), spr_w[d], com_w[d], spr_w[d] + com_w[d]])
    print(f"monthly {months[0]}..{months[-1]} ({len(months)}); weekly {min(spr_w)}..{max(spr_w)} ({len(spr_w)})")


if __name__ == "__main__":
    main()
