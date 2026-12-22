from pathlib import Path
import colorgram

image_path = Path(__file__).parent / "image.jpg"
print(image_path)
rgb_colors = []
colors = colorgram.extract(image_path, 30)
for color in colors:
    r= color.rgb.r
    g= color.rgb.g
    b= color.rgb.b
    rgb_colors.append((r, g, b))

print(rgb_colors)