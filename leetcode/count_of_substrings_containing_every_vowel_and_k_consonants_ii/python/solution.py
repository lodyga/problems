class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        """
        Time complexity: O(n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: hash map
            A: sliding window
        """
        def get_at_least(k):
            vowel_freq = {}
            left = 0
            counter = 0
            cons_count = 0
            # Debug print
            print(f"\nget_at_least({k}) for word='{word}'")
            for right, letter in enumerate(word):
                if letter in "aeiou":
                    vowel_freq[letter] = vowel_freq.get(letter, 0) + 1
                else:
                    cons_count += 1
                # Debug print
                print(f"right={right}, letter={letter}, vowel_freq={vowel_freq}, cons_count={cons_count}, left={left}")
                while (
                    len(vowel_freq) == 5 and
                    cons_count >= k
                ):
                    counter += 1
                    left_letter = word[left]
                    print(f"  window [{left}:{right}], left_letter={left_letter}, counter={counter}")
                    if left_letter in "aeiou":
                        vowel_freq[left_letter] -= 1
                        if vowel_freq[left_letter] == 0:
                            vowel_freq.pop(left_letter)
                    else:
                        cons_count -= 1
                    left += 1
            print(f"get_at_least({k}) returns {counter}")
            return counter

        return get_at_least(k) - get_at_least(k + 1)


print(Solution().countOfSubstrings("aeiou", 0), 1)
print(Solution().countOfSubstrings("aeioqq", 1), 0)
print(Solution().countOfSubstrings("uqaeiouq", 1), 3)
# >1
# uqaeio
# uqaeiou
# uqaeiouq, qaeiouq, aeiouq
# >2
# uqaeiouq, qaeiouq

print(Solution().countOfSubstrings("ieaouqqieaouqq", 1), 3)
print(Solution().countOfSubstrings("iqeaouqi", 2), 3)
print(Solution().countOfSubstrings("iqeaouqii", 2), 5)
# iqeaouq
# iqeaouqi, qeaouqi
# iqeaouqii, qeaouqii
