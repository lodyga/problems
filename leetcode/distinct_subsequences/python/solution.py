class Solution:
    def numDistinct(self, text1: str, text2: str) -> int:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: array
            A: top-down
        """
        ROWS = len(text1)
        COLS = len(text2)
        # [(idx1, idx2): distinct subsequence counter]
        memo = [[-1] * COLS for _ in range(ROWS)]

        def dfs(idx1: int, idx2: int) -> int:
            if idx2 == COLS:
                return 1
            elif idx1 == ROWS:
                return 0
            elif memo[idx1][idx2] != -1:
                return memo[idx1][idx2]

            # Skip a letter.
            res = dfs(idx1 + 1, idx2)

            if text1[idx1] == text2[idx2]:
                # Take a letter.
                res += dfs(idx1 + 1, idx2 + 1)

            memo[idx1][idx2] = res
            return res

        return dfs(0, 0)


r"""
draft
  b   a   g
b 5   3   2   1
a 2   3   2   1
b 2   1   2   1
g 1   1   2   1
b 1   1   1   1
a 0   1   1   1
g 0   0   1   1
  0   0   0   1

[i, j] = [i + 1, j] (+ if i==j [i + 1, j + 1])
"""


class Solution:
    def numDistinct(self, text1: str, text2: str) -> int:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: array
            A: bottom-up
        """
        ROWS = len(text1)
        COLS = len(text2)
        cache = [[0] * (COLS + 1) for _ in range(ROWS + 1)]
        
        for row in range(ROWS + 1):
            cache[row][COLS] = 1
        
        for row in range(ROWS - 1, -1, -1):
            for col in range(COLS - 1, -1, -1):
                cache[row][col] = cache[row + 1][col]

                if text1[row] == text2[col]:
                    cache[row][col] += cache[row + 1][col + 1]
        
        return cache[0][0]


class Solution:
    def numDistinct(self, text1: str, text2: str) -> int:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n)
        Tags:
            DS: array
            A: bottom-up
        """
        ROWS = len(text1)
        COLS = len(text2)
        next_cache = [0] * (COLS + 1)
        next_cache [-1] = 1

        for row in range(ROWS - 1, -1, -1):
            cache = [0] * (COLS + 1)
            cache[-1] = 1
            
            for col in range(COLS - 1, -1, -1):
                cache[col] = next_cache[col]
                
                if text1[row] == text2[col]:
                    cache[col] += next_cache[col + 1]
            
            next_cache = cache
    
        return next_cache[0]


print(Solution().numDistinct("rabbbit", "rabbit") == 3)
print(Solution().numDistinct("babgbag", "bag") == 5)
print(Solution().numDistinct("daacaedaceacabbaabdccdaaeaebacddadcaeaacadbceaecddecdeedcebcdacdaebccdeebcbdeaccabcecbeeaadbccbaeccbbdaeadecabbbedceaddcdeabbcdaeadcddedddcececbeeabcbecaeadddeddccbdbcdcbceabcacddbbcedebbcaccac", "ceadbaa") == 8556153)
