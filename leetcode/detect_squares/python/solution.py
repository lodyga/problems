class DetectSquares:
    """
    Time complexity: 
        add: O(1)
        count: O(n)
    Auxiliary space complexity: O(n)
    Tags:
        DS: hash map
        A: iteration
    """

    def __init__(self) -> None:
        # {(x, y): frequency}
        self.points = {}

    def add(self, point: list[int]) -> None:
        point_tuple = (point[0], point[1])
        self.points[point_tuple] = self.points.get(point_tuple, 0) + 1

    def count(self, new_point: list[int]) -> int:
        nx, ny = new_point
        res = 0

        for (x, y) in self.points.keys():
            if (
                x != nx and y != ny
                and abs(x - nx) == abs(y - ny)
                and (nx, y) in self.points
                and (x, ny) in self.points
            ):
                res += self.points[(x, y)] \
                    * self.points[(nx, y)] \
                    * self.points[(x, ny)]

        return res


detectSquares = DetectSquares()
detectSquares.add([3, 10])
detectSquares.add([11, 2])
detectSquares.add([3, 2])
print(detectSquares.count([11, 10]) == 1)
print(detectSquares.count([14, 8]) == 0)
detectSquares.add([11, 2])
print(detectSquares.count([11, 10]) == 2)
