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
    def test_calibration(self):
        c=json.loads(metrics.read('calibration.json'))
        self.assertAlmostEqual(c['jd_self'],1)
        self.assertGreater(c['feature_injection']['0.25']['median'],c['feature_injection']['0']['median'])
        self.assertAlmostEqual(c['lexical']['v4/combined'],c['feature_injection']['0']['median'])
    def test_selection(self):
        s=json.loads(metrics.read('scores.json'))
        for corpus in ('resume','combined'):
            for m in ('requirement_coverage','evidence_strength'):
                self.assertGreaterEqual(s['v3'][corpus][m],s['v2'][corpus][m])
            self.assertGreaterEqual(s['v4'][corpus]['requirement_coverage'],s['v3'][corpus]['requirement_coverage'])
            self.assertGreaterEqual(s['v4'][corpus]['evidence_strength'],s['v3'][corpus]['evidence_strength'])
        self.assertTrue(s['v3']['combined']['claim_audit_pass'])
        self.assertTrue(s['v4']['combined']['claim_audit_pass'])
if __name__=='__main__': unittest.main()
