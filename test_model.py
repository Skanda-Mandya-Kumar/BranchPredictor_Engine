import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        p=Bimodal(4); self.assertFalse(p.predict(0)); p.update(0,True); self.assertTrue(p.predict(0))

if __name__ == "__main__": unittest.main()
