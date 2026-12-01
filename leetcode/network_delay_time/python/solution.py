import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        """
        Time complexity: O(ElogV)
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: heap, list
            A: greedy, Dijkstra
            Model: graph
        visited approach
        """
        visited = [False] * n
        # heap([(travel time, target node), ])
        vertex_heap = []
        # [source node: [(target node, travel time)]]
        heapq.heappush(vertex_heap, (0, k - 1))
        res = -1
        next_vertices = [[] for _ in range(n)]

        for (src, dst, time) in times:
            next_vertices[src - 1].append((dst - 1, time))

        while vertex_heap:
            travel_time, src_vertex = heapq.heappop(vertex_heap)

            if visited[src_vertex]:
                continue

            for (v, w) in next_vertices[src_vertex]:
                # pushes every possible path
                heapq.heappush(vertex_heap, (w + travel_time, v))

            res = max(res, travel_time)
            visited[src_vertex] = True

        return res if all(visited) else -1


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        """
        Time complexity: O(ElogV)
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: heap, list
            A: greedy, Dijkstra
            Model: graph
        dist approach
        """
        MAX_INT = 2**32 - 1
        dist = [MAX_INT] * n
        dist[k - 1] = 0

        # heap([(travel time, target node), ])
        vertex_heap = []
        # {source node: [(target node, travel time)]}
        heapq.heappush(vertex_heap, (0, k - 1))
        next_vertices = [[] for _ in range(n)]

        for (src, dst, delay) in times:
            next_vertices[src - 1].append((dst - 1, delay))

        while vertex_heap:
            travel_time, src_vertex = heapq.heappop(vertex_heap)

            if travel_time > dist[src_vertex]:
                continue

            for (dst_vertex, delay) in next_vertices[src_vertex]:
                total_delay = delay + travel_time

                if total_delay < dist[dst_vertex]:
                    dist[dst_vertex] = total_delay
                    # pushes only shorter possible path
                    heapq.heappush(vertex_heap, (total_delay, dst_vertex))

        res = max(dist)
        return -1 if res == MAX_INT else res


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        """
        Time complexity: O(V * E)
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: list
            A: DFS
            Model: graph
        """
        MAX_INT = 2**32 - 1
        # [vertex: min delay, ]
        dist = [MAX_INT] * n
        # {vertex: [(next vertex, delay), ], }
        next_vertices = [[] for _ in range(n)]

        for src, dst, time in times:
            next_vertices[src - 1].append((dst - 1, time))

        def dfs(src_vertex, delay):
            if dist[src_vertex] <= delay:
                return

            dist[src_vertex] = delay

            for dst_vertex, dst_delay in next_vertices[src_vertex]:
                dfs(dst_vertex, delay + dst_delay)

        dfs(k - 1, 0)

        res = max(dist)
        return -1 if res == MAX_INT else res


print(Solution().networkDelayTime(
    [[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2) == 2)
print(Solution().networkDelayTime([[1, 2, 1]], 2, 1) == 1)
print(Solution().networkDelayTime([[1, 2, 1]], 2, 2) == -1)
print(Solution().networkDelayTime(
    [[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]], 4, 1) == 3)
print(Solution().networkDelayTime([[1, 2, 1], [2, 3, 1]], 3, 2) == -1)
print(Solution().networkDelayTime(
    [[1, 2, 1], [2, 3, 7], [1, 3, 4], [2, 1, 2]], 4, 1) == -1)
print(Solution().networkDelayTime([[2, 7, 63], [4, 3, 60], [1, 3, 53], [5, 6, 100], [1, 4, 40], [4, 7, 95], [4, 6, 97], [3, 4, 68], [1, 7, 75], [2, 6, 84], [
      1, 6, 27], [5, 3, 25], [6, 2, 2], [3, 7, 57], [5, 4, 2], [7, 1, 53], [5, 7, 35], [4, 1, 60], [5, 2, 95], [3, 5, 28], [6, 1, 61], [2, 5, 28]], 7, 3) == 119)
