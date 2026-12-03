class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def dp(i, j):
            if i == m - 1 and j == n - 1:
                return 1

            paths = 0
            # either move down or right
            if i + 1 < m:
                down_path = dp(i + 1, j)
                paths += down_path

            if j + 1 < n:
                right_path = dp(i, j + 1)
                paths += right_path

            return paths

        return dp(0, 0)