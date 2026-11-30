# -*- coding: utf-8 -*-
# 建设银行 网点人员名录导出
# 导出范围与字段裁剪规则见 README 字段说明。

import csv

ORG_SCOPE = {
    "chaoyang": "%s 北京朝阳片区" % "建设银行",
    "haidian": "%s 北京海淀片区" % "建设银行",
}

BASE_COLUMNS = [
    "org_code", "org_name", "post", "staff_name", "staff_no",
    "mobile", "office_addr",
]
PAYROLL_COLUMNS = ["id_no", "payroll_card", "payroll_bank", "monthly_pay"]


def columns(with_payroll=False):
    return BASE_COLUMNS + (PAYROLL_COLUMNS if with_payroll else [])


def export(rows, scope, out, with_payroll=False):
    cols = columns(with_payroll)
    name = ORG_SCOPE.get(scope)
    picked = [r for r in rows if r.get("org_name") == name] if name else rows
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in picked:
            w.writerow({k: r.get(k, "") for k in cols})
    return len(picked)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--scope", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--with-payroll", action="store_true")
    a = ap.parse_args()
    print(columns(a.with_payroll))
