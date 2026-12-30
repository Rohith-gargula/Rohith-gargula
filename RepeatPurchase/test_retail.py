import csv,json,unittest,sqlite3
from pathlib import Path
from analysis import power
base=Path(__file__).parent
def read(name):
    with (base/name).open() as f:return list(csv.reader(f))[1:]
class Checks(unittest.TestCase):
    def test_cohorts(self):
        rows=read('cohorts.csv')
        self.assertEqual([sum(int(r[i]) for r in rows) for i in range(1,5)],[2432,352,721,991])
    def test_cutoff(self):
        db=sqlite3.connect(':memory:')
        db.execute('create table days(buyer,day,pennies)')
        db.executemany('insert into days values(1,?,100)',[('2011-05-31',),('2011-08-29',),('2011-08-30',)])
        self.assertEqual(db.execute((base/'features.sql').read_text(),{'cut':'2011-05-31'}).fetchone(),(0,1,1,0,1))
    def test_size(self):
        self.assertEqual(power(639/2080,.05),1392)
    def test_segments(self):
        self.assertEqual([sum(int(r[i]) for r in read('segments.csv')) for i in (1,2)],[2298,793])
    def test_report(self):
        model=json.loads((base/'PowerBI/Retention.SemanticModel/model.bim').read_text())
        tables={t['name']:{f['name'] for f in t['columns']+t['measures']} for t in model['model']['tables']}
        visuals=list((base/'PowerBI').rglob('visual.json'))
        self.assertEqual(len(visuals),16)
        for v in visuals:
            for role in json.loads(v.read_text())['visual']['query']['queryState'].values():
                table,key=role['projections'][0]['queryRef'].split('.')
                self.assertIn(key,tables[table])
