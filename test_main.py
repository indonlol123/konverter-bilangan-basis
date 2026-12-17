import unittest
from main import konversi
class T(unittest.TestCase):
    def test_basis(self):
        self.assertEqual(konversi("255",10,16),"FF"); self.assertEqual(konversi("1010",2,10),"10")
if __name__=="__main__": unittest.main()
