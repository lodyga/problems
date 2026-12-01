class Solution {
   /**
    * Time complexity: O(1)
    * Auxiliary space complexity: O(1)
    * Tags:
    *     A: iteration
    * @param {number} x
    * @return {number}
    */
   reverse(x) {
      const INT_MAX = 2 ** 31 - 1;  // 2_147_483_647
      const INT_MIN = -(2 ** 31);  // -2_147_483_648
      let res = 0;

      while (x) {
         const digit = x % 10;
         x = Math.trunc(x / 10);

         if (
            res > Math.floor(INT_MAX / 10) ||
            res == Math.floor(INT_MAX / 10) && digit > INT_MAX % 10
         ) {
            return 0;
         }
         else if (
            res < Math.max(INT_MIN / 10) ||
            res == Math.max(INT_MIN / 10) && digit < INT_MIN % 10
         )
         {
            return 0;
         }

         res = (res * 10) + digit;
      }

      return res;
   }
}


const reverse = new Solution().reverse;
console.log(new Solution().reverse(123) === 321)
console.log(new Solution().reverse(-123) === -321)
console.log(new Solution().reverse(120) === 21)
console.log(new Solution().reverse(-1563847412) === 0)
