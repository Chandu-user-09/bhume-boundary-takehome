from bhume import load, patch_for_plot
from bhume.geo import open_imagery
from PIL import Image

village = load("data/34855_vadnerbhairav_chandvad_nashik")

plot = village.plots.iloc[0]

with open_imagery(village.imagery_path) as src:
    patch = patch_for_plot(src, plot.geometry)

img = Image.fromarray(patch.image)
img.save("my_first_plot.png")

print("Image saved as my_first_plot.png")