import unittest
from converter import convert_measurements

class TestFixedConverter(unittest.TestCase):

    def test_example_aa(self):
        """aa -> [1]"""
        result = convert_measurements("aa")
        expected = [1]
        print(f"aa -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_abbcc(self):
        """abbcc -> [2, 6]"""
        result = convert_measurements("abbcc")
        expected = [2, 6]  # a=1 -> b=2, b=2 -> c+c=3+3=6
        print(f"abbcc -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_dz_a_aazzaaa(self):
        """dz_a_aazzaaa -> [28, 53, 1]"""
        result = convert_measurements("dz_a_aazzaaa")
        expected = [28, 53, 1]
        print(f"dz_a_aazzaaa -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_a_(self):
        """a_ -> [0]"""
        result = convert_measurements("a_")
        expected = [0]
        print(f"a_ -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_abcdabcdab(self):
        """abcdabcdab -> [2, 7, 7]"""
        result = convert_measurements("abcdabcdab")
        expected = [2, 7, 7]
        print(f"abcdabcdab -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_abcdabcdab_(self):
        """abcdabcdab_ -> [2, 7, 7, 0]"""
        result = convert_measurements("abcdabcdab_")
        expected = [2, 7, 7, 0]
        print(f"abcdabcdab_ -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_zdaaaaaaaabaaaaaaaabaaaaaaaabbaa(self):
        """zdaaaaaaaabaaaaaaaabaaaaaaaabbaa -> [34]"""
        result = convert_measurements("zdaaaaaaaabaaaaaaaabaaaaaaaabbaa")
        expected = [34]
        print(f"zdaaaaaaaabaaaaaaaabaaaaaaaabbaa -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_zza_long(self):
        """zza_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_ -> [26]"""
        input_str = "zza_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_a_"
        result = convert_measurements(input_str)
        expected = [26]
        print(f"zza_long -> {result}, expected: {expected}")
        self.assertEqual(result, expected)

    def test_example_za_a_a_a_a_a_a_a_a_a_a_a_a_azaaa(self):
        """za_a_a_a_a_a_a_a_a_a_a_a_a_azaaa -> [40, 1]"""
        input_str = "za_a_a_a_a_a_a_a_a_a_a_a_a_azaaa"
        result = convert_measurements(input_str)
        expected = [40, 1]
        print(f"za_a_a_a_a_a_a_a_a_a_a_a_a_azaaa -> {result}, expected: {expected}")
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
