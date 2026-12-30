"""Python 3.11+ standard library. Run with --refresh to replace the ECB snapshot."""
import csv, io, json, sqlite3, sys, urllib.request, zipfile
from pathlib import Path
base = Path(__file__).resolve().parent
rates = base / 'monthly.csv'
url = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip'
codes = ['USD','GBP','PLN','SEK','CHF','INR']
if '--refresh' in sys.argv:
    data = urllib.request.urlopen(url,timeout=60).read()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        rows = csv.DictReader(io.TextIOWrapper(z.open('eurofxref-hist.csv')))
        months = {}
        for r in rows:
            d = r['Date']
            if '2014-12' <= d[:7] <= '2025-12' and d > months.get(d[:7],{}).get('Date',''):
                months[d[:7]] = r
    with rates.open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['date','currency','rate'])
        for m,r in sorted(months.items()):
            for c in codes:
                w.writerow([r['Date'],c,float(r[c])])
db = sqlite3.connect(':memory:')
db.execute('create table rates(day text, currency text, rate real check(rate>0), primary key(day,currency))')
with rates.open() as f:
    db.executemany('insert into rates values(?,?,?)',list(csv.reader(f))[1:])
series = {c:[] for c in codes}
for c,d,x in db.execute((base/'risk.sql').read_text()):
    series[c].append([d,round(x,8)])
for c,rows in series.items():
    assert [d[:7] for d,x in rows]==[f'{y}-{m:02}' for y in range(2015,2026) for m in range(1,13)]
    print(c,len(rows),sorted(x for d,x in rows)[125],max((x,d) for d,x in rows),sum(x>.03 for d,x in rows))
out = base.parent/'docs/fx/index.html'
out.parent.mkdir(exist_ok=True,parents=True)
out.write_text((base/'template.html').read_text(encoding='utf8').replace('DATA_HERE',json.dumps(series)),encoding='utf8')
