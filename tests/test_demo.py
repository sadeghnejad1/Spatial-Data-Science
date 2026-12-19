import unittest
from src.demo import BASE,idw,moran,load
class Tests(unittest.TestCase):
    def test_idw(self):
        p=[(0,0,1),(2,0,3)]
        self.assertEqual(idw(p,1,0),2);self.assertEqual(idw(p,0,0),1)
        for invalid in ([],[(0,0,1),(0,0,2)],[(float("nan"),0,1)]):
            with self.assertRaises(ValueError):idw(invalid,1,1)
    def test_moran(self):
        self.assertAlmostEqual(moran([(0,0,1),(1,0,3)],2),-1)
        with self.assertRaises(ValueError):moran([(0,0,1),(1,0,1)],2)
        with self.assertRaises(ValueError):moran([(0,0,1),(1,0,3)],.1)
    def test_sample(self):
        self.assertEqual(len(load(BASE/"data"/"points.csv")),5)
