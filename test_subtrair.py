import unittest
from subtrair import subtracao
class TestCalculadora(unittest.TestCase):
        def test_subtracao(self):
            self.assertEqual(subtracao(4, 2), 2) 

if __name__ == "_main_":   
        unittest.main()       