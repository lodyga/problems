class Solution:
    def partitionLabels(self, text: str) -> list[int]:
        """
        Time complexity: O(n)
        Auxiliary space complexity: O(1)
        Tags:
            DS: list
            A: greedy
        """
        last_idxs = [0] * 26

        for idx, letter in enumerate(text):
            last_idxs[ord(letter) - ord('a')] = idx

        last_idx = 0
        prev_idx = -1
        res = []

        for idx, letter in enumerate(text):
            last_idx = max(
                last_idx,
                last_idxs[ord(letter) - ord('a')]
            )

            if idx == last_idx:
                res.append(last_idx - prev_idx)
                prev_idx = last_idx

        return res


print(Solution().partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8])
print(Solution().partitionLabels("eccbbbbdec") == [10])
print(Solution().partitionLabels("ababcc") == [4, 2])
