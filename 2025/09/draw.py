import sys
from turtle import Canvas, Turtle, TurtleScreen
from PIL import Image

def load_lines(lines: list[str]) -> list[tuple[int, int]]:
    res = []
    for line in lines:
        a, b = line.strip().split(",")
        res.append((int(a), int(b)))
    return res

def draw(points: list[tuple[int, int]], filename: str) -> None:
    t = Turtle()
    t.speed(0)
    t.penup()
    t.goto(*points[0])
    t.pendown()
    for x, y in points[1:]:
        t.goto(x,y)
    t.goto(*points[0])
    t.penup()
    t.hideturtle()
    screen = TurtleScreen(Canvas())
    tmp_filename = "tmp.ps"
    screen.getcanvas().postscript(file=tmp_filename)
    turtle_img = Image.open(tmp_filename)
    turtle_img.save(filename, "png")
    

if __name__ == "__main__":
    args = sys.argv[1:]
    input_filename = args[0]
    output_filename = args[1]
    with open(input_filename, "r") as f:
        lines = f.readlines()
    points = load_lines(lines)
    draw(points, output_filename)
