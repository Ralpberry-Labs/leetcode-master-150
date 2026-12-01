import unittest

from solutions import advanced_graphs as ag
from solutions import bit_math as bm
from solutions import dp_1d as d1
from solutions import dp_2d as d2
from solutions import graphs as gr
from solutions import greedy_intervals as gi
from solutions.structures import GraphNode


class Graphs(unittest.TestCase):
    def test_islands(self):
        grid = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
        self.assertEqual(gr.num_islands(grid), 3)

    def test_max_area(self):
        grid = [[0, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0], [1, 1, 1, 1]]
        self.assertEqual(gr.max_area_of_island(grid), 4)
        self.assertEqual(gr.max_area_of_island([[0, 0]]), 0)

    def test_clone_graph(self):
        nodes = [GraphNode(i) for i in range(1, 5)]
        links = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [0, 2]}
        for i, nbs in links.items():
            nodes[i].neighbors = [nodes[j] for j in nbs]
        copy = gr.clone_graph(nodes[0])
        self.assertIsNot(copy, nodes[0])
        self.assertEqual([n.val for n in copy.neighbors], [2, 4])
        self.assertIs(copy.neighbors[0].neighbors[0], copy)

    def test_rotting(self):
        self.assertEqual(gr.oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)
        self.assertEqual(gr.oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)
        self.assertEqual(gr.oranges_rotting([[0, 2]]), 0)

    def test_pacific_atlantic(self):
        heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
        expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
        self.assertEqual(gr.pacific_atlantic(heights), expected)

    def test_surrounded(self):
        board = [list("XXXX"), list("XOOX"), list("XXOX"), list("XOXX")]
        gr.solve_surrounded(board)
        self.assertEqual(["".join(r) for r in board], ["XXXX", "XXXX", "XXXX", "XOXX"])

    def test_courses(self):
        self.assertTrue(gr.can_finish(2, [[1, 0]]))
        self.assertFalse(gr.can_finish(2, [[1, 0], [0, 1]]))
        order = gr.find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
        self.assertEqual(order[0], 0)
        self.assertEqual(order[-1], 3)
        self.assertEqual(gr.find_order(2, [[0, 1], [1, 0]]), [])

    def test_redundant(self):
        self.assertEqual(gr.find_redundant_connection([[1, 2], [1, 3], [2, 3]]), [2, 3])
        self.assertEqual(gr.find_redundant_connection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]), [1, 4])

    def test_word_ladder(self):
        words = ["hot", "dot", "dog", "lot", "log", "cog"]
        self.assertEqual(gr.ladder_length("hit", "cog", words), 5)
        self.assertEqual(gr.ladder_length("hit", "cog", words[:-1]), 0)

    def test_provinces(self):
        self.assertEqual(gr.find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]), 2)

    def test_bipartite(self):
        self.assertFalse(gr.is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]))
        self.assertTrue(gr.is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]))


