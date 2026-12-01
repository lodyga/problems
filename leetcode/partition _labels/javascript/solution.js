class Solution {
   /**
    * Time complexity: O(n)
    * Auxiliary space complexity: O(1)
    * Tags:
    *     DS: list
    *     A: greedy
    * @param {string} text
    * @return {number[]}
    */
   partitionLabels(text) {
      const lastIndexes = Array(26).fill(0);

      for (let idx = 0; idx < text.length; idx++) {
         lastIndexes[text.charCodeAt(idx) - 'a'.charCodeAt(0)] = idx;
      }

      let lastIdx = 0;
      let prevIdx = -1;
      const res = [];

      for (let idx = 0; idx < text.length; idx++) {
         lastIdx = Math.max(
            lastIdx,
            lastIndexes[text.charCodeAt(idx) - 'a'.charCodeAt(0)]
         );

         if (idx === lastIdx) {
            res.push(lastIdx - prevIdx);
            prevIdx = lastIdx;
         }
      }

      return res;
   }
}


const partitionLabels = new Solution().partitionLabels;
console.log(new Solution().partitionLabels('ababcc').toString() === [4, 2].toString())
console.log(new Solution().partitionLabels('ababcbacadefegdehijhklij').toString() === [9, 7, 8].toString())
console.log(new Solution().partitionLabels('eccbbbbdec').toString() === [10].toString())
