import { MinPriorityQueue } from '@datastructures-js/priority-queue';


class Solution {
   /**
    * Time complexity: O(nlogn + mlogm)
    *     n: interval length
    *     m: queries length
    * Auxiliary space complexity: O(n + m)
    * Tags: intervals, heap
    * @param {number[][]} intervals
    * @param {number[]} queries
    * @return {number[]}
    */
   minInterval(intervals, queries) {
      intervals.sort((a, b) => a[0] === b[0] ? a[1] - b[1] : a[0] - b[0]);
      const queryData = Array.from({
         length: queries.length
      },
         (_, k) => [queries[k], k]
      );
      queryData.sort((a, b) => a[0] === b[0] ? a[1] - b[1] : a[0] - b[0]);
      const intervalHeap = new MinPriorityQueue(x => x[0]);
      let intervalIdx = 0;
      const res = Array(queries.length).fill(-1);

      for (const [query, queryIdx] of queryData) {
         while (
            intervalIdx < intervals.length
            && intervals[intervalIdx][0] <= query
         ) {
            const [start, end] = intervals[intervalIdx];
            intervalHeap.push([end - start + 1, end]);
            intervalIdx++;
         }
         while (
            !intervalHeap.isEmpty()
            && intervalHeap.front()[1] < query
         )
            intervalHeap.pop();

         if (!intervalHeap.isEmpty()) {
            res[queryIdx] = intervalHeap.front()[0];
         }
      }

      return res;
   }
}


const minInterval = new Solution().minInterval;
console.log(new Solution().minInterval([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]).toString() === [3, 3, 1, 4].toString())
console.log(new Solution().minInterval([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]).toString() === [2, -1, 4, 6].toString())
