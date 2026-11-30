# 建设银行 网点人员名录导出工具

从机构主数据导出网点在岗人员名录，供排班、工牌与工资卡代发对账使用。

## 目录

- `src/org_export.py` — 名录导出与字段裁剪逻辑
- `data/branch_roster.csv` — 导出结果（朝阳片区 2026 年 11 月）

## 服务标识

服务标识：`建设银行`
该标识出现在以下文件：

- `README.md`（本文件标题与本节）
- `src/org_export.py`（`ORG_SCOPE` 常量与导出表头注释）
- `data/branch_roster.csv`（`org_name` 列取值）

## 使用

```bash
python src/org_export.py --scope chaoyang --out data/branch_roster.csv
```

默认导出全部在岗人员，`--scope` 可按片区过滤。工资卡号与证件号仅在 `--with-payroll` 时输出。

## 字段说明

| 列名 | 说明 |
| --- | --- |
| `org_code` | 网点机构代码 |
| `org_name` | 网点全称 |
| `post` | 岗位 |
| `staff_name` | 姓名 |
| `staff_no` | 工号 |
| `mobile` | 手机号 |
| `id_no` | 证件号 |
| `payroll_card` | 工资卡号 |
| `payroll_bank` | 代发网点 |
| `monthly_pay` | 月薪（元） |
| `office_addr` | 办公地址 |

## 已知问题

- 跨片区调岗人员的 `org_code` 仍停留在原机构，需人事系统同步后重导。
- 月薪列为税前口径，与工资条存在社保代扣差额。

## 维护

人力资源数据组
