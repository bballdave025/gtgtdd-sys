import unittest
import metrics
import json
class Tests(unittest.TestCase):
    def test_cosine(self):
        self.assertAlmostEqual(metrics.cosine({'a':2},{'a':3}),1)
        self.assertEqual(metrics.cosine({'a':1},{'b':1}),0)
    def test_frozen_replay(self):
        f=json.loads(metrics.read('frozen_features.json'))
        s=json.loads(metrics.read('scores.json'))
        self.assertEqual(metrics.score(metrics.read('resume_v3.txt'),f),s['v3']['resume'])
    def test_selection(self):
        s=json.loads(metrics.read('scores.json'))
        for corpus in ('resume','combined'):
            for m in ('requirement_coverage','evidence_strength'):
                self.assertGreaterEqual(s['v3'][corpus][m],s['v2'][corpus][m])
            self.assertTrue(s['v3'][corpus]['lexical_ceiling_pass'])
        self.assertTrue(s['v3']['combined']['claim_audit_pass'])
if __name__=='__main__': unittest.main()
