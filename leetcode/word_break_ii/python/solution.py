class Solution:
    def wordBreak(self, text: str, words: list[str]) -> list[str]:
        """
        Time complexity: O(n2^n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: list
            A: backtracking
        """
        def backtrack(idx: int) -> None:
            if idx == n:
                res.append(" ".join(sentence))
                return

            for word in words:
                if word == text[idx: idx + len(word)]:
                    sentence.append(word)
                    backtrack(idx + len(word))
                    sentence.pop()

        n = len(text)
        sentence = []
        res = []

        backtrack(0)
        return res


class Solution:
    def wordBreak(self, text: str, words: list[str]) -> list[str]:
        """
        Time complexity: O(n2^n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: list
            A: backtracking
        """
        def backtrack(start: int) -> None:
            if start == n:
                return res.append(" ".join(sentence))

            for end in range(start + 1, n + 1):
                word = text[start: end]

                if word in word_set:
                    sentence.append(word)
                    backtrack(end)
                    sentence.pop()

        n = len(text)
        sentence = []
        res = []
        word_set = set(words)

        backtrack(0)
        return res


class Solution:
    def wordBreak(self, text: str, words: list[str]) -> list[str]:
        """
        Time complexity: O(n2^n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: list
            A: backtracking with memo
        """
        def backtrack(start: int) -> list[str]:
            if start == n:
                return [""]
            elif memo[start] != -1:
                return memo[start]

            res = []

            for end in range(start + 1, n + 1):
                word = text[start: end]

                if word not in word_set:
                    continue

                strs = backtrack(end)

                for substr in strs:
                    sentence = word
                    if substr:
                        sentence += " " + substr
                    res.append(sentence)

            memo[start] = res
            return res

        n = len(text)
        word_set = set(words)
        # res starting at index
        memo = [-1] * n
        computed = [false] * n

        return backtrack(0)


class TrieNode:
    def __init__(self) -> None:
        self.letters = {}
        self.is_word = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def add(self, word) -> None:
        node = self.root
        for letter in word:
            if letter not in node.letters:
                node.letters[letter] = TrieNode()
            node = node.letters[letter]
        node.is_word = True

    def has(self, word) -> bool:
        node = self.root
        for letter in word:
            if letter in node.letters:
                node = node.letters[letter]
            else:
                return False
        return node.is_word


class Solution:
    def wordBreak(self, text: str, word_list: list[str]) -> list[str]:
        """
        Time complexity: O(n2^n)
        Auxiliary space complexity: O(n)
        Tags: backtracking
        """
        words = set(word_list)
        sentence = []
        res = []
        word_length = 0

        word_trie = Trie()
        for word in words:
            word_trie.add(word)
            word_length = max(word_length, len(word))

        def dfs(idx):
            if idx == len(text):
                res.append(" ".join(sentence))
                return

            for right in range(idx, min(len(text), idx + word_length)):
                word = text[idx: right + 1]
                if word_trie.has(word):
                    sentence.append(word)
                    dfs(idx + len(word))
                    sentence.pop()

        dfs(0)
        return res


print(sorted(Solution().wordBreak("catsanddog", [
      "cat", "cats", "and", "sand", "dog"])) == sorted(["cats and dog", "cat sand dog"]))
print(sorted(Solution().wordBreak("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"])) == sorted(
    ["pine apple pen apple", "pineapple pen apple", "pine applepen apple"]))
print(sorted(Solution().wordBreak("catsandog", [
      "cats", "dog", "sand", "and", "cat"])) == sorted([]))
