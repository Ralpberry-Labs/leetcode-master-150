import unittest

from solutions import backtracking as bt
from solutions import heap as hp
from solutions import linked_list as ll
from solutions import trees as tr
from solutions import tries as tri
from solutions.structures import (ListNode, RandomNode, build_list, build_tree, find, list_values,
                                  tree_values)


class LinkedList(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(list_values(ll.reverse_list(build_list([1, 2, 3, 4, 5]))), [5, 4, 3, 2, 1])
        self.assertIsNone(ll.reverse_list(None))

    def test_merge_two(self):
        merged = ll.merge_two_lists(build_list([1, 2, 4]), build_list([1, 3, 4]))
        self.assertEqual(list_values(merged), [1, 1, 2, 3, 4, 4])

    def test_cycle(self):
        head = build_list([3, 2, 0, -4])
        self.assertFalse(ll.has_cycle(head))
        head.next.next.next.next = head.next
        self.assertTrue(ll.has_cycle(head))

    def test_reorder(self):
        for values, expected in (([1, 2, 3, 4], [1, 4, 2, 3]), ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]), ([1], [1])):
            head = build_list(values)
            ll.reorder_list(head)
            self.assertEqual(list_values(head), expected)

    def test_remove_nth(self):
        self.assertEqual(list_values(ll.remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 2)), [1, 2, 3, 5])
        self.assertEqual(list_values(ll.remove_nth_from_end(build_list([1]), 1)), [])

    def test_copy_random(self):
        a, b, c = RandomNode(7), RandomNode(13), RandomNode(11)
        a.next, b.next = b, c
        b.random, c.random = a, a
        copy = ll.copy_random_list(a)
        self.assertIsNot(copy, a)
        self.assertEqual([copy.val, copy.next.val, copy.next.next.val], [7, 13, 11])
        self.assertIs(copy.next.random, copy)
        self.assertIsNone(copy.random)

    def test_add_two_numbers(self):
        self.assertEqual(list_values(ll.add_two_numbers(build_list([2, 4, 3]), build_list([5, 6, 4]))), [7, 0, 8])
        self.assertEqual(list_values(ll.add_two_numbers(build_list([9, 9]), build_list([1]))), [0, 0, 1])

    def test_find_duplicate(self):
        self.assertEqual(ll.find_duplicate([1, 3, 4, 2, 2]), 2)
        self.assertEqual(ll.find_duplicate([3, 1, 3, 4, 2]), 3)

    def test_lru(self):
        cache = ll.LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)
        cache.put(3, 3)
        self.assertEqual(cache.get(2), -1)
        cache.put(4, 4)
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)

    def test_merge_k(self):
        lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6]), None]
        self.assertEqual(list_values(ll.merge_k_lists(lists)), [1, 1, 2, 3, 4, 4, 5, 6])

    def test_reverse_k_group(self):
        self.assertEqual(list_values(ll.reverse_k_group(build_list([1, 2, 3, 4, 5]), 2)), [2, 1, 4, 3, 5])
        self.assertEqual(list_values(ll.reverse_k_group(build_list([1, 2, 3, 4, 5]), 3)), [3, 2, 1, 4, 5])


