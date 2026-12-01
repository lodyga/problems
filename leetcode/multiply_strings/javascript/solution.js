class Solution {
   /**
    * Time complexity: O(n2)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: string
    *     A: iteration
    * @param {string} text1
    * @param {string} text2
    * @return {string}
    */
   multiply(text1, text2) {
      if (text1 === '0' || text2 === '0') {
         return '0';
      }

      const numList = Array(text1.length + text2.length).fill(0);

      for (let idx1 = text1.length - 1; idx1 > -1; idx1--) {
         const digit1 = Number(text1[idx1]);

         for (let idx2 = text2.length - 1; idx2 > -1; idx2--) {
            const digit2 = Number(text2[idx2]);
            numList[(text1.length - idx1 - 1) + (text2.length - idx2 - 1)] += digit1 * digit2;
         }
      }

      let carry = 0;

      for (let idx = 0; idx < numList.length; idx++) {
         let num = numList[idx] + carry;
         carry = Math.floor(num / 10);
         num %= 10;
         numList[idx] = num;
      }

      while (numList[numList.length - 1] === 0) {
         numList.pop();
      }

      return numList.reverse().join('');
   }
}


const multiply = new Solution().multiply;
console.log(new Solution().multiply('2', '3') === '6')
console.log(new Solution().multiply('12', '34') === '408')
console.log(new Solution().multiply('123', '456') === '56088')
console.log(new Solution().multiply('0', '3') === '0')
