"""Stage 10: Backtracking (problems 88-97)."""
from __future__ import annotations

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    """LC 78. Each element is either in or out; record the path at every node."""
    out: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int) -> None:
        out.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return out


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """LC 39. Reuse allowed, so recurse with the same start index; sorted input lets us break early."""
    candidates = sorted(candidates)
    out: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break
            path.append(c)
            dfs(i, remaining - c)
            path.pop()

    dfs(0, target)
    return out


def permute(nums: List[int]) -> List[List[int]]:
    """LC 46. Track used elements; a full-length path is one permutation."""
    out: List[List[int]] = []
    path: List[int] = []
    used = [False] * len(nums)

    def dfs() -> None:
        if len(path) == len(nums):
            out.append(path[:])
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(x)
                dfs()
                path.pop()
                used[i] = False

    dfs()
    return out


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """LC 90. Sort, then skip a value equal to its left neighbour at the same depth."""
    nums = sorted(nums)
    out: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int) -> None:
        out.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return out


def combination_sum2(candidates: List[int], target: int) -> List[List[int]]:
    """LC 40. Each number used once (i + 1) and same-depth duplicates skipped."""
    candidates = sorted(candidates)
    out: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int, remaining: int) -> None:
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            dfs(i + 1, remaining - candidates[i])
            path.pop()

    dfs(0, target)
    return out


def exist(board: List[List[str]], word: str) -> bool:
    """LC 79. DFS from every cell; mark the cell visited by overwriting it, then restore."""
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        saved, board[r][c] = board[r][c], "#"
        found = any(dfs(r + dr, c + dc, i + 1) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        board[r][c] = saved
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


def partition(s: str) -> List[List[str]]:
    """LC 131. Cut off every palindromic prefix and recurse on the rest."""
    out: List[List[str]] = []
    path: List[str] = []

    def dfs(start: int) -> None:
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece == piece[::-1]:
                path.append(piece)
                dfs(end)
                path.pop()

    dfs(0)
    return out


def letter_combinations(digits: str) -> List[str]:
    """LC 17. Cartesian product of the letters behind each digit."""
    if not digits:
        return []
    keys = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    out = [""]
    for d in digits:
        out = [prefix + ch for prefix in out for ch in keys[d]]
    return out


def solve_n_queens(n: int) -> List[List[str]]:
    """LC 51. One queen per row; sets for columns and both diagonals (r-c and r+c)."""
    out: List[List[str]] = []
    cols, diag, anti = set(), set(), set()
    placement: List[int] = []

    def dfs(r: int) -> None:
        if r == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in placement])
            return
        for c in range(n):
            if c in cols or r - c in diag or r + c in anti:
                continue
            cols.add(c)
            diag.add(r - c)
            anti.add(r + c)
            placement.append(c)
            dfs(r + 1)
            placement.pop()
            cols.remove(c)
            diag.remove(r - c)
            anti.remove(r + c)

    dfs(0)
    return out


def generate_parenthesis(n: int) -> List[str]:
    """LC 22. Add '(' while opens < n; add ')' while closes < opens."""
    out: List[str] = []

    def dfs(path: str, opens: int, closes: int) -> None:
        if len(path) == 2 * n:
            out.append(path)
            return
        if opens < n:
            dfs(path + "(", opens + 1, closes)
        if closes < opens:
            dfs(path + ")", opens, closes + 1)

    dfs("", 0, 0)
    return out
