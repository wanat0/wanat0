# CSV Merge | Combine daily sales reports

**Demo project with fictional orders.** Two shops export the same fields in different orders. Copying their rows into one spreadsheet by hand could put product names in the order ID column. This script matches columns by name instead.

Run locally with Python 3.10+ from the project directory. No packages, accounts or uploads required.

```sh
python merge.py sample combined.csv
```

Result: two files, four orders, one header.

| order_id | product | units |
|---|---|---:|
| 1001 | Notebook | 4 |
| 1002 | Pens, blue | 2 |
| 1003 | Notebook | 3 |
| 1004 | Folder | 1 |

For your own data, replace `sample` with a folder of comma-separated UTF-8 CSV files. Choose a new output filename each time. The tool preserves repeated rows and processes files alphabetically. It rejects mismatched headers, duplicate column names and incorrect field counts. It won't overwrite an existing report.
