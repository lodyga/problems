class Solution {
   /**
    * Time complexity: O(n2)
    * Auxiliary space complexity: O(n2)
    * Tags:
    *     DS: array
    *     A: top-down
    * @param {string} text1
    * @param {string} text2
    * @return {number}
    */
   numDistinct(text1, text2) {
      const dfs = (idx1, idx2) => {
         if (idx2 === text2.length) {
            return 1;
         }
         else if (idx1 === text1.length) {
            return 0;
         }
         else if (memo[idx1][idx2] !== -1) {
            return memo[idx1][idx2];
         }

         // Skip a letter.
         let counter = dfs(idx1 + 1, idx2);

         if (text1[idx1] === text2[idx2]) {
            // Take a letter.
            counter += dfs(idx1 + 1, idx2 + 1);
         }

         memo[idx1][idx2] = counter;
         return counter;
      };

      // [(idx1, idx2): distinct subsequence counter]
      const memo = Array.from({ length: text1.length }, () => Array(text2.length).fill(-1));

      return dfs(0, 0);
   }
}


class Solution {
   /**
    * Time complexity: O(n2)
    * Auxiliary space complexity: O(n2)
    * Tags:
    *     DS: array
    *     A: bottom-up
    * @param {string} text1
    * @param {string} text2
    * @return {number}
    */
   numDistinct(text1, text2) {
      const ROWS = text1.length;
      const COLS = text2.length;
      const cache = Array.from({ length: ROWS + 1 }, () => Array(COLS + 1).fill(0));

      for (let row = 0; row < ROWS + 1; row++) {
         cache[row][COLS] = 1;
      }

      for (let row = ROWS - 1; row > -1; row--) {
         for (let col = COLS - 1; col > -1; col--) {
            cache[row][col] = cache[row + 1][col];
            
            if (text1[row] === text2[col]) {
               cache[row][col] += cache[row + 1][col + 1];
            }
         }
      }

      return cache[0][0];
   }
}


class Solution {
   /**
    * Time complexity: O(n2)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: array
    *     A: bottom-up
    * @param {string} text1
    * @param {string} text2
    * @return {number}
    */
   numDistinct(text1, text2) {
      const ROWS = text1.length;
      const COLS = text2.length;
      let nextCache = Array(COLS + 1).fill(0);
      nextCache[nextCache.length - 1] = 1;

      for (let row = ROWS - 1; row > -1; row--) {
         const cache = Array(COLS + 1).fill(0);
         cache[cache.length - 1] = 1;

         for (let col = COLS - 1; col > -1; col--) {
            cache[col] = nextCache[col];
            
            if (text1[row] === text2[col]) {
               cache[col] += nextCache[col + 1];
            }
         }
         
         nextCache = cache;
      }

      return nextCache[0];
   }
}


const numDistinct = new Solution().numDistinct;
console.log(new Solution().numDistinct('rabbbit', 'rabbit') === 3)
console.log(new Solution().numDistinct('babgbag', 'bag') === 5)
console.log(new Solution().numDistinct('daacaedaceacabbaabdccdaaeaebacddadcaeaacadbceaecddecdeedcebcdacdaebccdeebcbdeaccabcecbeeaadbccbaeccbbdaeadecabbbedceaddcdeabbcdaeadcddedddcececbeeabcbecaeadddeddccbdbcdcbceabcacddbbcedebbcaccac', 'ceadbaa') === 8556153)
