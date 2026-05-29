
from graphics import Point, Line, Window

class Cell:
    def __init__(self, win: Window = None) -> None:
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.visited = False
        self._x1 = -1.0
        self._x2 = -1.0
        self._y1 = -1.0
        self._y2 = -1.0
        self._win = win
    def draw(self,
             x1: float, y1: float, x2: float, y2: float) -> None:
        if self._win is None: return
        self._x1 = x1
        self._x2 = x2
        self._y1 = y1
        self._y2 = y2
        color = "black" if self.has_left_wall else "white"
        self._win.draw_line(Line(Point(x1,y1),Point(x1,y2)),color)
        color = "black" if self.has_top_wall else "white"
        self._win.draw_line(Line(Point(x1,y1),Point(x2,y1)),color)
        color = "black" if self.has_right_wall else "white"
        self._win.draw_line(Line(Point(x2,y1),Point(x2,y2)),color)
        color = "black" if self.has_bottom_wall else "white"
        self._win.draw_line(Line(Point(x1,y2),Point(x2,y2)),color)
    def draw_move(self, to_cell: "Cell", undo: bool = False) -> None:
        if self._win is None: return
        fill_color = "gray" if undo == True else "red"
        c1_center_x = 0.5 * (self._x1 + self._x2)
        c1_center_y = 0.5 * (self._y1 + self._y2)
        c2_center_x = 0.5 * (to_cell._x1 + to_cell._x2)
        c2_center_y = 0.5 * (to_cell._y1 + to_cell._y2)
        line = Line(Point(c1_center_x,c1_center_y),
                    Point(c2_center_x,c2_center_y))
        self._win.draw_line(line, fill_color)


    

