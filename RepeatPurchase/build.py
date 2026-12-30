from pathlib import Path
import csv, io, sqlite3, urllib.request, zipfile, sys, json
from openpyxl import load_workbook
root=Path(__file__).resolve().parent
url='https://archive.ics.uci.edu/static/public/352/online+retail.zip'
source=Path(sys.argv[1]) if len(sys.argv)>1 else io.BytesIO(urllib.request.urlopen(url,timeout=120).read())
with zipfile.ZipFile(source) as z:
    book=load_workbook(io.BytesIO(z.read('Online Retail.xlsx')),read_only=True,data_only=True)
db=sqlite3.connect(':memory:')
db.execute('create table days(buyer integer, day text, pennies integer, primary key(buyer,day))')
for n,(inv,sku,desc,qty,dt,price,buyer,country) in enumerate(book.active.iter_rows(min_row=2,values_only=True),1):
    if buyer and qty>0 and price>0 and not str(inv).upper().startswith('C'):
        db.execute('insert into days values (?,?,?) on conflict(buyer,day) do update set pennies=pennies+excluded.pennies',(int(buyer),dt.date().isoformat(),round(qty*price*100)))
book.close()
assert n==541909
assert db.execute('select max(day) from days').fetchone()[0]>='2011-11-29'
rows=db.execute((root/'cohorts.sql').read_text()).fetchall()
assert len(rows)==8 and all(0<=a<=b<=c<=total for _,total,a,b,c in rows)
print(rows, list(map(sum,list(zip(*rows))[1:])))
with (root/'cohorts.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['cohort','buyers','by30','by60','by90'])
    w.writerows(rows)
out=root.parent/'docs/retail/index.html'
out.parent.mkdir(exist_ok=True,parents=True)
out.write_text((root/'template.html').read_text(encoding='utf8').replace('ROWS_HERE',json.dumps(rows)),encoding='utf8')
from analysis import run
from powerbi import generate
results=run(db,root)
generate(root)
out.write_text(out.read_text(encoding='utf8').replace('RESULTS_HERE',json.dumps(results)),encoding='utf8')
