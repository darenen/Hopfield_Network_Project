#make a heatmap of it
import seaborn as sns

# dimension of the picture
import math
import pandas as pd
import random
import numpy as np
import matplotlib.pyplot as plt
import gif

#returns how many neurons are different from original
def hamming_distance(original_picture, new_picture):
	counter = 0
	#print(original_picture)
	#print(new_picture)
	for i in range(len(original_picture)):
		if original_picture[i] != new_picture[i]:
			counter += 1
	return counter


# calculates the weights of the neurons
# returns a 2d list of weights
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


# implementation of the hebbian learning rule
# Returns true if the neurons flipped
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


# scrambles n square in the given picture
def picture_scrambler(pertubations, picture):
	new_picture = list(picture)
	for i in random.sample(range(len(picture)), pertubations):
		new_picture[i] *= -1
	return new_picture


# updates all the neurons
def update_all_neurons(scrambled_image, weights):
	for i in range(len(scrambled_image)):
		s = update_neuron(i, scrambled_image, weights)
	return scrambled_image


# generates a random grid (picture)
def random_picture(side_length):
	new_picture = []
	for i in range(side_length**2):
		new_picture.append(random.choice([-1, 1]))
	return new_picture


# prints a list in the pretty way (square)
def print_square(side_length, array):
	for i in range(side_length):
		print(array[i * side_length:i * side_length + side_length])
	return


# add the weights of the two pictures
def add_weights(weights, new_picture):
	new_weights = calculate_weights(new_picture)
	for row_index in range(len(weights)):
		for col_index in range(len(weights)):
			weights[row_index][col_index] += new_weights[row_index][col_index]
	return weights


#find hamming distnace = 0?
def run_sim(side_length, percent_pertubations, images):
	# define num of neurons
	# define pertubations as a constant from percentage pertubations
	# define picture array as images number of randomized pictures

	num_neurons = side_length**2
	perturbations = round(percent_pertubations * num_neurons)
	picture_array = [random_picture(side_length)]
	weights = calculate_weights(picture_array[0])

	# define weight matrix as the sum of all the weight matrixes of the images
	for i in range(1, images):
		picture_array.append(random_picture(side_length))
		weights = add_weights(weights, picture_array[i])

	# print(weights)
	#repeats for every picture
	for pic in picture_array:
		#scrambles the picture

		scrambled = picture_scrambler(perturbations, pic)
		#fixes the picture using the combined weight matrix
		scrambled = update_all_neurons(scrambled, weights)
		#calculates hamming distance
		distance = hamming_distance(pic, scrambled)
		#returns false if there is ever a nonzero hamming distance
		if distance != 0:
			return False

	return True

#testcase weights
def graph_values(max_neurons_sl=5, pert_increments=0.25):
	min_neurons = 3
	data = [
			[pert_increments * j
			 for j in range(1, int(0.5 /
														 pert_increments))] if i == min_neurons else [i]
			for i in range(min_neurons, max_neurons_sl + 1)
	]
	#data.append([i] for i in range(min_neurons,max_neurons_sl))
	for i in range(min_neurons, max_neurons_sl):
		side_length = i
		for j in [pert_increments * x for x in range(1, int(.5 / pert_increments))]:
			running = True
			num_images = 1
			while running:
				running = run_sim(side_length, j, num_images)
				# print(num_images)
				num_images += 1
			data[i - min_neurons + 1].append(num_images)
		print(i)
	# np.array(data)
	# print(data)
	return data
	#return heatmap?(data)


graph = graph_values(max_neurons_sl=15,pert_increments=.05  )  

columns = graph.pop(0)
index = [row.pop(0) for row in graph]
rounded_columns = [round(i,2) for i in columns]

df = pd.DataFrame(graph,columns = rounded_columns,index = index)
df.head()

plt.figure(figsize=(10, 8))
heatmap = sns.heatmap(df, annot=True, fmt=".2f", cmap="viridis")

# Add labels to the axes
plt.xlabel('Pertubations')
plt.ylabel('Side Lengths')

# Add a title to the heatmap
plt.title('Capacity of Images in a Hopfield Network')

# Show the plot
plt.show()