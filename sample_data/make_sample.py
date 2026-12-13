"""Rebuild the small fictional sample fixture. It is intentionally not the real course export."""
from pathlib import Path
import csv
from openpyxl import Workbook
ROOT=Path(__file__).resolve().parent
(ROOT/'sap_exports').mkdir(exist_ok=True);(ROOT/'company_files').mkdir(exist_ok=True)
with (ROOT/'sap_exports'/'CS03_BOM.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['Product','Component','Description','Quantity','BOM Cost']);w.writerows([['PROD-100','MAT-001','Steel bracket',2,32],['PROD-100','MAT-002','Fastener pack',1,8],['PROD-200','MAT-001','Steel bracket',1,16],['PROD-200','MAT-003','Control unit',1,55]])
with (ROOT/'sap_exports'/'Old_Product_BOM.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['Product','Component','Description','Quantity']);w.writerows([['PROD-100','MAT-001','Steel bracket',2],['PROD-100','MAT-002','Fastener pack',1],['PROD-200','MAT-001','Steel bracket',1],['PROD-200','MAT-003','Control unit',1]])
wb=Workbook();ws=wb.active;ws.title='Price History';ws.append(['Item','Supplier','Price','Currency','Price Per','Year','Effective Date','Remark'])
rows=[['MAT-001','MetalWorks MY',14,'MYR',1,2025,'2025-01-01',''],['MAT-001','MetalWorks MY',16,'MYR',1,2026,'2026-01-01','Steel coil and energy costs increased.'],['MAT-001','MetalWorks MY',17.5,'MYR',1,2027,'2027-01-01','Forecast quote: expected freight surcharge.'],['MAT-002','FastenPro',7,'MYR',1,2025,'2025-01-01',''],['MAT-002','FastenPro',8,'MYR',1,2026,'2026-01-01','Zinc coating and packaging costs increased.'],['MAT-002','FastenPro',8.2,'MYR',1,2027,'2027-01-01','Forecast quote: small material adjustment.'],['MAT-003','ControlParts',50,'MYR',1,2025,'2025-01-01',''],['MAT-003','ControlParts',55,'MYR',1,2026,'2026-01-01','Component supplier revised semiconductor pricing.'],['MAT-003','ControlParts',56,'MYR',1,2027,'2027-01-01','Forecast quote: revised component sourcing.']]
for row in rows:ws.append(row)
wb.save(ROOT/'company_files'/'Supplier_Price_History.xlsx')
print('Fictional demo sample rebuilt.')
