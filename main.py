# dimension of the picture
import image_converter
import gc
import math
import matplotlib.pyplot as plt
import numpy as np
import random
import seaborn as sns
import aspose.words as aw
#https://products.aspose.com/words/python-net/merge/png-to-gif/

#returns how many neurons are different from original
def hamming_distance(original_picture, new_picture):
  counter = 0
  #print(original_picture)
  #print(new_picture)
  for i in range(len(original_picture)):
    if original_picture[i] != new_picture[i]:
      counter += 1
  gc.collect()
  return counter


# calculates the weights of the neurons
# returns a 2d list of weights
def calculate_weights(picture):
  # makes weight array
  weights = [[0.0 for j in range(len(picture))] for i in range(len(picture))]
  # weights = ai * aj
  pic_len = len(picture)
  for i in range(0, pic_len):
    for j in range(0, pic_len):
      if i == j:
        weights[i][j] = 0
      elif picture[i] == picture[j]:
        weights[i][j] = 1/pic_len
      else:
        weights[i][j] = -1/pic_len
  gc.collect()
  return weights


# implementation of the update_all_neurons learning rule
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
  gc.collect()
  if (neurons[index] * value) < 0:
    neurons[index] *= -1
    return True
  return False



# updates all the neurons
def update_all_neurons(scrambled_image, weights):
  for i in range(len(scrambled_image)):
    update_neuron(i, scrambled_image, weights)
  gc.collect()
  return scrambled_image


# generates a random grid (picture)
def random_picture(side_length):
  new_picture = []
  for _ in range(side_length**2):
    new_picture.append(random.choice([-1, 1]))
  gc.collect()
  return new_picture


# prints a list in the pretty way (square)
def print_square(side_length, array):
  for i in range(side_length):
    print(array[i * side_length:i * side_length + side_length])
  gc.collect()
  return


# hebbian
def hebbian(weights, new_picture):
  new_weights = calculate_weights(new_picture)
  for row_index in range(len(weights)):
    for col_index in range(len(weights)):
      weights[row_index][col_index] += new_weights[row_index][col_index]
  gc.collect()
  return weights


# storkey 
def storkey(weights, new_image):
    n = len(new_image)
    for i in range(n):
      for j in range(n):
        hij = hvij(i,j,weights, new_image)
        hji = hvij(j,i,weights, new_image)
        weights[i][j] += 1/n*(new_image[i]*new_image[j] - (new_image[i]*hji/n) - (new_image[j]*hij/n))
    gc.collect()
    return weights

# h function in storkey
def hvij(i, j, weights, current_image):
  sum = 0
  for k in range(len(current_image)):
    if(k!= i and k!= j):
      sum += weights[i][k] * current_image[k]
  gc.collect()
  return sum
  
# scrambles picture
def picture_scrambler(pertubations, picture):
  new_picture = list(picture)
  for i in random.sample(range(len(picture)), pertubations):
    new_picture[i] *= -1
  gc.collect()
  return new_picture
def run_sim_one(side_length, images, mode = 'h'):
  # define num of neurons
  # define pertubations as a constant from percentage pertubations
  # define picture array as images number of randomized pictures

  num_neurons = side_length**2
  perturbations = 1
  picture_array = [random_picture(side_length)]
  weights = calculate_weights(picture_array[0])
  # define weight matrix as the sum of all the weight matrixes of the images
  for i in range(1, images):
    picture_array.append(random_picture(side_length))
    if mode == 'h':
      weights = hebbian(weights, picture_array[i])
    elif mode == 's':
      weights = storkey(weights, picture_array[i])
  gc.collect()
  #repeats for every picture
  for pic in picture_array:
    #scrambles the picture

    scrambled = change_one(pic)
    #fixes the picture using the combined weight matrix
    scrambled = update_all_neurons(scrambled, weights)
    #calculates hamming distance
    distance = hamming_distance(pic, scrambled)
    #returns false if there is ever a nonzero hamming distance
    if distance != 0:
      return False
    gc.collect()
  return True
#find hamming distnace = 0?
def run_sim_random(side_length, percent_pertubations, images, mode = 'h'):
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
    if mode == 'h':
      weights = hebbian(weights, picture_array[i])
    elif mode == 's':
      weights = storkey(weights, picture_array[i])
  gc.collect()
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
  gc.collect() 
  return True

#change one neuron
def change_one(picture):
  new_picture = list(picture)
  index = int(random.random() * len(new_picture))
  new_picture[index] *= -1
  return new_picture

# run sim with images
def run_sim_images(side_length, percent_pertubations, images, mode='h'):
  num_neurons = side_length**2
  perturbations = round(percent_pertubations * num_neurons)
  weights = calculate_weights(images[0])
  # define weight matrix as the sum of all the weight matrixes of the images
  for i in range(1, len(images)):
    if mode=='h':
      weights = hebbian(weights, images[i])
    elif mode =='s':
      weights = storkey(weights, images[i])
  gc.collect()
  # print(weights)
  #repeats for every picture
  i = 1
  for pic in images:
    #scrambles the picture
    scrambled = picture_scrambler(perturbations, pic)
    img = image_converter.array_to_image(scrambled)
    img.save("img" + str(i) + "scrambled.png")
    #fixes the picture using the combined weight matrix
    scrambled = update_all_neurons(scrambled, weights)
    img = image_converter.array_to_image(scrambled)
    img.save("img" + str(i) + "fixed.png")
    #calculates hamming distance
    distance = hamming_distance(pic, scrambled)
    #returns false if there is ever a nonzero hamming distance
    if distance != 0:
      print(i)
      return False
    i+=1
  gc.collect()
  return True


#testcase weights
def graph_values(max_neurons_sl=25, pert_increments=0.1):
  min_neurons = 3
  data = [
      [pert_increments * j
       for j in range(1, int(1 /
                             pert_increments))] if i == min_neurons else [i]
      for i in range(min_neurons, max_neurons_sl + 1)
  ]
  #data.append([i] for i in range(min_neurons,max_neurons_sl))
  for i in range(min_neurons, max_neurons_sl):
    side_length = i
    for j in [pert_increments * x for x in range(1, int(1 / pert_increments))]:
      running = True
      num_images = 1
      while running:
        running = run_sim_random(side_length, j, num_images)
        # print(num_images)
        num_images += 1
      data[i - min_neurons + 1].append(num_images)
  gc.collect()
  # np.array(data)
  # print(data)
  return data
  #return heatmap?(data)
#gifcreator


max_sl=100
birdarray = image_converter.image_to_array(max_sl=max_sl, image_name = "bird.png")
screwed_bird = picture_scrambler(1000, birdarray)
img = image_converter.array_to_image(screwed_bird)
img.save("scrambled_bird.png")
# batarray = image_converter.image_to_array(max_sl=max_sl, image_name="bat.png")
# print(run_sim_images(max_sl, 1/100,[birdarray], mode = 'h'))

