import heapq


class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        """
        Time complexity: O(nlogn)
        Auxiliary space complexity: O(n)
        Tags:
            DS: heap
            A: line sweep, sorting, iteration
        """
        trips.sort(key=lambda x: x[1])
        # heap((exit stop, passengers_exiting), )
        trip_heap = []
        passengers_in_car = 0

        for passengers_exiting, start, end in trips:
            while trip_heap and trip_heap[0][0] <= start:
                _, passengers_to_drop = heapq.heappop(trip_heap)
                passengers_in_car -= passengers_to_drop

            passengers_in_car += passengers_exiting

            if passengers_in_car > capacity:
                return False

            heapq.heappush(trip_heap, (end, passengers_exiting))

        return True


class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        """
        Time complexity: O(nlogn)
        Auxiliary space complexity: O(n)
        Tags:
            DS: array
            A: line sweep, prefix sum, sorting, iteration
        """
        events = []

        for passengers, start, end in trips:
            events.append((start, passengers))
            events.append((end, -passengers))
        events.sort()

        total = 0

        for _, passengers in events:
            total += passengers

            if total > capacity:
                return False

        return True


class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        """
        Time complexity: O(n)
        Auxiliary space complexity: O(n)
        Tags:
            DS: array
            A: line sweep, iteration
        """
        UPPER_BOUND = 1001
        time_line = [0] * UPPER_BOUND

        for passengers, start, end in trips:
            time_line[start] += passengers
            time_line[end] -= passengers

        for idx in range(UPPER_BOUND):
            capacity -= time_line[idx]

            if capacity < 0:
                return False

        return True


print(Solution().carPooling([[2, 1, 5], [3, 3, 7]], 4) == False)
print(Solution().carPooling([[2, 1, 5], [3, 3, 7]], 5) == True)
print(Solution().carPooling([[4, 5, 6], [6, 4, 7], [4, 3, 5], [2, 3, 5]], 13) == True)
print(Solution().carPooling([[2, 1, 5], [1, 2, 3], [3, 3, 7]], 4) == False)
print(Solution().carPooling([[9, 3, 6], [8, 1, 7], [6, 6, 8], [8, 4, 9], [4, 2, 9]], 28) == False)
