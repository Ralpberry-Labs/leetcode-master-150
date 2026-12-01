"""Stage 15: 2-D Dynamic Programming (problems 131-139)."""
from __future__ import annotations

from functools import lru_cache
from typing import List


def unique_paths(m: int, n: int) -> int:
    """LC 62. paths[r][c] = paths[r-1][c] + paths[r][c-1]; one row of memory is enough."""
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


def longest_common_subsequence(a: str, b: str) -> int:
    """LC 1143. Match -> diagonal + 1, otherwise max(up, left)."""
    prev = [0] * (len(b) + 1)
    for ch in a:
        cur = [0] * (len(b) + 1)
        for j, other in enumerate(b, 1):
            cur[j] = prev[j - 1] + 1 if ch == other else max(prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def max_profit_cooldown(prices: List[int]) -> int:
    """LC 309. Three states per day: holding, just sold (cooldown next), resting."""
    hold, sold, rest = float("-inf"), 0, 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return int(max(sold, rest))


def change(amount: int, coins: List[int]) -> int:
    """LC 518. Loop coins on the outside so each combination is counted once (not each order)."""
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


def find_target_sum_ways(nums: List[int], target: int) -> int:
    """LC 494. Positives P satisfy P = (total + target) / 2, so count subsets summing to P."""
    total = sum(nums)
    if abs(target) > total or (total + target) % 2:
        return 0
    goal = (total + target) // 2
    ways = [1] + [0] * goal
    for x in nums:
        for s in range(goal, x - 1, -1):
            ways[s] += ways[s - x]
    return ways[goal]


def is_interleave(s1: str, s2: str, s3: str) -> bool:
    """LC 97. ok[i][j]: can s1[:i] and s2[:j] form s3[:i+j]?"""
    if len(s1) + len(s2) != len(s3):
        return False
    ok = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
    ok[0][0] = True
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i and ok[i - 1][j] and s1[i - 1] == s3[i + j - 1]:
                ok[i][j] = True
            if j and ok[i][j - 1] and s2[j - 1] == s3[i + j - 1]:
                ok[i][j] = True
    return ok[-1][-1]


def min_distance(word1: str, word2: str) -> int:
    """LC 72. Edit distance: insert (left), delete (up), replace (diagonal)."""
    prev = list(range(len(word2) + 1))
    for i, a in enumerate(word1, 1):
        cur = [i] + [0] * len(word2)
        for j, b in enumerate(word2, 1):
            if a == b:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j], cur[j - 1], prev[j - 1])
        prev = cur
    return prev[-1]


def max_coins(nums: List[int]) -> int:
    """LC 312. Choose the LAST balloon to burst in (l, r): its neighbours are then l and r."""
    vals = [1] + nums + [1]
    n = len(vals)
    dp = [[0] * n for _ in range(n)]
    for width in range(2, n):
        for left in range(0, n - width):
            right = left + width
            dp[left][right] = max(
                dp[left][k] + vals[left] * vals[k] * vals[right] + dp[k][right]
                for k in range(left + 1, right)
            )
    return dp[0][n - 1]


def is_match(s: str, p: str) -> bool:
    """LC 10. Memoised (i, j): '*' means skip 'x*' or consume one char if it matches."""

    @lru_cache(maxsize=None)
    def dp(i: int, j: int) -> bool:
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            return dp(i, j + 2) or (first and dp(i + 1, j))
        return first and dp(i + 1, j + 1)

    return dp(0, 0)
