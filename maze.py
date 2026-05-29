from graphics import Window
from cell import Cell
import time
import random

class Maze:
    def __init__(self, x1: int, y1: int,
                 num_rows: int, num_cols: int,
                 cell_size_x: float, cell_size_y: float,
                 win: Window = None,
                 seed: int | None = None,) -> None:
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__cells: list[list[Cell]] = []
        self.__win = win
        if seed: random.seed(seed)
        self.__create_cells()
        #time.sleep(100)
        self.__break_entrance_and_exit()
        self.__break_walls_r(0,0)
        self.__reset_cells_visited()
    def __create_cells(self) -> None:
        for i1 in range(self.__num_cols):
            col_cells: list[Cell] = []
            for j1 in range(self.__num_rows):
                col_cells.append(Cell(self.__win))
            self.__cells.append(col_cells)
        for i1 in range(self.__num_cols):
            for j1 in range(self.__num_rows):
                self.__draw_cell(i1, j1)
        # Remember that:
        #  i1 increasing is moving to the right,
        #  i1 decreasing is moving to the left,
        #  j1 increasing is moving down, and
        #  j1 decreasing is moving up. 
    def __draw_cell(self, i1: int, j1: int) -> None:
        if self.__win is None: return
        x1 = self.__x1 + i1 * self.__cell_size_x
        y1 = self.__y1 + j1 * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        self.__cells[i1][j1].draw(x1, y1, x2, y2)
        self.__animate()
    def __animate(self) -> None:
        if self.__win is None: return
        self.__win.redraw()
        time.sleep(0.05)
    def __break_entrance_and_exit(self) -> None:
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0,0)
        self.__cells[self.__num_cols-1][self.__num_rows-1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols-1,self.__num_rows-1)
    def __break_walls_r(self, i1: int, j1: int) -> None:
        self.__cells[i1][j1].visited = True
        while True:
            next_index_list = []

            # Determine which cell(s) to visit next.
            # Is there a cell to the immediate left of us?
            # Have we already been to the cell to the left of us?
            if i1 > 0 and not self.__cells[i1-1][j1].visited:
                next_index_list.append((i1-1,j1))
            # Is there a cell to the immediate right of us?
            # Have we already been to the cell to the right of us?
            if i1 < self.__num_cols-1 and not self.__cells[i1+1][j1].visited:
                next_index_list.append((i1+1,j1))
            # Is there a cell immediately above us?
            # Have we already been to the cell above us?
            if j1 > 0 and not self.__cells[i1][j1-1].visited:
                next_index_list.append((i1,j1-1))
            # Is there a cell immediately below us?
            # Have we already been to the cell below us?
            if j1 < self.__num_rows-1 and not self.__cells[i1][j1+1].visited:
                next_index_list.append((i1,j1+1))

            # If there is nowhere to go from here,
            #  if we've already visited every adjacent cell,
            #  just break out.
            if len(next_index_list) == 0:
                self.__draw_cell(i1,j1)
                return

            # Randomly choose the next direction to go
            #  by picking one neighboring cell out of next_index_list.
            direction_index = random.randrange(len(next_index_list))
            next_index = next_index_list[direction_index]

            # Knock out walls between the cell we're in
            #  and the one we're going to.
            # Moving right means knocking out
            #  the current cell's right wall and the next cell's left wall.
            if next_index[0] == i1 + 1:
                self.__cells[i1][j1].has_right_wall = False
                self.__cells[i1+1][j1].has_left_wall = False
            # Moving left means knocking out
            #  the current cell's left wall and the next cell's right wall.
            if next_index[0] == i1 - 1:
                self.__cells[i1][j1].has_left_wall = False
                self.__cells[i1-1][j1].has_right_wall = False
            # Moving down means knocking out
            #  the current cell's bottom wall and the next cell's top wall.
            if next_index[1] == j1 + 1:
                self.__cells[i1][j1].has_bottom_wall = False
                self.__cells[i1][j1+1].has_top_wall = False
            # Moving up means knocking out
            #  the current cell's top wall and the next cell's bottom wall.
            if next_index[1] == j1 - 1:
                self.__cells[i1][j1].has_top_wall = False
                self.__cells[i1][j1-1].has_bottom_wall = False

            # Recursively visit the next cell.
            self.__break_walls_r(next_index[0], next_index[1])
    def __reset_cells_visited(self) -> None:
        for i1 in range(self.__num_cols):
            for j1 in range(self.__num_rows):
                self.__cells[i1][j1].visited = False
    def solve(self) -> bool:
        return self._solve_r(0,0)
    def _solve_r(self, i1: int, j1: int) -> bool:
        self.__animate()
        self.__cells[i1][j1].visited = True
        # If the current location is the exit spot, return true automatically.
        if (i1 == self.__num_cols - 1):
            if (j1 == self.__num_rows - 1):
                return True
        # Use exhaustive search to see if we can get
        #  from the current location to the exit cell.
        #  True means we can get to the end. False means we can't.
        # If we aren't on the left edge of the maze,
        #  if there is no wall keeping us from moving to the left, and
        #  if we haven't been in the cell to the left already,
        #  try going left and see if that leads to the end cell.
        if (i1 > 0 and not self.__cells[i1][j1].has_left_wall
                   and not self.__cells[i1-1][j1].visited):
            self.__cells[i1][j1].draw_move(self.__cells[i1-1][j1])
            if self._solve_r(i1-1,j1): return True
            else: self.__cells[i1][j1].draw_move(self.__cells[i1-1][j1], True)
        # If we aren't on the right edge of the maze,
        #  if there is no wall keeping us from moving to the right, and
        #  if we haven't been in the cell to the right already,
        #  try going right and see if that leads to the end cell.
        if (i1 < self.__num_cols - 1 and not self.__cells[i1][j1].has_right_wall
                                     and not self.__cells[i1+1][j1].visited):
            self.__cells[i1][j1].draw_move(self.__cells[i1+1][j1])
            if self._solve_r(i1+1,j1): return True
            else: self.__cells[i1][j1].draw_move(self.__cells[i1 + 1][j1], True)
        # If we aren't on the top edge of the maze,
        #  if there is no wall keeping us from moving up, and
        #  if we haven't been in the cell above already,
        #  try going up and see if that leads to the end cell.
        if (j1 > 0 and not self.__cells[i1][j1].has_top_wall
                   and not self.__cells[i1][j1-1].visited):
            self.__cells[i1][j1].draw_move(self.__cells[i1][j1-1])
            if self._solve_r(i1,j1-1): return True
            else: self.__cells[i1][j1].draw_move(self.__cells[i1][j1-1], True)
        # If we aren't on the bottom edge of the maze,
        #  if there is no wall keeping us from moving down, and
        #  if we haven't been in the cell below already,
        #  try going down and see if that leads to the end cell.
        if (j1 < self.__num_rows - 1 and not self.__cells[i1][j1].has_bottom_wall
            and not self.__cells[i1][j1+1].visited):
            self.__cells[i1][j1].draw_move(self.__cells[i1][j1+1])
            if self._solve_r(i1, j1+1): return True
            else: self.__cells[i1][j1].draw_move(self.__cells[i1][j1+1], True)
        # If we try all four directions and can't find a path forward,
        #  we return False, meaning that the current location is not
        #  part of the solution (assuming it exists).
        return False
        
    
