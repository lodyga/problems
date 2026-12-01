import { MinPriorityQueue } from "@datastructures-js/priority-queue"


class Solution {
   /**
    * Time complexity: O(n2logn)
    * Auxiliary space complexity: O(n2)
    * Tags:
    *     DS: heap, hash map, hash set
    *     A: greedy, MST, Prim
    *     Model: graph
    * @param {number[][]} points
    * @return {number}
    */
   minCostConnectPoints(points) {
      const n = points.length;
      // frontier map
      // {vertex: {(adjacent vertex, distance), ...}, ...}
      const adjVertices = new Map();
      for (let vertex = 0; vertex < n; vertex++) {
         adjVertices.set(vertex, [])
      }

      for (let u = 0; u < n; u++) {
         const [x1, y1] = points[u];

         for (let v = 0; v < n; v++) {
            const [x2, y2] = points[v];

            if (u > v) {
               const distance = Math.abs(x1 - x2) + Math.abs(y1 - y2);
               adjVertices.get(u).push([v, distance]);
               adjVertices.get(v).push([u, distance]);
            }
         }
      }

      const visited = Array(n).fill(false);
      let edgeCounter = 0;
      let totalDistance = 0;
      const vertexHeap = new MinPriorityQueue(x => x[0]);
      vertexHeap.push([0, 0]);

      while (edgeCounter < n) {
         const [distance, vertex] = vertexHeap.pop();

         if (visited[vertex]) {
            continue;
         }

         visited[vertex] = true;
         edgeCounter++;
         totalDistance += distance;

         for (const [adjVertex, adjDistance] of adjVertices.get(vertex)) {
            if (!visited[adjVertex]) {
               vertexHeap.push([adjDistance, adjVertex]);
            }
         }
      }

      return totalDistance;
   }
}


class DSU {
   constructor(n) {
      this.size = Array(n).fill(1);
      this.parent = Array.from({ length: n }, (_, node) => node);
      this.components = n;
   }

   find(u) {
      while (u !== this.parent[u]) {
         this.parent[u] = this.parent[this.parent[u]];
         u = this.parent[u];
      }
      return u;
   }

   union(u, v) {
      let pu = this.find(u);
      let pv = this.find(v);

      if (pu === pv) {
         return false;
      }
      else if (this.size[pu] > this.size[pv]) {
         [pu, pv] = [pv, pu];
      }

      this.size[pu] += this.size[pv];
      this.parent[pv] = pu;
      this.components--;
      return true;
   }
}


class Solution {
   /**
    * Time complexity: O(V2logV)
    * Auxiliary space complexity: O(V2)
    * Tags:
    *     DS: heap, array
    *     A: DSU, MST, Kruskal
    *     Model: graph
    * @param {number[][]} points
    * @return {number}
    */
   minCostConnectPoints(points) {
      const n = points.length;
      const dsu = new DSU(n);
      // const edges = [];
      const edges = new MinPriorityQueue(x => x[0]);

      for (let u = 0; u < n; u++) {
         const [x1, y1] = points[u];

         for (let v = 0; v < n; v++) {
            const [x2, y2] = points[v];

            if (u > v) {
               const distance = Math.abs(x1 - x2) + Math.abs(y1 - y2)
               // edges.push([distance, u, v]);
               edges.push([distance, u, v]);
            }
         }
      }

      let totalDistance = 0;
      // edges.sort((a, b) => a[0] - b[0]);

      let idx = 0;
      while (dsu.components > 1) {
         // const [distance, u, v] = edges[idx];
         const [distance, u, v] = edges.pop();
         if (dsu.union(u, v)) {
            totalDistance += distance;
         }

         idx++;
      }

      return totalDistance;
   }
}


const minCostConnectPoints = new Solution().minCostConnectPoints;
console.log(new Solution().minCostConnectPoints([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) === 20)
console.log(new Solution().minCostConnectPoints([[3, 12], [-2, 5], [-4, 1]]) === 18)
console.log(new Solution().minCostConnectPoints([[0, 0]]) === 0)
console.log(new Solution().minCostConnectPoints([[11, 12], [-9, 5], [-1, 5], [9, -8], [20, -17], [18, 19], [-1, 14], [16, 19], [2, 16], [14, 3], [1, -12], [19, 4], [5, -17], [-13, 6], [-4, 1], [-7, -16], [13, 7], [-20, -7], [20, -15]]) === 165)
