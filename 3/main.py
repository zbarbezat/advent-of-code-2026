import sys

from helpers import read_input, run_tests

class Point:
    def __init__(self, row, col):
        self.row = row
        self.col = col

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
        try:
            return(self.grid[point.row][point.col])
        except IndexError:
            pass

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


def solve(content: str):
    return check_for_squares(Grid(content.splitlines()))


def main():
    if '--test' in sys.argv:
        run_tests('3', solve)
        return

    print('count: ', solve(read_input('3')))

if __name__ == "__main__":
    main()