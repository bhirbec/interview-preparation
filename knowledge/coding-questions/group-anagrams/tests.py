import unittest


def normalize_groups(groups):
  return sorted(sorted(group) for group in groups)


class TestGroupAnagrams(unittest.TestCase):
  def assert_groups_equal(self, actual, expected):
    self.assertEqual(normalize_groups(actual), normalize_groups(expected))

  def test_example_groups(self):
    self.assert_groups_equal(
        group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
        [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]])

  def test_empty_input(self):
    self.assertEqual(group_anagrams([]), [])

  def test_single_string(self):
    self.assertEqual(group_anagrams(["abc"]), [["abc"]])

  def test_empty_strings_share_a_group(self):
    self.assert_groups_equal(group_anagrams(["", "", "b"]), [["", ""], ["b"]])

  def test_duplicates_are_preserved(self):
    self.assert_groups_equal(group_anagrams(["ab", "ba", "ab"]), [["ab", "ba", "ab"]])

  def test_non_anagrams_stay_separate(self):
    self.assert_groups_equal(group_anagrams(["abc", "def", "ghi"]),
                             [["abc"], ["def"], ["ghi"]])

  def test_multiple_anagram_groups(self):
    self.assert_groups_equal(
        group_anagrams(["listen", "silent", "enlist", "google", "gooegl", "cat", "act"]),
        [["listen", "silent", "enlist"], ["google", "gooegl"], ["cat", "act"]])

  def test_repeated_letters_distinguish_groups(self):
    self.assert_groups_equal(group_anagrams(["abb", "bab", "bba", "bbb"]),
                             [["abb", "bab", "bba"], ["bbb"]])


if __name__ == '__main__':
  unittest.main()
