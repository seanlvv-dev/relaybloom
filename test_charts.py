"""The kiosk build gate. Use PyCharm's unittest runner (or unittest from standard Python)."""
from pathlib import Path
import json
import unittest
from charts import compile_chart
class TestRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.courses=[compile_chart(k) for k in range(27,31)]
    def test_equal_opportunity(self):
        for track in self.courses:
            for offset in (0,10):
                self.assertEqual(sum(n[1] for n in track[offset:offset+10]),5)
    def test_no_triples(self):
        for track in self.courses:
            for (_,a),(_,b),(_,c) in zip(track,track[1:],track[2:]):
                self.assertNotEqual((a,b),(b,c))
    def test_nonintersecting_windows(self):
        for track in self.courses:
            for (a,_),(b,_) in zip(track,track[1:]):
                self.assertGreater(b-a,420)
            self.assertLess(track[-1][0]+210,20000)
            self.assertGreaterEqual(track[0][0],1000)
    def test_replay_seeds(self):
        self.assertEqual(self.courses,[compile_chart(k) for k in range(27,31)])
    def test_kiosk_has_levels(self):
        self.assertEqual(4,len({str(t) for t in self.courses}))
        self.assertTrue(all(len(t)==20 for t in self.courses))
        root=Path(__file__).resolve().parent
        self.assertIn('src=course.js',(root/'index.html').read_text(encoding='utf8'))
    def test_write_release(self):
        data='const rounds='+json.dumps(self.courses,separators=(',',':'))+';\n'
        root=Path(__file__).resolve().parent
        (root/'course.js').write_text(data,encoding='utf8')
        self.assertEqual((root/'course.js').read_text(encoding='utf8'),data)
if __name__=='__main__':unittest.main()
