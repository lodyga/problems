import heapq


class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], first_src: int, final_dst: int, k: int) -> int:
        """
        Time complexity: O(Elog(V*k))
        Auxiliary space complexity: O(V*k)
        Tags:
            DS: heap, list
            A: greedy, Dijkstra with cache
            Model: graph
        """
        INT_MAX = 2**32 - 1

        cache = [[INT_MAX] * (k + 2) for _ in range(n)]
        flight_paths = [[] for _ in range(n)]

        for (src, dst, price) in flights:
            flight_paths[src].append((dst, price))

        # heap((partial price, city, transit counter))
        flight_heap = []
        heapq.heappush(flight_heap, (0, first_src, 0))

        while flight_heap:
            partial_price, city, transit_counter = heapq.heappop(flight_heap)

            if city == final_dst:
                return partial_price

            if (
                partial_price > cache[city][transit_counter]
                or transit_counter == k + 1
            ):
                continue

            for next_dst, next_price in flight_paths[city]:
                next_partial_price = partial_price + next_price

                if next_partial_price < cache[next_dst][transit_counter + 1]:
                    cache[next_dst][transit_counter + 1] = next_partial_price
                    heapq.heappush(
                        flight_heap,
                        (next_partial_price, next_dst, transit_counter + 1)
                    )

        return -1


class Solution:
    def findCheapestPrice(self, N: int, flights: list[list[int]], firstSrc: int, finalDst: int, k: int) -> int:
        """
        Time complexity: O(E*k)
            O(E*V) => O(E*V)
        Auxiliary space complexity: O(V + E)
        Tags:
            DS: array
            A: BFS, Bellman-Ford
            Model: graph
        """
        INT_MAX = 2**32 - 1
        price_cache = [INT_MAX] * N
        price_cache[firstSrc] = 0

        for _ in range(k + 1):
            cache_copy = price_cache.copy()

            for src, dst, price in flights:
                if price_cache[src] == INT_MAX:
                    continue

                elif price_cache[src] + price < cache_copy[dst]:
                    cache_copy[dst] = price_cache[src] + price

            price_cache = cache_copy

        if price_cache[finalDst] == INT_MAX:
            return -1
        else:
            return price_cache[finalDst]


print(Solution().findCheapestPrice(4, [[0, 1, 100], [1, 2, 100], [
      2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1) == 700)
print(Solution().findCheapestPrice(
    3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1) == 200)
print(Solution().findCheapestPrice(
    3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0) == 500)
print(Solution().findCheapestPrice(5, [[4, 1, 1], [1, 2, 3], [0, 3, 2], [0, 4, 10], [3, 1, 1], [1, 4, 3]], 2, 1, 1) == -1)
print(Solution().findCheapestPrice(5, [[1, 0, 5], [2, 1, 5], [
      3, 0, 2], [1, 3, 2], [4, 1, 1], [2, 4, 1]], 2, 0, 2) == 7)
print(Solution().findCheapestPrice(11, [[0, 3, 3], [3, 4, 3], [4, 1, 3], [0, 5, 1], [5, 1, 100], [0, 6, 2], [
      6, 1, 100], [0, 7, 1], [7, 8, 1], [8, 9, 1], [9, 1, 1], [1, 10, 1], [10, 2, 1], [1, 2, 100]], 0, 2, 4) == 11)
print(Solution().findCheapestPrice(13, [[11, 12, 74], [1, 8, 91], [4, 6, 13], [7, 6, 39], [5, 12, 8], [0, 12, 54], [8, 4, 32], [0, 11, 4], [4, 0, 91], [11, 7, 64], [6, 3, 88], [8, 5, 80], [11, 10, 91], [10, 0, 60], [8, 7, 92], [12, 6, 78], [6, 2, 8], [4, 3, 54], [3, 11, 76], [3, 12, 23], [11, 6, 79], [6, 12, 36], [2, 11, 100], [2, 5, 49], [7, 0, 17], [5, 8, 95], [3, 9, 98], [8, 10, 61], [
      2, 12, 38], [5, 7, 58], [9, 4, 37], [8, 6, 79], [9, 0, 1], [2, 3, 12], [7, 10, 7], [12, 10, 52], [7, 2, 68], [12, 2, 100], [6, 9, 53], [7, 4, 90], [0, 5, 43], [11, 2, 52], [11, 8, 50], [12, 4, 38], [7, 9, 94], [2, 7, 38], [3, 7, 88], [9, 12, 20], [12, 0, 26], [10, 5, 38], [12, 8, 50], [0, 2, 77], [11, 0, 13], [9, 10, 76], [2, 6, 67], [5, 6, 34], [9, 7, 62], [5, 3, 67]], 10, 1, 10) == -1)
