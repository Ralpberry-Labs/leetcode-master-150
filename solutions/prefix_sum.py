"""Stage 4: Prefix Sums (problems 29-34)."""
from __future__ import annotations

from collections import defaultdict
from typing import List


class NumArray:
    """LC 303. prefix[i] = sum(nums[:i]); range sum = prefix[r+1] - prefix[l]."""

    def __init__(self, nums: List[int]):
        self.prefix = [0]
        for x in nums:
            self.prefix.append(self.prefix[-1] + x)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


def subarray_sum(nums: List[int], k: int) -> int:
    """LC 560. Count earlier prefixes equal to (current prefix - k). Works with negatives."""
    seen = defaultdict(int)
    seen[0] = 1
    total = count = 0
    for x in nums:
        total += x
        count += seen[total - k]
        seen[total] += 1
    return count


def pivot_index(nums: List[int]) -> int:
    """LC 724. Left sum == total - left sum - nums[i]."""
    total, left = sum(nums), 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1


class NumMatrix:
    """LC 304. 2D prefix sums with inclusion-exclusion."""

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0]) if matrix else 0
        self.p = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
                self.p[r + 1][c + 1] = matrix[r][c] + self.p[r][c + 1] + self.p[r + 1][c] - self.p[r][c]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.p
        return p[row2 + 1][col2 + 1] - p[row1][col2 + 1] - p[row2 + 1][col1] + p[row1][col1]


def check_subarray_sum(nums: List[int], k: int) -> bool:
    """LC 523. Equal prefix remainders mod k at distance >= 2 mean a multiple-of-k subarray."""
    first_seen = {0: -1}
    total = 0
    for i, x in enumerate(nums):
        total = (total + x) % k
        if total in first_seen:
            if i - first_seen[total] >= 2:
                return True
        else:
            first_seen[total] = i
    return False


def subarrays_div_by_k(nums: List[int], k: int) -> int:
    """LC 974. Count pairs of equal prefix remainders (Python % is already non-negative)."""
    counts = defaultdict(int)
    counts[0] = 1
    total = answer = 0
    for x in nums:
        total = (total + x) % k
        answer += counts[total]
        counts[total] += 1
    return answer
