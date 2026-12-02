class Grid:
    def __init__(self, width, height, initial):
        self.width = width
        self.height = height
        self.grid = [
            [
                Node(x, y, initial[y][x])
                for x in range(self.width)
            ]
            for y in range(self.height)
        ]
        self.__set_neighbours()

    def __set_neighbours(self):
        for y in range(self.height):
            for x in range(self.width):
                node = self.grid[y][x]
                for k in range(-1, 2):
                    for s in range(-1, 2):
                        if 0 < y+k < self.height and 0 < x+s < self.width and (k!=0 or s!=0):
                            node.add_neighbour(self.grid[y+k][x+s])


class Node:
    def __init__(self, x, y, val):
        self.x = x
        self.y = y
        self.val = val
        self.neighbours = []

    def add_neighbour(self, neighbour):
        self.neighbours.append(neighbour)