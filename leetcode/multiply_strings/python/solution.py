class Solution2:
    def multiply(self, text1: str, text2: str) -> str:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n)
        Tags:
            DS: string
            A: iteration
        """
        if text1 == "0" or text2 == "0":
            return "0"

        res = [0] * (len(text1) + len(text2))

        for (idx1, num1) in enumerate(reversed(text1)):
            carry = 0

            for (idx2, num2) in enumerate(reversed(text2)):
                val = res[idx1 + idx2]
                val += int(num1) * int(num2) + carry
                carry = val // 10
                res[idx1 + idx2] = val % 10

            if carry:
                res[idx1 + idx2 + 1] += carry

        while res[-1] == 0:
            res.pop()

        return "".join(map(str, reversed(res)))


class Solution:
    def multiply(self, text1: str, text2: str) -> str:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n)
        Tags:
            DS: string
            A: iteration
        """
        if text1 == "0" or text2 == "0":
            return "0"

        num_list = [0] * (len(text1) + len(text2))

        for idx1, str_digit1 in enumerate(reversed(text1)):
            for idx2, str_digit2 in enumerate(reversed(text2)):
                num_list[idx1 + idx2] += int(str_digit1) * int(str_digit2)

        carry = 0

        for idx, num in enumerate(num_list):
            num += carry
            carry = num // 10
            num %= 10
            num_list[idx] = num

        while num_list[-1] == 0:
            num_list.pop()

        # return "".join(str(char) for char in reversed(num_list))
        return "".join(map(str, reversed(num_list)))


print(Solution().multiply("2", "3") == "6")
print(Solution().multiply("123", "456") == "56088")
print(Solution().multiply("12", "34") == "408")
print(Solution().multiply("0", "3") == "0")
