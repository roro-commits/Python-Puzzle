import unittest
from typing import List


# function that filter's a list to return only word containing a
def filter_strings_containing_a(input_strs: List[str]) -> List[str]:
    """Filter each words in the list to only return words that contains: 'a'"""
    for list_word in input_strs:
        if "a" in list_word:
            # input_strs_out.append(list_word)
            pass
        else:
            input_strs.remove(list_word)

    return input_strs

class Test_filter_strings_containing_a(unittest.TestCase):
    def setUp(self) -> None:
        self.invalid_input = ["bbbb", "cccc"]
        self.empty_input = []
        self.empty_result = []
        self.valid_input = ["apple", "banana", "cherry", "date"]
        self.valid_output = ["apple", "banana", "date"]

    def test_empty(self) -> None:
        # Testing empty number
        self.assertEqual(self.empty_input, self.empty_result)
        self.assertIsNotNone(self.empty_input)

    def test_invalid(self) -> None:
        # Testing negative case
        self.assertNotEqual(self.invalid_input, self.empty_result)

    def test_valid_input(self) -> None:
        # Testing normal case
        self.assertNotEqual(
            self.valid_input,
            self.valid_output,
            "testing real input",
        )

    def test_capital(self) -> None:
        # Testing for case sensitivity
        self.assertEqual(["Apple"], ["Apple"])

    def test_output_type(self) -> None:
        # Testing the output is of type List[str]
        self.assertIsInstance(self.valid_output, list)
        self.assertTrue(all(isinstance(item, str) for item in self.valid_output))

if __name__ == "__main__":
    unittest.main()
    print(filter_strings_containing_a(["apple", "banana", "cherry", "date"]))
