from PIL import Image
import os
# Path to the folder containing the PNG images
folder_path = 'abc'
# Output GIF file path
output_path = 'animation2.gif'

# Get all the PNG files from the folder
png_files = [f for f in os.listdir(folder_path) if f.endswith('.png')]
# Load images into a list
images = []
for file in png_files:
				img_path = os.path.join(folder_path, file)
				images.append(Image.open(img_path))

# Save as GIF
images[0].save(output_path, save_all=True, append_images=images[1:], optimize=False, duration=100, loop=0)