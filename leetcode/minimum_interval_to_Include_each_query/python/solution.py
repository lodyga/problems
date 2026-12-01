import heapq


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        """
        Time complexity: O(nlogn + mlogm)
            n: interval length
            m: query length
        Auxiliary space complexity: O(n + m)
        Tags:
            DS: heap
            A: intervals
        """
        intervals.sort()
        query_data = [(query, idx) for idx, query in enumerate(queries)]
        query_data.sort()
        # heap((interval size, interval end), )
        interval_heap = []
        interval_idx = 0
        res = [-1] * len(queries)

        # for start, end in intervals:
        for query, query_idx in query_data:
            while (
                interval_idx < len(intervals)
                and intervals[interval_idx][0] <= query
            ):
                start, end = intervals[interval_idx]
                heapq.heappush(interval_heap, (end - start + 1, end))
                interval_idx += 1

            while interval_heap and interval_heap[0][1] < query:
                heapq.heappop(interval_heap)

            if interval_heap:
                res[query_idx] = interval_heap[0][0]

        return res


print(Solution().minInterval([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]) == [3, 3, 1, 4])
print(Solution().minInterval([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]) == [2, -1, 4, 6])
