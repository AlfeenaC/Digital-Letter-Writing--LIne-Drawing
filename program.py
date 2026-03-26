import turtle

screen = turtle.Screen()
screen.bgcolor("#1a1a2e")  
screen.setup(800, 600)
pen = turtle.Turtle()
pen.speed(2)
pen.pensize(3)

names_file = "names.txt"
names_list = []
colors = ["#ff6b6b", "#4ecdc4", "#45b7d1", "#f9ca24", "#6c5ce7", "#fd79a8", "#00b894", "#fdcb6e", "#e17055", "#74b9ff"]


CHARS = {
    'A': [(0,0), (5,15), (10,0), None, (2,7), (8,7)], 
    'B': [(0,0), (0,15), (8,15), (8,7), (0,7), None, (0,7), (8,7), (8,0), (0,0)],
    'C': [(10,15), (0,15), (0,0), (10,0)], 
    'D': [(0,0), (0,15), (8,15), (10,12), (10,3), (8,0), (0,0)],
    'E': [(10,15), (0,15), (0,7), (7,7), None, (0,7), (0,0), (10,0)], 
    'F': [(0,0), (0,15), (10,15), None, (0,7), (7,7)],
    'G': [(10,15), (0,15), (0,0), (10,0), (10,7), (5,7)], 
    'H': [(0,0), (0,15), None, (10,0), (10,15), None, (0,7), (10,7)],
    'I': [(3,0), (8,0), None, (5,0), (5,15), None, (3,15), (8,15)], 
    'J': [(0,3), (3,0), (7,0), (10,3), (10,15)],
    'K': [(0,0), (0,15), None, (10,15), (0,7), (10,0)], 
    'L': [(0,15), (0,0), (10,0)],
    'M': [(0,0), (0,15), (5,7), (10,15), (10,0)], 
    'N': [(0,0), (0,15), (10,0), (10,15)],
    'O': [(0,0), (0,15), (10,15), (10,0), (0,0)], 
    'P': [(0,0), (0,15), (10,15), (10,7), (0,7)],
    'Q': [(0,0), (0,15), (10,15), (10,0), (0,0), None, (7,3), (12,-2)], 
    'R': [(0,0), (0,15), (10,15), (10,7), (0,7), None, (5,7), (10,0)],
    'S': [(10,15), (0,15), (0,7), (10,7), (10,0), (0,0)], 
    'T': [(0,15), (10,15), None, (5,15), (5,0)],
    'U': [(0,15), (0,0), (10,0), (10,15)], 
    'V': [(0,15), (5,0), (10,15)],
    'W': [(0,15), (3,0), (5,7), (7,0), (10,15)], 
    'X': [(0,15), (10,0), None, (0,0), (10,15)],
    'Y': [(0,15), (5,7), (10,15), None, (5,7), (5,0)], 
    'Z': [(0,15), (10,15), (0,0), (10,0)],
    ' ': [], '-': [(0,7), (10,7)], '\'': [(5,15), (5,12)]
}

def draw_text(text, x, y, scale=2.0, color="white"):
    pen.pencolor(color)
    pen.penup()
    for char in text.upper():
        lines = CHARS.get(char, [])
        pen.goto(x, y)
        for pt in lines:
            if pt is None:
                pen.penup()
            else:
                pen.goto(x + pt[0] * scale, y + pt[1] * scale)
                pen.pendown()
        x += 15 * scale

def clear_screen():
    pen.clear()
    draw_text("ENTER NAME:", -150, 200, scale=2.0, color="#00d2ff")

def draw_names(names):
    pen.clear()
    pen.speed(2)
    y_pos = 150
    for i, n in enumerate(names):
        color = colors[i % len(colors)]
        draw_text(n, -200, y_pos, scale=2.5, color=color)
        y_pos -= 60


clear_screen()


while True:
    name = screen.textinput("Name Entry", "Enter a name (or click Cancel to finish):")
    if name is None or name.strip().lower() == 'done':
        break
    if name.strip():  # Skip empty
        names_list.append(name.strip())
        pen.clear()
        y_pos = 150
        for i, n in enumerate(names_list):
            color = colors[i % len(colors)]
            draw_text(n, -200, y_pos, scale=2.5, color=color)
            y_pos -= 60


with open(names_file, "w") as file:
    for name in names_list:
        file.write(name + "\n")


screen.bye()