class AdvancedGraphs(unittest.TestCase):
    def test_network_delay(self):
        self.assertEqual(ag.network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)
        self.assertEqual(ag.network_delay_time([[1, 2, 1]], 2, 2), -1)

    def test_min_cost_points(self):
        self.assertEqual(ag.min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]), 20)

    def test_swim(self):
        self.assertEqual(ag.swim_in_water([[0, 2], [1, 3]]), 3)
        grid = [[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]
        self.assertEqual(ag.swim_in_water(grid), 16)

    def test_cheapest_flights(self):
        flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
        self.assertEqual(ag.find_cheapest_price(4, flights, 0, 3, 1), 700)
        self.assertEqual(ag.find_cheapest_price(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500)

    def test_itinerary(self):
        tickets = [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]
        self.assertEqual(ag.find_itinerary(tickets), ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"])
        self.assertEqual(ag.find_itinerary([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]), ["JFK", "NRT", "JFK", "KUL"])

    def test_min_effort(self):
        self.assertEqual(ag.minimum_effort_path([[1, 2, 2], [3, 8, 2], [5, 3, 5]]), 2)
        self.assertEqual(ag.minimum_effort_path([[1, 2, 3], [3, 8, 4], [5, 3, 5]]), 1)


class OneDimensionalDP(unittest.TestCase):
    def test_stairs(self):
        self.assertEqual(d1.climb_stairs(2), 2)
        self.assertEqual(d1.climb_stairs(5), 8)
        self.assertEqual(d1.min_cost_climbing_stairs([10, 15, 20]), 15)
        self.assertEqual(d1.min_cost_climbing_stairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]), 6)

    def test_robbers(self):
        self.assertEqual(d1.rob([2, 7, 9, 3, 1]), 12)
        self.assertEqual(d1.rob_circular([2, 3, 2]), 3)
        self.assertEqual(d1.rob_circular([1, 2, 3, 1]), 4)

    def test_palindromes(self):
        self.assertIn(d1.longest_palindrome("babad"), ("bab", "aba"))
        self.assertEqual(d1.longest_palindrome("cbbd"), "bb")
        self.assertEqual(d1.count_substrings("aaa"), 6)

    def test_decode(self):
        self.assertEqual(d1.num_decodings("12"), 2)
        self.assertEqual(d1.num_decodings("226"), 3)
        self.assertEqual(d1.num_decodings("06"), 0)
        self.assertEqual(d1.num_decodings("10"), 1)

    def test_coin_change(self):
        self.assertEqual(d1.coin_change([1, 2, 5], 11), 3)
        self.assertEqual(d1.coin_change([2], 3), -1)
        self.assertEqual(d1.coin_change([1], 0), 0)

    def test_max_product(self):
        self.assertEqual(d1.max_product([2, 3, -2, 4]), 6)
        self.assertEqual(d1.max_product([-2, 0, -1]), 0)
        self.assertEqual(d1.max_product([-2, 3, -4]), 24)

    def test_word_break(self):
        self.assertTrue(d1.word_break("leetcode", ["leet", "code"]))
        self.assertFalse(d1.word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_lis(self):
        self.assertEqual(d1.length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(d1.length_of_lis([7, 7, 7]), 1)

    def test_partition(self):
        self.assertTrue(d1.can_partition([1, 5, 11, 5]))
        self.assertFalse(d1.can_partition([1, 2, 3, 5]))


class TwoDimensionalDP(unittest.TestCase):
    def test_unique_paths(self):
        self.assertEqual(d2.unique_paths(3, 7), 28)
        self.assertEqual(d2.unique_paths(3, 2), 3)

    def test_lcs(self):
        self.assertEqual(d2.longest_common_subsequence("abcde", "ace"), 3)
        self.assertEqual(d2.longest_common_subsequence("abc", "def"), 0)

    def test_cooldown(self):
        self.assertEqual(d2.max_profit_cooldown([1, 2, 3, 0, 2]), 3)
        self.assertEqual(d2.max_profit_cooldown([1]), 0)

    def test_change(self):
        self.assertEqual(d2.change(5, [1, 2, 5]), 4)
        self.assertEqual(d2.change(3, [2]), 0)

    def test_target_sum(self):
        self.assertEqual(d2.find_target_sum_ways([1, 1, 1, 1, 1], 3), 5)
        self.assertEqual(d2.find_target_sum_ways([1], 2), 0)
        self.assertEqual(d2.find_target_sum_ways([0, 0, 1], 1), 4)

    def test_interleave(self):
        self.assertTrue(d2.is_interleave("aabcc", "dbbca", "aadbbcbcac"))
        self.assertFalse(d2.is_interleave("aabcc", "dbbca", "aadbbbaccc"))

    def test_edit_distance(self):
        self.assertEqual(d2.min_distance("horse", "ros"), 3)
        self.assertEqual(d2.min_distance("intention", "execution"), 5)

    def test_burst_balloons(self):
        self.assertEqual(d2.max_coins([3, 1, 5, 8]), 167)
        self.assertEqual(d2.max_coins([1, 5]), 10)

    def test_regex(self):
        self.assertFalse(d2.is_match("aa", "a"))
        self.assertTrue(d2.is_match("aa", "a*"))
        self.assertTrue(d2.is_match("ab", ".*"))
        self.assertTrue(d2.is_match("aab", "c*a*b"))
        self.assertFalse(d2.is_match("mississippi", "mis*is*p*."))


class GreedyIntervals(unittest.TestCase):
    def test_max_subarray(self):
        self.assertEqual(gi.max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(gi.max_subarray([-3, -1]), -1)

    def test_jumps(self):
        self.assertTrue(gi.can_jump([2, 3, 1, 1, 4]))
        self.assertFalse(gi.can_jump([3, 2, 1, 0, 4]))
        self.assertEqual(gi.jump([2, 3, 1, 1, 4]), 2)
        self.assertEqual(gi.jump([0]), 0)

    def test_gas_station(self):
        self.assertEqual(gi.can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)
        self.assertEqual(gi.can_complete_circuit([2, 3, 4], [3, 4, 3]), -1)

    def test_intervals(self):
        self.assertEqual(gi.merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]), [[1, 6], [8, 10], [15, 18]])
        self.assertEqual(gi.merge_intervals([[1, 4], [4, 5]]), [[1, 5]])
        self.assertEqual(gi.insert_interval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])
        self.assertEqual(gi.insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
                         [[1, 2], [3, 10], [12, 16]])
        self.assertEqual(gi.erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]), 1)
        self.assertEqual(gi.erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]), 2)

    def test_partition_labels(self):
        self.assertEqual(gi.partition_labels("ababcbacadefegdehijhklij"), [9, 7, 8])


class BitMath(unittest.TestCase):
    def test_single_number(self):
        self.assertEqual(bm.single_number([4, 1, 2, 1, 2]), 4)

    def test_hamming(self):
        self.assertEqual(bm.hamming_weight(11), 3)
        self.assertEqual(bm.hamming_weight(2147483645), 30)

    def test_rotate(self):
        m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        bm.rotate(m)
        self.assertEqual(m, [[7, 4, 1], [8, 5, 2], [9, 6, 3]])


if __name__ == "__main__":
    unittest.main()
