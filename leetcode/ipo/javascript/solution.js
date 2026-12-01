import { MinPriorityQueue, MaxPriorityQueue } from "@datastructures-js/priority-queue";


class Solution {
   /**
    * Time complexity: O(nlogn)
    * Auxiliary space complexity: O(n)
    * Tags:
    *     DS: heap
    *     A: greedy
    * @param {number} projectCount
    * @param {number} capital
    * @param {number[]} profits
    * @param {number[]} capitalList
    * @return {number}
    */
   findMaximizedCapital(projectCount, capital, profits, capitalList) {
      // min-heap((capital, profit), )
      const projectHeap = new MinPriorityQueue(project => project[0]);

      for (let idx = 0; idx < profits.length; idx++) {
         projectHeap.push([capitalList[idx], profits[idx]]);
      }

      // max-heap((profit), )
      const profitHeap = new MaxPriorityQueue();

      for (let idx = 0; idx < projectCount; idx++) {
         while (
            !projectHeap.isEmpty() &&
            projectHeap.front()[0] <= capital
         ) {
            const [, profit] = projectHeap.pop();
            profitHeap.push(profit);
         }

         if (profitHeap.isEmpty()) {
            break;
         }

         capital += profitHeap.pop();
      }

      return capital;
   }
}


const findMaximizedCapital = new Solution().findMaximizedCapital;
console.log(new Solution().findMaximizedCapital(2, 0, [1, 2, 3], [0, 1, 1]) === 4)
console.log(new Solution().findMaximizedCapital(3, 0, [1, 2, 3], [0, 1, 2]) === 6)
console.log(new Solution().findMaximizedCapital(1, 0, [1, 2, 3], [1, 1, 2]) === 0)
