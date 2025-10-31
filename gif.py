import image_converter
import math
import random
def picture_scrambler(pertubations, picture):
	new_picture = list(picture)
	for i in random.sample(range(len(picture)), pertubations):
		new_picture[i] *= -1
	return new_picture
def calculate_weights(picture):
	# makes weight array
	weights = [[5 for j in range(len(picture))] for i in range(len(picture))]
	# weights = ai * aj
	for i in range(0, len(picture)):
		for j in range(0, len(picture)):
			if i == j:
				weights[i][j] = 0
			elif picture[i] == picture[j]:
				weights[i][j] = 1
			else:
				weights[i][j] = -1
	return weights
def update_neuron(index, neurons, weights):
	value = 0
	#calculates the weighted sum
	for i in range(len(neurons)):
		# print(weights[index][i] * neurons[i])
		value += weights[index][i] * neurons[i]
	# print(value, neurons[index])
	# print('\n')
	#if signs are not the same flip it
	if (neurons[index] * value) < 0:
		neurons[index] *= -1
		return True
	return False
def gifcreator(scrambled_image,weights,pertubations):
	counter = 0
	for i in range(len(scrambled_image)):
		s = update_neuron(i, scrambled_image, weights)
		if s:
			counter+=1
			#if something is changed 
			#add image to birdoanimation file
		if counter%(math.ceil(pertubations))==0:
			img = image_converter.array_to_image(scrambled_image)
			img.save("birdoanimation/img" + str(counter) + ".png")
	return scrambled_image
#def update_neuron(index, neurons, weights):

# birdarray = image_converter.image_to_array(max_sl=100)
# screwedbird = picture_scrambler(1000, birdarray)
# img = image_converter.array_to_image(screwedbird)
# img.save("input.png")

# fixedbird = gifcreator(screwedbird, calculate_weights(birdarray),1000)
# img2 = image_converter.array_to_image(fixedbird)
# img2.save("output.png")
from PIL import Image
import os

# Path to the folder containing the PNG images
folder_path = 'birdoanimation'
# Output GIF file path
output_path = 'animation.gif'

# Get all the PNG files from the folder
png_files = [f for f in os.listdir(folder_path) if f.endswith('.png')]
# Load images into a list
images = []
for file in png_files:
		img_path = os.path.join(folder_path, file)
		images.append(Image.open(img_path))

# Save as GIF
images[0].save(output_path, save_all=True, append_images=images[1:], optimize=False, duration=100, loop=0)