class Trees(unittest.TestCase):
    def test_invert(self):
        self.assertEqual(tree_values(tr.invert_tree(build_tree([4, 2, 7, 1, 3, 6, 9]))), [4, 7, 2, 9, 6, 3, 1])

    def test_depth_diameter_balanced(self):
        root = build_tree([3, 9, 20, None, None, 15, 7])
        self.assertEqual(tr.max_depth(root), 3)
        self.assertTrue(tr.is_balanced(root))
        self.assertFalse(tr.is_balanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])))
        self.assertEqual(tr.diameter_of_binary_tree(build_tree([1, 2, 3, 4, 5])), 3)

    def test_same_and_subtree(self):
        self.assertTrue(tr.is_same_tree(build_tree([1, 2, 3]), build_tree([1, 2, 3])))
        self.assertFalse(tr.is_same_tree(build_tree([1, 2]), build_tree([1, None, 2])))
        self.assertTrue(tr.is_subtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])))
        self.assertFalse(tr.is_subtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])))

    def test_lca_bst(self):
        root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
        self.assertEqual(tr.lowest_common_ancestor_bst(root, find(root, 2), find(root, 8)).val, 6)
        self.assertEqual(tr.lowest_common_ancestor_bst(root, find(root, 2), find(root, 4)).val, 2)

    def test_level_order_and_right_view(self):
        root = build_tree([3, 9, 20, None, None, 15, 7])
        self.assertEqual(tr.level_order(root), [[3], [9, 20], [15, 7]])
        self.assertEqual(tr.right_side_view(build_tree([1, 2, 3, None, 5, None, 4])), [1, 3, 4])

    def test_good_nodes(self):
        self.assertEqual(tr.good_nodes(build_tree([3, 1, 4, 3, None, 1, 5])), 4)

    def test_valid_bst(self):
        self.assertTrue(tr.is_valid_bst(build_tree([2, 1, 3])))
        self.assertFalse(tr.is_valid_bst(build_tree([5, 1, 4, None, None, 3, 6])))
        self.assertFalse(tr.is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])))

    def test_kth_smallest(self):
        self.assertEqual(tr.kth_smallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3), 3)

    def test_build_pre_in(self):
        root = tr.build_tree_pre_in([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
        self.assertEqual(tree_values(root), [3, 9, 20, None, None, 15, 7])

    def test_max_path_sum(self):
        self.assertEqual(tr.max_path_sum(build_tree([-10, 9, 20, None, None, 15, 7])), 42)
        self.assertEqual(tr.max_path_sum(build_tree([-3])), -3)

    def test_codec(self):
        codec = tr.Codec()
        values = [1, 2, 3, None, None, 4, 5]
        self.assertEqual(tree_values(codec.deserialize(codec.serialize(build_tree(values)))), values)
        self.assertIsNone(codec.deserialize(codec.serialize(None)))

    def test_lca(self):
        root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
        self.assertEqual(tr.lowest_common_ancestor(root, find(root, 5), find(root, 1)).val, 3)
        self.assertEqual(tr.lowest_common_ancestor(root, find(root, 5), find(root, 4)).val, 5)


class Heap(unittest.TestCase):
    def test_kth_largest_stream(self):
        k = hp.KthLargest(3, [4, 5, 8, 2])
        self.assertEqual([k.add(v) for v in (3, 5, 10, 9, 4)], [4, 5, 5, 8, 8])

    def test_last_stone(self):
        self.assertEqual(hp.last_stone_weight([2, 7, 4, 1, 8, 1]), 1)

    def test_k_closest(self):
        self.assertEqual(hp.k_closest([[1, 3], [-2, 2]], 1), [[-2, 2]])

    def test_kth_largest(self):
        self.assertEqual(hp.find_kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(hp.find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)

    def test_task_scheduler(self):
        self.assertEqual(hp.least_interval(["A", "A", "A", "B", "B", "B"], 2), 8)
        self.assertEqual(hp.least_interval(["A", "C", "A", "B", "D", "B"], 1), 6)

    def test_twitter(self):
        t = hp.Twitter()
        t.postTweet(1, 5)
        self.assertEqual(t.getNewsFeed(1), [5])
        t.follow(1, 2)
        t.postTweet(2, 6)
        self.assertEqual(t.getNewsFeed(1), [6, 5])
        t.unfollow(1, 2)
        self.assertEqual(t.getNewsFeed(1), [5])

    def test_median_finder(self):
        mf = hp.MedianFinder()
        mf.addNum(1)
        mf.addNum(2)
        self.assertEqual(mf.findMedian(), 1.5)
        mf.addNum(3)
        self.assertEqual(mf.findMedian(), 2.0)


class Backtracking(unittest.TestCase):
    def test_subsets(self):
        self.assertEqual(sorted(bt.subsets([1, 2, 3])), sorted([[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]))

    def test_combination_sum(self):
        self.assertEqual(sorted(bt.combination_sum([2, 3, 6, 7], 7)), [[2, 2, 3], [7]])

    def test_permute(self):
        self.assertEqual(len(bt.permute([1, 2, 3])), 6)
        self.assertEqual(len({tuple(p) for p in bt.permute([1, 2, 3, 4])}), 24)

    def test_subsets_with_dup(self):
        self.assertEqual(sorted(bt.subsets_with_dup([1, 2, 2])), sorted([[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]))

    def test_combination_sum2(self):
        self.assertEqual(sorted(bt.combination_sum2([10, 1, 2, 7, 6, 1, 5], 8)), [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]])

    def test_word_search(self):
        board = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
        self.assertTrue(bt.exist([row[:] for row in board], "ABCCED"))
        self.assertTrue(bt.exist([row[:] for row in board], "SEE"))
        self.assertFalse(bt.exist([row[:] for row in board], "ABCB"))

    def test_partition(self):
        self.assertEqual(sorted(bt.partition("aab")), [["a", "a", "b"], ["aa", "b"]])

    def test_letter_combinations(self):
        self.assertEqual(bt.letter_combinations("23"), ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"])
        self.assertEqual(bt.letter_combinations(""), [])

    def test_n_queens(self):
        self.assertEqual(len(bt.solve_n_queens(4)), 2)
        self.assertEqual(len(bt.solve_n_queens(8)), 92)
        self.assertIn([".Q..", "...Q", "Q...", "..Q."], bt.solve_n_queens(4))

    def test_generate_parenthesis(self):
        self.assertEqual(sorted(bt.generate_parenthesis(3)), ["((()))", "(()())", "(())()", "()(())", "()()()"])


class Tries(unittest.TestCase):
    def test_trie(self):
        t = tri.Trie()
        t.insert("apple")
        self.assertTrue(t.search("apple"))
        self.assertFalse(t.search("app"))
        self.assertTrue(t.startsWith("app"))
        t.insert("app")
        self.assertTrue(t.search("app"))

    def test_word_dictionary(self):
        wd = tri.WordDictionary()
        for w in ("bad", "dad", "mad"):
            wd.addWord(w)
        self.assertFalse(wd.search("pad"))
        self.assertTrue(wd.search("bad"))
        self.assertTrue(wd.search(".ad"))
        self.assertTrue(wd.search("b.."))

    def test_word_search_ii(self):
        board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
        self.assertEqual(sorted(tri.find_words(board, ["oath", "pea", "eat", "rain"])), ["eat", "oath"])


if __name__ == "__main__":
    unittest.main()
