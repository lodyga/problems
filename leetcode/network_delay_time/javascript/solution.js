import { MinPriorityQueue } from "@datastructures-js/priority-queue";


class Solution {
   /**
    * Time complexity: O(ElogV)
    * Auxiliary space complexity: O(V + E)
    * Tags:
    *     DS: heap, hash map, list
    *     A: greedy, Dijkstra
    *     Model: graph
    * @param {number[][]} times
    * @param {number} n
    * @param {number} k
    * @return {number}
    */
   networkDelayTime(times, n, k) {
      const visited = Array(n).fill(false);
      const vertexHeap = new MinPriorityQueue(vertex => vertex[0]);
      vertexHeap.push([0, k - 1]);
      let maxDelay = -1;

      const nextVertices = Array.from({ length: n }, () => []);

      for (const [src, dst, time] of times) {
         nextVertices[src - 1].push([time, dst - 1]);
      }

      while (!vertexHeap.isEmpty()) {
         const [totalDelay, vertex] = vertexHeap.pop();

         if (visited[vertex]) {
            continue;
         }

         for (const [nextDelay, nextVertex] of nextVertices[vertex]) {
            vertexHeap.push([totalDelay + nextDelay, nextVertex]);
         }

         maxDelay = Math.max(maxDelay, totalDelay);
         visited[vertex] = true;
      }

      return visited.every(v => v === true) ? maxDelay : -1;
   }
}


class Solution {
   /**
    * Time complexity: O(V * E)
    * Auxiliary space complexity: O(V + E)
    * Tags:
    *     DS: hash map, hash set, graph
    *     A: DFS
    * @param {number[][]} times
    * @param {number} n
    * @param {number} k
    * @return {number}
    */
   networkDelayTime(times, n, k) {
      const dfs = (vertex, delay) => {
         if (delays.get(vertex) <= delay)
            return

         delays.set(vertex, delay);

         for (const [nextVertex, nextWeight] of nextVertices.get(vertex)) {
            dfs(nextVertex, delay + nextWeight)
         }
      };

      const MAX_INT = 2 ** 32 - 1;
      const nextVertices = new Map();
      const delays = new Map();

      for (let vertex = 0; vertex < n; vertex++) {
         nextVertices.set(vertex, new Set());
         delays.set(vertex, MAX_INT);
      }

      for (const [src, dst, time] of times) {
         nextVertices.set(src - 1, nextVertices.get(src - 1).add([dst - 1, time]));
      }

      dfs(k - 1, 0);

      let maxDelay = 0;

      for (const delay of delays.values()) {
         if (delay === MAX_INT) {
            return -1;
         }
         else if (delay > maxDelay) {
            maxDelay = delay;
         }
      }

      return maxDelay;
   }
}


const networkDelayTime = new Solution().networkDelayTime;
console.log(new Solution().networkDelayTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) === 2)
console.log(new Solution().networkDelayTime([[1, 2, 1]], 2, 1) === 1)
console.log(new Solution().networkDelayTime([[1, 2, 1]], 2, 2) === -1)
console.log(new Solution().networkDelayTime([[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]], 4, 1) === 3)
console.log(new Solution().networkDelayTime([[1, 2, 1], [2, 3, 1]], 3, 2) === -1)
