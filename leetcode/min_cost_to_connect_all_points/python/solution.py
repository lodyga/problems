import heapq


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        Time complexity: O(V2logV)
        Auxiliary space complexity: O(V2)
        Tags:
            DS: heap, hash set, array
            A: greedy, MST, Prim
            Model: graph
        """
        n = len(points)
        is_connected = [False] * n
        connected_counter = 0
        point_heap = []
        heapq.heappush(point_heap, (0, 0))
        vertices = set(range(n))
        res = 0

        while connected_counter < n:
            (dist, idx) = heapq.heappop(point_heap)

            if is_connected[idx]:
                continue

            vertices.remove(idx)
            res += dist

            (x1, y1) = points[idx]
            is_connected[idx] = True
            connected_counter += 1

            for idx in vertices:
                (x2, y2) = points[idx]
                dist = abs(x1 - x2) + abs(y1 - y2)

                heapq.heappush(point_heap, (dist, idx))

        return res


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        Time complexity: O(V2logV)
        Auxiliary space complexity: O(V2)
        Tags:
            DS: heap, hash set, list
            A: greedy, MST, Prim
            Model: graph
        """
        n = len(points)
        # frontier map
        # {vertex: set((adjecent vertex, distance), ), }
        adj_vertices = [[] for _ in range(n)]

        for u, (x1, y1) in enumerate(points):
            for v, (x2, y2) in enumerate(points):
                if u > v:
                    distance = abs(x1 - x2) + abs(y1 - y2)
                    adj_vertices[u].append((v, distance))
                    adj_vertices[v].append((u, distance))

        visited = [False] * n
        edge_counter = 0
        res = 0
        # heap((distance, vertex), )
        vertex_heap = [(0, 0)]

        while edge_counter < n:
            distance, vertex = heapq.heappop(vertex_heap)

            if visited[vertex]:
                continue

            visited[vertex] = True
            edge_counter += 1
            res += distance

            for adj_vertex, adj_distance in adj_vertices[vertex]:
                if not visited[adj_vertex]:
                    heapq.heappush(vertex_heap, (adj_distance, adj_vertex))

        return res


class DSU:
    def __init__(self, n: int) -> None:
        self.size = [1] * n
        self.parent = list(range(n))
        self.components = n

    def find(self, u: int) -> int:
        while u != self.parent[u]:
            self.parent[u] = self.parent[self.parent[u]]
            u = self.parent[u]
        return u

    def union(self, u: int, v: int) -> bool:
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False
        elif self.size[pu] < self.size[pv]:
            (pu, pv) = (pv, pu)

        self.size[pu] += self.size[pv]
        self.parent[pv] = pu
        self.components -= 1
        return True


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        Time complexity: O(V2logV)
        Auxiliary space complexity: O(V2)
        Tags:
            DS: heap, array
            A: DSU, MST, Kruskal
            Model: graph
        """
        n = len(points)
        dsu = DSU(n)
        edges = []

        for u, (x1, y1) in enumerate(points):
            for v, (x2, y2) in enumerate(points):
                if u > v:
                    distance = abs(x1 - x2) + abs(y1 - y2)
                    # edges.append((distance, u, v))
                    heapq.heappush(edges, (distance, u, v))

        # O(ElogE) => O(V2logV2) => O(V2logV)
        # edges.sort()
        res = 0
        idx = 0

        while dsu.components > 1:
            # distance, u, v = edges[idx]
            distance, u, v = heapq.heappop(edges)

            if dsu.union(u, v):
                res += distance

            idx += 1

        return res


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        """
        Time complexity: O(V2)
        Auxiliary space complexity: O(V)
        Tags:
            DS: hash map, hash set
            A: greedy, MST, Prim
            Model: graph
        """
        def dist(u, v):
            x1, y1 = points[u]
            x2, y2 = points[v]
            return abs(x1 - x2) + abs(y1 - y2)

        n = len(points)
        visited = [False] * n
        min_dist = [10**9] * n

        min_dist[0] = 0
        total_dist = 0

        for _ in range(n):
            # 1. pick closest unvisited vertex
            u = -1

            for idx in range(n):
                if not visited[idx] and (u == -1 or min_dist[idx] < min_dist[u]):
                    u = idx

            visited[u] = True
            total_dist += min_dist[u]

            # 2. relax edges
            for v in range(n):
                if not visited[v]:
                    min_dist[v] = min(min_dist[v], dist(u, v))

        return total_dist


print(Solution().minCostConnectPoints(
    [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20)
print(Solution().minCostConnectPoints([[3, 12], [-2, 5], [-4, 1]]) == 18)
print(Solution().minCostConnectPoints([[0, 0]]) == 0)
print(Solution().minCostConnectPoints([[11, 12], [-9, 5], [-1, 5], [9, -8], [20, -17], [18, 19], [-1, 14], [16, 19], [
      2, 16], [14, 3], [1, -12], [19, 4], [5, -17], [-13, 6], [-4, 1], [-7, -16], [13, 7], [-20, -7], [20, -15]]) == 165)
