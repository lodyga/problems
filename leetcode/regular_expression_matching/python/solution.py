class Solution:
    def isMatch(self, text: str, pattern: str) -> bool:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: array
            A: top-down
            regex
        """
        memo = [[-1] * len(pattern) for _ in range(len(text))]

        def dfs(idx1: int, idx2: int) -> int:
            if idx2 == len(pattern):
                return idx1 == len(text)
            elif idx1 == len(text):
                # Capture all of trailing x* groups to match the empty string:
                while idx2 + 1 < len(pattern) and pattern[idx2 + 1] == "*":
                    idx2 += 2
                return idx2 == len(pattern)
            elif memo[idx1][idx2] != -1:
                return memo[idx1][idx2]

            letter = text[idx1]
            char = pattern[idx2]
            next_char = pattern[idx2 + 1] \
                if idx2 + 1 < len(pattern) else ""

            res = 0
            if next_char == "*":
                # Skip current pattern.
                if dfs(idx1, idx2 + 2):
                    res = 1
                # Match one letter.
                elif char in (letter, "."):
                    # use pattern
                    if dfs(idx1 + 1, idx2):
                        res = 1

            elif char in (letter, "."):
                res = dfs(idx1 + 1, idx2 + 1)

            memo[idx1][idx2] = res
            return res

        return bool(dfs(0, 0))


class Solution:
    def isMatch(self, text: str, regexp: str) -> bool:
        """
        Time complexity: O(2^n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: string
            A: iteration
            regex
        """
        def match_star(char: str, regexp: str, text: str) -> bool:
            while True:
                if match_here(regexp, text):
                    return True
                elif len(text) == 0 or char not in (text[0], "."):
                    break
                text = text[1:]
            return False

        def match_here(regexp, text):
            if len(regexp) == 0:
                return len(text) == 0
            # elif regexp and len(text) == 0:
            #     return False
            elif len(regexp) > 1 and regexp[1] == "*":
                return match_star(regexp[0], regexp[2:], text)
            elif text and (regexp[0] == '.' or regexp[0] == text[0]):
                return match_here(regexp[1:], text[1:])
            return False

        return match_here(regexp, text)


class Solution:
    def isMatch(self, text: str, pattern: str) -> bool:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: array
            A: top-down
            regex
        """
        memo = [[-1] * (len(pattern) + 1) for _ in range(len(text) + 1)]

        def dfs(idx1: int, idx2: int) -> int:
            if idx2 == len(pattern):
                return idx1 == len(text)
            elif memo[idx1][idx2] != -1:
                return memo[idx1][idx2]

            is_letter_matched = idx1 < len(text) and \
                (pattern[idx2] in (".", text[idx1]))
            # is_letter_matched = pattern[idx2] == "."
            # if idx1 < len(text):
            #     is_letter_matched |= pattern[idx2] == text[idx1]
            is_star_next = idx2 + 1 < len(pattern) and \
                pattern[idx2 + 1] == "*"

            res = 0
            
            if is_star_next:
                # Skip current pattrn.
                if dfs(idx1, idx2 + 2):
                    res = 1
                # if letter matched and use parrtern
                elif is_letter_matched and dfs(idx1 + 1, idx2):
                    res = 1

            elif is_letter_matched:
                res = dfs(idx1 + 1, idx2 + 1)

            memo[idx1][idx2] = res
            return res

        return bool(dfs(0, 0))


print(Solution().isMatch("aa", "a") == False)
print(Solution().isMatch("aa", "a*") == True)
print(Solution().isMatch("ab", ".*") == True)
print(Solution().isMatch("a", "a") == True)
print(Solution().isMatch("a", "aa") == False)
print(Solution().isMatch("ab", "a*") == False)
print(Solution().isMatch("aaaaa", "a*") == True)
print(Solution().isMatch("b", "a*b") == True)
print(Solution().isMatch("ab", "a*b") == True)
print(Solution().isMatch("aab", "c*a*b") == True)
print(Solution().isMatch("ippi", "p*.") == False)
print(Solution().isMatch("mississippi", "mis*is*p*.") == False)
print(Solution().isMatch("ipp", "ip*") == True)
print(Solution().isMatch("ippi", "ip*.") == True)
print(Solution().isMatch("mississippi", "mis*is*ip*.") == True)
print(Solution().isMatch("", "b*") == True)
print(Solution().isMatch("ab", ".*c") == False)
print(Solution().isMatch("abc", ".*c") == True)
print(Solution().isMatch("aaa", "a*a") == True)
print(Solution().isMatch("aabcbcbcaccbcaabc", ".*a*aa*.*b*.c*.*a*") == True)
