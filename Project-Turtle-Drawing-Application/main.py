# import turtle and json
import turtle
import json
# Load JSON data and return it as a Python dictionary
json_object = [{
                "shape": "square",
                "colour": "red",
                "size": 100,
                "position": [0,0]},
              {
                "shape": "triangle",
                "colour": "blue",
                "size": 80,
                "position": [-120,-50]},
                {
                "shape": "rectangle",
                "colour": "green",
                "size": [150, 50],
                "position": [120,50]}]
def load_config(filename):
  # Open the JSON and read it
  with open(filename, "r") as file:
     return json.load(file)
    
# The function takes in turtle and the dictionary of shapes
def draw_shape(t, shape_info):
    # Move the turtle to the starting position without drawing
    t.penup()
    t.goto(shape_info["position"][0], shape_info["position"][1])
    t.pendown()
    # Set the color for the shape
    t.color(shape_info["colour"])

    # Check the shape type and draw accordingly for sqaure
    if shape_info["shape"] == "square":
      # Begin filling the color inside the square
      t.begin_fill()
      for _ in range(4):  # A square has four sides
          # Move forward by 'size' units
          t.forward(shape_info["size"])
          # Turn the turtle by 90 degrees
          #t not turtle
          t.right(90)
        # Complete the filling
      t.end_fill()
    # Check the shape type and draw accordingly for triangle
    elif shape_info["shape"] == "triangle":
      # Begin filling the color inside the triangle
      t.begin_fill()
      for _ in range(3):  # A triangle has three sides
        # Move forward by 'size' units
        #missing shape_infor['size']
        t.forward(shape_info["size"])
        # Turn the turtle by 120 degrees
        # triangle is upside down
        t.left(120)
      # Complete the filling
      t.end_fill() 

    # Check the shape type and draw accordingly for rectangle
    elif shape_info["shape"] == "rectangle":
      # Begin filling the color inside the rectangle
      t.begin_fill()
      # A rectangle has two sets of equal sides
      for _ in range(2):  
        # Move forward by the width
        t.forward(shape_info["size"][0])
        # Turn right by 90 degrees
        t.right(90)
        # Move forward by the height
        t.forward(shape_info["size"][1])
        # Turn right by 90 degrees again
        t.right(90)
      # Complete the filling
      t.end_fill()
    elif shape_info["shape"] == "circle":
      # Begin filling the color inside the square
      t.begin_fill()
      t.circle(shape_info["size"])
        # Complete the filling
      t.end_fill()

def main():
    # Load configuration data from JSON file
    config = load_config("shapes.json")

    # Initialize the turtle screen
    screen = turtle.Screen()
    screen.title("Shapes")
    turtle.screensize(800, 500)

    # Create a turtle object for drawing
    t = turtle.Turtle()
    # Set the drawing speed of the turtle
    t.speed(1) 

    # Draw each shape as per the configuration with a for loop
    for shape in config:
       draw_shape(t, shape)

    # Hide the turtle cursor and keep the window open
    t.hideturtle()
    screen.mainloop()

if __name__ == "__main__":
    main()
