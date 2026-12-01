class DSU:
    def __init__(self, n) -> None:
        self.size = [1] * n
        self.parent = list(range(n))

    def find(self, u: int) -> int:
        while u != self.parent[u]:
            self.parent[u] = self.parent[self.parent[u]]
            u = self.parent[u]
        return u

    def union(self, u: int, v: int) -> bool:
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return True

        if self.size[pv] > self.size[pu]:
            (pu, pv) = (pv, pu)

        self.parent[pv] = pu
        self.size[pu] += self.size[pv]

        return False


class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        """
        Time complexity: O(V + E)
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: array
            A: DSU, cycle detection
        """
        dsu = DSU(len(edges))

        for (u, v) in edges:
            if dsu.union(u - 1, v - 1):
                return [u, v]

        return [-1, -1]


print(Solution().findRedundantConnection([[1, 2], [1, 3], [2, 3]]) == [2, 3])
print(Solution().findRedundantConnection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4])
print(Solution().findRedundantConnection([[3, 4], [1, 2], [2, 4], [3, 5], [2, 5]]) == [2, 5])
