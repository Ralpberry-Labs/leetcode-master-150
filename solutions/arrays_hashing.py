"""Stage 1: Arrays and Hashing (problems 1-12)."""
from __future__ import annotations

import random
from collections import Counter, defaultdict
from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """LC 1. Store each value's index; look up the complement before inserting."""
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


def contains_duplicate(nums: List[int]) -> bool:
    """LC 217. A set shrinks only when values repeat."""
    return len(set(nums)) != len(nums)


def is_anagram(s: str, t: str) -> bool:
    """LC 242. Same multiset of characters."""
    return Counter(s) == Counter(t)


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """LC 49. A 26-slot count tuple is a canonical key for every anagram."""
    groups = defaultdict(list)
    for s in strs:
        key = [0] * 26
        for ch in s:
            key[ord(ch) - ord("a")] += 1
        groups[tuple(key)].append(s)
    return list(groups.values())


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """LC 347. Bucket sort by frequency: index = count, so no heap is needed."""
    buckets: List[List[int]] = [[] for _ in range(len(nums) + 1)]
    for value, count in Counter(nums).items():
        buckets[count].append(value)
    out: List[int] = []
    for count in range(len(buckets) - 1, 0, -1):
        for value in buckets[count]:
            out.append(value)
            if len(out) == k:
                return out
    return out


def product_except_self(nums: List[int]) -> List[int]:
    """LC 238. Prefix product pass, then suffix product pass, no division."""
    n = len(nums)
    out = [1] * n
    prefix = 1
    for i in range(n):
        out[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out


def is_valid_sudoku(board: List[List[str]]) -> bool:
    """LC 36. One seen-set per row, column and 3x3 box (box id = r//3, c//3)."""
    seen = set()
    for r in range(9):
        for c in range(9):
            v = board[r][c]
            if v == ".":
                continue
            keys = (("row", r, v), ("col", c, v), ("box", r // 3, c // 3, v))
            if any(k in seen for k in keys):
                return False
            seen.update(keys)
    return True


def longest_consecutive(nums: List[int]) -> int:
    """LC 128. Only start counting from x when x-1 is absent: O(n) total."""
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


def majority_element(nums: List[int]) -> int:
    """LC 169. Boyer-Moore voting: the majority survives pairwise cancellation."""
    candidate, count = 0, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate


def first_missing_positive(nums: List[int]) -> int:
    """LC 41. Cyclic sort: place value v at index v-1, then scan for the first gap."""
    nums = list(nums)
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            j = nums[i] - 1
            nums[i], nums[j] = nums[j], nums[i]
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


class RandomizedSet:
    """LC 380. Array for O(1) random pick + dict of value -> index; delete by swapping with the last item."""

    def __init__(self) -> None:
        self.items: List[int] = []
        self.index = {}

    def insert(self, val: int) -> bool:
        if val in self.index:
            return False
        self.index[val] = len(self.items)
        self.items.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index:
            return False
        i, last = self.index[val], self.items[-1]
        self.items[i] = last
        self.index[last] = i
        self.items.pop()
        del self.index[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.items)


def is_isomorphic(s: str, t: str) -> bool:
    """LC 205. Mapping must be a bijection: check both directions."""
    st, ts = {}, {}
    for a, b in zip(s, t):
        if st.setdefault(a, b) != b or ts.setdefault(b, a) != a:
            return False
    return len(s) == len(t)
