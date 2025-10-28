from PIL import Image
from collections import Counter

def replace_color(input_path, output_path, old_color, new_color, tolerance):
    """
    Replace all pixels matching old_color with new_color.

    Args:
        input_path (str): Path to input image.
        output_path (str): Path to save modified image.
        old_color (tuple): (R, G, B) color to replace.
        new_color (tuple): (R, G, B) replacement color.
        tolerance (int): Allowed difference per channel (0 = exact match).
    """
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()

    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = pixels[x, y]
            if (abs(r - old_color[0]) <= tolerance and
                abs(g - old_color[1]) <= tolerance and
                abs(b - old_color[2]) <= tolerance):
                pixels[x, y] = (*new_color, a)

    img.save(output_path)


x1,y1,z1 = map(int, input("Enter start RGB values in \"(x,y,z)\" format": ).strip("()").split(','))
try:
    x2,y2,z2 = map(int, input("Enter end RGB values in \"(x,y,z)\" format": ).strip("()").split(','))
    input_path = input("Enter photo start path: ")
    output_path = input("Enter photo path to save to (will create a new path): ")
    startcolor = (x1,y1,z1)
    endcolor = (x1,y1,z1)
    tolerance = int(input("Enter tolerance (This means that it will also change colors who's RGB values are a specified amount different. For example, a tolerance of 10 with a start color of (10,10,10), the program will search for colors that range from (0,0,0) to (20,20,20)): "))
    replace_color(input_path, output_path, startcolor, endcolor,tolerance)
    #changes color in photo
except:
    print("Invalid input, run the program again")


