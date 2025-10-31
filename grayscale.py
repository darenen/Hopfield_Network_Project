import main
import random
import numpy
from PIL import Image, ImageOps
import math
import main
from PIL import Image
import os
import gc
class Layer:
    def __init__(self, network):
      self.network = network
      #self.weights = main.calculate_weights(network)
    # takes in picture, makes the weights

    # def turn_on(pos):
    #     return



num_layers = 16 # each layer is 2 numbers (0-1) -> 0, (2-3) -> 1, etc
# floor(rgbvalue/2) = layer number

global weight_list
weight_list = []

# makes array of layers (for each shade of gray)

def image_to_array(image_name, max_sl=20):

    # open image and turn it into a numpy array
    img = Image.open(image_name)
    new_image = img.resize((max_sl, max_sl))
    bwimg = ImageOps.grayscale(new_image)
    numpydata = numpy.asarray(bwimg, dtype='int')  #len(numpydata[0]) = width, len(numpydata) = height

    # make it "types of gray" (0-128)
    for i in range(len(numpydata)):
        for j in range(len(numpydata[0])):
            numpydata[i][j] = int(numpydata[i][j]/(int(256/num_layers)))
    alist = [item.item() for sublist in numpydata for item in sublist]
    del numpydata
    gc.collect()
    return alist

# takes in a 
def layers_to_image(layer_list):
    side = int((len(layer_list[0].network))**0.5)
    img = Image.new('RGB', (side, side))
    # create 2d list 
    # iterate through every layer. iterate through every network of every layer and add the value of gray to a master list
    image_array = [0 for i in range(len(layer_list[0].network))]
    for layer in range(len(layer_list)):
        for index in range(len(layer_list[layer].network)):
            if layer_list[layer].network[index]==1:
                image_array[index] = int(256/num_layers)*layer
    # image array is now an array of RGB values
    # Then make the 2d list into an image
    for i in range(side):
        for j in range(side): # go through each pixel (i, j)
            val = image_array[i*side+j]
            img.putpixel((j, i), (val, val, val))
    del image_array
    gc.collect()
    # print(threed.transpose(2,0,1))
    return img

# takes in image array (of 0-128 values) and sorts it into the array of layers
def array_to_layers(array):
    layer_list = [Layer([-1 for _ in range(len(array))]) for i in range(num_layers)]
    for i in range(len(array)):
        layer_list[array[i]].network[i] = 1
    gc.collect()
    return layer_list

# fills out list of weights
def make_weights(layer_list):
    for layer in layer_list:
        x = main.calculate_weights(layer.network)
        weight_list.append(x)
    gc.collect()
    return weight_list

# takes in a numpy image with values between 0 and 128
# scrambles the image
def scramble_image(image_array, perturbation_percent = .1):
    perturbations = round(perturbation_percent * len(image_array))
    new_picture = list(image_array)
    for i in range(perturbations):
      new_picture[random.randint(0, len(image_array)-1)] = random.randint(0,num_layers-1)
    gc.collect()
    return new_picture

# run sim
def run(scrambled_layers, weight_list):
    # loops throuhgh each scrambled list and weight list
    fixed_list = [Layer([0 for j in range(0, len(scrambled_layers[0].network))]) for i in range(0,len(scrambled_layers))]
    for layer_num  in range(len(scrambled_layers)):
        fixed_list[layer_num].network = main.update_all_neurons(scrambled_layers[layer_num].network, weight_list[layer_num])
    gc.collect()
    return fixed_list

# save image
def save_image(image, filename = 'output_picture'):
  image.save(filename + '.png')


def rungif(scrambled_layers, weight_list):
    # loops throuhgh each scrambled list and weight list
    counter = 0
    fixed_list = [Layer([0 for j in range(0, len(scrambled_layers[0].network))]) for i in range(0,len(scrambled_layers))]
    for i in range(len(scrambled_layers[0].network)):
        for layer_num  in range(len(scrambled_layers)):
            s = main.update_neuron(i, scrambled_layers[layer_num].network, weight_list[layer_num])
            if s:
            #     counter+=1
            # if counter%10 ==0 and s:
                img = layers_to_image(scrambled_layers)
                img.save("slowanimation/img" + str(i) + ".png")
    #BELOW IS MAKING GIF FROM LIST OF IMAGES
    # Path to the folder containing the PNG images
    folder_path = 'slowanimation'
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
            # fixed_list[layer_num].network = main.update_all_neurons(scrambled_layers[layer_num].network, weight_list[layer_num])
    return fixed_list
#def update_neuron(index, neurons, weights):
# train weights for each layer
# for each layer, make an array/network
# scramble each layer
# fix each layer!!!!

image_array = image_to_array("marilyn.png", 40)
print("image opened")
scrambled = scramble_image(image_array)
print("scrambled!")
good_list = array_to_layers(image_array)

# marilynbw = layers_to_image(good_list)
# save_image(marilynbw, filename='bwmarilyn')

scrambled_list = array_to_layers(scrambled)
print("made layers from scrambled")

scrambled_img = layers_to_image(scrambled_list)
save_image(scrambled_img, filename = 'scrambled_marilyn')

weight_list = make_weights(good_list)
print("made weights")

# fixed = run(scrambled_list ,weight_list)
# print("ran sim")
fixed = rungif(scrambled_list ,weight_list)
print("ran gif")

returned = layers_to_image(fixed)
print("imagified")
save_image(returned)

print('done')