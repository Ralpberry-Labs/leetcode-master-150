import random
import unittest

from solutions import arrays_hashing as ah
from solutions import binary_search as bs
from solutions import prefix_sum as ps
from solutions import sliding_window as sw
from solutions import stack as st
from solutions import two_pointers as tp


class ArraysHashing(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(ah.two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(ah.two_sum([3, 3], 6), [0, 1])

    def test_contains_duplicate(self):
        self.assertTrue(ah.contains_duplicate([1, 2, 3, 1]))
        self.assertFalse(ah.contains_duplicate([1, 2, 3, 4]))

    def test_is_anagram(self):
        self.assertTrue(ah.is_anagram("anagram", "nagaram"))
        self.assertFalse(ah.is_anagram("rat", "car"))

    def test_group_anagrams(self):
        groups = ah.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        self.assertEqual(sorted(sorted(g) for g in groups), [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]])

    def test_top_k(self):
        self.assertEqual(sorted(ah.top_k_frequent([1, 1, 1, 2, 2, 3], 2)), [1, 2])

    def test_product_except_self(self):
        self.assertEqual(ah.product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(ah.product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_valid_sudoku(self):
        board = [["." for _ in range(9)] for _ in range(9)]
        board[0][0] = "5"
        board[1][1] = "5"
        self.assertFalse(ah.is_valid_sudoku(board))
        board[1][1] = "3"
        self.assertTrue(ah.is_valid_sudoku(board))

    def test_longest_consecutive(self):
        self.assertEqual(ah.longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(ah.longest_consecutive([]), 0)

    def test_majority(self):
        self.assertEqual(ah.majority_element([2, 2, 1, 1, 1, 2, 2]), 2)

    def test_first_missing_positive(self):
        self.assertEqual(ah.first_missing_positive([1, 2, 0]), 3)
        self.assertEqual(ah.first_missing_positive([3, 4, -1, 1]), 2)
        self.assertEqual(ah.first_missing_positive([7, 8, 9, 11, 12]), 1)

    def test_randomized_set(self):
        rs = ah.RandomizedSet()
        self.assertTrue(rs.insert(1))
        self.assertFalse(rs.remove(2))
        self.assertTrue(rs.insert(2))
        self.assertIn(rs.getRandom(), (1, 2))
        self.assertTrue(rs.remove(1))
        self.assertFalse(rs.insert(2))
        self.assertEqual(rs.getRandom(), 2)

    def test_isomorphic(self):
        self.assertTrue(ah.is_isomorphic("egg", "add"))
        self.assertFalse(ah.is_isomorphic("foo", "bar"))
        self.assertFalse(ah.is_isomorphic("badc", "baba"))


class TwoPointers(unittest.TestCase):
    def test_palindrome(self):
        self.assertTrue(tp.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(tp.is_palindrome("race a car"))

    def test_two_sum_sorted(self):
        self.assertEqual(tp.two_sum_sorted([2, 7, 11, 15], 9), [1, 2])

    def test_three_sum(self):
        self.assertEqual(sorted(tp.three_sum([-1, 0, 1, 2, -1, -4])), [[-1, -1, 2], [-1, 0, 1]])
        self.assertEqual(tp.three_sum([0, 0, 0, 0]), [[0, 0, 0]])

    def test_max_area(self):
        self.assertEqual(tp.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)

    def test_trap(self):
        self.assertEqual(tp.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(tp.trap([4, 2, 0, 3, 2, 5]), 9)

    def test_remove_duplicates(self):
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        k = tp.remove_duplicates(nums)
        self.assertEqual(nums[:k], [0, 1, 2, 3, 4])

    def test_move_zeroes(self):
        nums = [0, 1, 0, 3, 12]
        tp.move_zeroes(nums)
        self.assertEqual(nums, [1, 3, 12, 0, 0])

    def test_sort_colors(self):
        nums = [2, 0, 2, 1, 1, 0]
        tp.sort_colors(nums)
        self.assertEqual(nums, [0, 0, 1, 1, 2, 2])


class SlidingWindow(unittest.TestCase):
    def test_max_profit(self):
        self.assertEqual(sw.max_profit([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(sw.max_profit([7, 6, 4, 3, 1]), 0)

    def test_longest_substring(self):
        self.assertEqual(sw.length_of_longest_substring("abcabcbb"), 3)
        self.assertEqual(sw.length_of_longest_substring("pwwkew"), 3)
        self.assertEqual(sw.length_of_longest_substring("abba"), 2)

    def test_character_replacement(self):
        self.assertEqual(sw.character_replacement("ABAB", 2), 4)
        self.assertEqual(sw.character_replacement("AABABBA", 1), 4)

    def test_check_inclusion(self):
        self.assertTrue(sw.check_inclusion("ab", "eidbaooo"))
        self.assertFalse(sw.check_inclusion("ab", "eidboaoo"))

    def test_min_window(self):
        self.assertEqual(sw.min_window("ADOBECODEBANC", "ABC"), "BANC")
        self.assertEqual(sw.min_window("a", "aa"), "")

    def test_max_sliding_window(self):
        self.assertEqual(sw.max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7])

    def test_min_subarray_len(self):
        self.assertEqual(sw.min_subarray_len(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(sw.min_subarray_len(11, [1, 1, 1]), 0)

    def test_find_anagrams(self):
        self.assertEqual(sw.find_anagrams("cbaebabacd", "abc"), [0, 6])
        self.assertEqual(sw.find_anagrams("abab", "ab"), [0, 1, 2])


class PrefixSums(unittest.TestCase):
    def test_num_array(self):
        na = ps.NumArray([-2, 0, 3, -5, 2, -1])
        self.assertEqual(na.sumRange(0, 2), 1)
        self.assertEqual(na.sumRange(2, 5), -1)

    def test_subarray_sum(self):
        self.assertEqual(ps.subarray_sum([1, 1, 1], 2), 2)
        self.assertEqual(ps.subarray_sum([1, -1, 0], 0), 3)

    def test_pivot(self):
        self.assertEqual(ps.pivot_index([1, 7, 3, 6, 5, 6]), 3)
        self.assertEqual(ps.pivot_index([1, 2, 3]), -1)

    def test_num_matrix(self):
        nm = ps.NumMatrix([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]])
        self.assertEqual(nm.sumRegion(2, 1, 4, 3), 8)
        self.assertEqual(nm.sumRegion(1, 1, 2, 2), 11)

    def test_check_subarray_sum(self):
        self.assertTrue(ps.check_subarray_sum([23, 2, 4, 6, 7], 6))
        self.assertFalse(ps.check_subarray_sum([23, 2, 6, 4, 7], 13))

    def test_div_by_k(self):
        self.assertEqual(ps.subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5), 7)


class Stack(unittest.TestCase):
    def test_valid_parentheses(self):
        self.assertTrue(st.is_valid_parentheses("()[]{}"))
        self.assertFalse(st.is_valid_parentheses("(]"))
        self.assertFalse(st.is_valid_parentheses("("))

    def test_min_stack(self):
        ms = st.MinStack()
        for v in (-2, 0, -3):
            ms.push(v)
        self.assertEqual(ms.getMin(), -3)
        ms.pop()
        self.assertEqual(ms.top(), 0)
        self.assertEqual(ms.getMin(), -2)

    def test_eval_rpn(self):
        self.assertEqual(st.eval_rpn(["2", "1", "+", "3", "*"]), 9)
        self.assertEqual(st.eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]), 22)

    def test_daily_temperatures(self):
        self.assertEqual(st.daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0])

    def test_car_fleet(self):
        self.assertEqual(st.car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)

    def test_histogram(self):
        self.assertEqual(st.largest_rectangle_area([2, 1, 5, 6, 2, 3]), 10)

    def test_next_greater(self):
        self.assertEqual(st.next_greater_element([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1])

    def test_decode_string(self):
        self.assertEqual(st.decode_string("3[a2[c]]"), "accaccacc")
        self.assertEqual(st.decode_string("2[abc]3[cd]ef"), "abcabccdcdcdef")

    def test_simplify_path(self):
        self.assertEqual(st.simplify_path("/home//foo/"), "/home/foo")
        self.assertEqual(st.simplify_path("/../"), "/")
        self.assertEqual(st.simplify_path("/a/./b/../../c/"), "/c")


class BinarySearch(unittest.TestCase):
    def test_search(self):
        self.assertEqual(bs.search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertEqual(bs.search([-1, 0, 3, 5, 9, 12], 2), -1)

    def test_search_matrix(self):
        m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
        self.assertTrue(bs.search_matrix(m, 3))
        self.assertFalse(bs.search_matrix(m, 13))

    def test_koko(self):
        self.assertEqual(bs.min_eating_speed([3, 6, 7, 11], 8), 4)
        self.assertEqual(bs.min_eating_speed([30, 11, 23, 4, 20], 5), 30)

    def test_find_min(self):
        self.assertEqual(bs.find_min([3, 4, 5, 1, 2]), 1)
        self.assertEqual(bs.find_min([11, 13, 15, 17]), 11)

    def test_search_rotated(self):
        self.assertEqual(bs.search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(bs.search_rotated([4, 5, 6, 7, 0, 1, 2], 3), -1)

    def test_time_map(self):
        tm = bs.TimeMap()
        tm.set("foo", "bar", 1)
        self.assertEqual(tm.get("foo", 1), "bar")
        self.assertEqual(tm.get("foo", 3), "bar")
        tm.set("foo", "bar2", 4)
        self.assertEqual(tm.get("foo", 4), "bar2")
        self.assertEqual(tm.get("foo", 0), "")

    def test_median(self):
        self.assertEqual(bs.find_median_sorted_arrays([1, 3], [2]), 2.0)
        self.assertEqual(bs.find_median_sorted_arrays([1, 2], [3, 4]), 2.5)
        rng = random.Random(7)
        for _ in range(200):
            a = sorted(rng.randint(-50, 50) for _ in range(rng.randint(0, 6)))
            b = sorted(rng.randint(-50, 50) for _ in range(rng.randint(1, 6)))
            merged = sorted(a + b)
            n = len(merged)
            expected = merged[n // 2] if n % 2 else (merged[n // 2 - 1] + merged[n // 2]) / 2
            self.assertEqual(bs.find_median_sorted_arrays(a, b), expected)

    def test_search_range(self):
        self.assertEqual(bs.search_range([5, 7, 7, 8, 8, 10], 8), [3, 4])
        self.assertEqual(bs.search_range([5, 7, 7, 8, 8, 10], 6), [-1, -1])

    def test_peak(self):
        self.assertEqual(bs.find_peak_element([1, 2, 3, 1]), 2)
        self.assertIn(bs.find_peak_element([1, 2, 1, 3, 5, 6, 4]), (1, 5))

    def test_ship(self):
        self.assertEqual(bs.ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), 15)
        self.assertEqual(bs.ship_within_days([3, 2, 2, 4, 1, 4], 3), 6)


if __name__ == "__main__":
    unittest.main()
