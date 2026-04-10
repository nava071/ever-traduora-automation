import unittest
from utils.dict_utils import sort_dict


class TestSortDict(unittest.TestCase):

    # --- Sort by key (default) ---

    def test_sort_by_key_ascending(self):
        result = sort_dict({'b': 2, 'a': 1, 'c': 3})
        self.assertEqual(result, {'a': 1, 'b': 2, 'c': 3})

    def test_sort_by_key_descending(self):
        result = sort_dict({'b': 2, 'a': 1, 'c': 3}, reverse=True)
        self.assertEqual(result, {'c': 3, 'b': 2, 'a': 1})

    def test_sort_by_key_explicit(self):
        result = sort_dict({'c': 3, 'a': 1, 'b': 2}, by='key')
        self.assertEqual(result, {'a': 1, 'b': 2, 'c': 3})

    # --- Sort by value ---

    def test_sort_by_value_ascending(self):
        result = sort_dict({'a': 3, 'b': 1, 'c': 2}, by='value')
        self.assertEqual(result, {'b': 1, 'c': 2, 'a': 3})

    def test_sort_by_value_descending(self):
        result = sort_dict({'a': 3, 'b': 1, 'c': 2}, by='value', reverse=True)
        self.assertEqual(result, {'a': 3, 'c': 2, 'b': 1})

    # --- Edge cases ---

    def test_empty_dict(self):
        result = sort_dict({})
        self.assertEqual(result, {})

    def test_single_item_dict(self):
        result = sort_dict({'a': 1})
        self.assertEqual(result, {'a': 1})

    def test_already_sorted(self):
        result = sort_dict({'a': 1, 'b': 2, 'c': 3})
        self.assertEqual(result, {'a': 1, 'b': 2, 'c': 3})

    # --- Error handling ---

    def test_non_dict_input_raises_type_error(self):
        with self.assertRaises(TypeError):
            sort_dict([1, 2, 3])

    def test_invalid_by_parameter_raises_value_error(self):
        with self.assertRaises(ValueError):
            sort_dict({'a': 1}, by='invalid')

    # --- Verify it returns a new dict (not mutate original) ---

    def test_does_not_mutate_original(self):
        original = {'c': 3, 'a': 1, 'b': 2}
        original_copy = dict(original)
        sort_dict(original)
        self.assertEqual(original, original_copy)


if __name__ == '__main__':
    unittest.main()
