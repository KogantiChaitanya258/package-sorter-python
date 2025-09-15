import unittest
from sorter import sort

class TestSort(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(sort(10,10,10,1),"STANDARD")

    def test_special_by_volume(self):
        self.assertEqual(sort(100,100,100,10),"SPECIAL")

    def test_special_by_mass(self):
        self.assertEqual(sort(1,1,1,20),"SPECIAL")

    def test_rejected(self):
        self.assertEqual(sort(200,200,200,25),"REJECTED")

if __name__ == "__main__":
    unittest.main()
