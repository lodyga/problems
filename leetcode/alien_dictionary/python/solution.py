class Solution:
    def alienOrder(self, words: list[str]) -> str:
        """
        Time complexity: O(V + E)
            V: unique letter count
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: array
            A: multi-source DFS, topological sort with cycle detection
            Model: graph
        """
        def compare_words(word1: str, word2: str) -> bool:
            for idx in range(max(len(word1), len(word2))):
                if idx == len(word2):
                    return False  # incorrect
                elif idx == len(word1):
                    return True  # ok
                elif word1[idx] != word2[idx]:
                    prev_letters[word2[idx]].append(word1[idx])
                    break

            return True

        def dfs(letter: str) -> bool:
            idx = ord(letter) - ord('a')

            if visited[idx] != -1:
                return bool(visited[idx])

            visited[idx] = 0

            for prev_letter in prev_letters[letter]:
                if dfs(prev_letter) is False:
                    return False

            res.append(letter)
            visited[idx] = 1

            return True

        n = len(words)
        prev_letters = {letter: [] for word in words for letter in word}

        for idx in range(n - 1):
            if compare_words(words[idx], words[idx + 1]) is False:
                return ""

        # -1: not visited, 0: visited, 1: in path (detect a cycle)
        visited = [-1] * 26
        res = []

        for letter in prev_letters:
            if dfs(letter) is False:
                return ""

        return "".join(res)


print(Solution().alienOrder(["z", "x"]) == "zx")
print(Solution().alienOrder(["z", "x", "z"]) == "")
print(Solution().alienOrder(["a", "ab", "bc", "c"]) == "abc")
print(Solution().alienOrder(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf")
print(Solution().alienOrder(["hrn", "hrf", "er", "enn", "rfnn"]) == "hernf")
print(Solution().alienOrder(["abc", "bcd", "cde"]) == "abcde")
print(Solution().alienOrder(["wrtkj", "wrt"]) == "")
