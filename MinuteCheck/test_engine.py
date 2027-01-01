from datetime import date
import unittest
from unittest.mock import patch, MagicMock
from engine import fields, draft, register, retrieve, ask, ROOT

class Tests(unittest.TestCase):
    def test_owner(self):
        self.assertEqual(fields('Mira will verify by 2027-01-02.'), ('Mira','2027-01-02'))
    def test_unknown(self):
        self.assertEqual(fields('We will review by Friday.'), ('',''))
    def test_invalid(self):
        self.assertEqual(fields('Lee to sign by 2027-02-29.'), ('Lee',''))
    def test_workflow(self):
        rows = draft((ROOT/'demo.txt').read_text().splitlines())
        day = date(2027,1,7)
        self.assertEqual([x[-1] for x in register(rows, day)], ['Review']*4)
        for r in rows:
            r['Reviewed'] = True
        self.assertEqual([x[-1] for x in register(rows, day)], ['Overdue','Open','Incomplete','Incomplete'])
        rows[1]['Closed'] = True
        self.assertEqual(register(rows,day)[0][-1], 'Closed')
    def test_search(self):
        self.assertEqual(retrieve(['Pilot launch','Tax code'],'tax'),{'2':'Tax code'})
        self.assertFalse(retrieve(['Pilot launch'],'tax'))
    @patch('engine.urllib.request.urlopen')
    def test_bad_reference(self, mock):
        mock.return_value.__enter__.return_value.read.return_value = b'{"response":"Yes [99]"}'
        self.assertIn('No verifiable',ask({'1':'Pilot launch'},'Launch?'))
    def test_app(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_file(str(ROOT/'app.py')).run(timeout=20)
        self.assertFalse(app.exception)
        self.assertEqual([x.value for x in app.metric],['4','8','0','1'])
        app.text_area[0].set_value('Iris will check the totals.').run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[1].value,'1')
