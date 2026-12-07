import sys

from helpers import read_input, run_tests

class Point:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    def _key(self):
        return (type(self), self.row, self.col)

    def __eq__(self, other):
        if self.row == other.row and self.col == other.col:
            return True
        else:
            return False

    def __hash__(self):
        return hash(self._key())

    def get(self):
        return [self.row, self.col]

    def get_row(self):
        return self.row

    def get_col(self):
        return self.col

class Grid:
    def __init__(self, grid: list):
        self.grid = grid

    def get(self):
        return self.grid

    def get_row(self, row):
        return self.grid[row]

    def get_column(self, col_n):
        col = []

        for row in self.grid:
            col.append(row[col_n])

        return col
            

    def get_point(self, point: Point):
        if point.row < 0 or point.col < 0:
            return None
        try:
            return(self.grid[point.row][point.col])
        except IndexError:
            return None

def is_square(grid: Grid, p1: Point, p3: Point):
        '''
        p1 #..# p2
           ....
           ....
        p3 #..# p4
        '''

        d = p3.get_row() - p1.get_row()
        p2 = Point(p1.get_row(), p1.get_col() + d)
        p4 = Point(p1.get_row() + d, p1.get_col() + d)

        if grid.get_point(p2) == '#' and grid.get_point(p4) == '#':
            return True
        else:
            return False

def check_for_squares(grid: Grid):
    count = 0
    for row in range(len(grid.get())):
        for col in range(len(grid.get_row(row))):

            p1 = Point(row, col)

            if grid.get_point(p1) == "#":
                shared_col = grid.get_column(p1.get_col())

                for i in range(row + 1, len(shared_col)):
                    if shared_col[i] == "#":
                        if is_square(grid, p1, Point(i, col)):
                            count += 1

    return count

def is_square_rotated(grid: Grid, p1: Point, p2: Point):
    dr = p2.row - p1.row
    dc = p2.col - p1.col

    p3 = Point(p1.row + dc, p1.col - dr)
    p4 = Point(p2.row + dc, p2.col - dr)

    if grid.get_point(p3) == "#" and grid.get_point(p4) == "#":
        return frozenset([p1, p2, p3, p4])
    else:
        return None
        
def check_for_squares_rotated(grid: Grid):
    count = set()

    '''
    find p1 and p2
    '''

    for row in range(len(grid.get())):
        for col in range(len(grid.get_row(row))):
            p1 = Point(row, col)

            if grid.get_point(p1) == '#':
                for next_row in range(row, len(grid.get())):
                    for next_col in range(len(grid.get_row(row))):
                        if p1.row == next_row and p1.col == next_col:
                            pass
                        else:
                            p2 = Point(next_row, next_col)
                            if grid.get_point(p2) == '#':
                                result = is_square_rotated(grid, p1, p2)
                                if result:
                                    count.add(result)

    return len(count)





def solve(content: str):
    regular = check_for_squares(Grid(content.splitlines()))
    rotated = check_for_squares_rotated(Grid(content.splitlines()))

    return regular, rotated


def main():
    if '--test' in sys.argv:
        run_tests('3', solve)
        return

    print('count: ', solve(read_input('3')))

if __name__ == "__main__":
    main()