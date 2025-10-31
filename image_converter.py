from sre_constants import RANGE_UNI_IGNORE
from PIL import Image, ImageOps
import numpy

def image_to_array(max_sl=100, image_name = "bird.png"):
    # open image and turn it into a numpy array
    img = Image.open(image_name)
    new_image = img.resize((max_sl, max_sl))
    bwimg = ImageOps.grayscale(new_image)
    numpydata = numpy.asarray(
        bwimg, dtype='int')  #len(numpydata[0]) = width, len(numpydata) = height
    # blank image
    # print(type(numpydata[0][0][0]))
    # black and white-ify the image
    
    # #printç
    #disp_img = Image.fromarray(new_img, 'RGB')
    # compress image
    # 
    
    # make it -1 and 1
    for i in range(len(numpydata)):
        for j in range(len(numpydata[0])):
            greyval = 1 * (numpydata[i][j] >= 122) + -1 * (numpydata[i][j] < 122)
            numpydata[i][j] = greyval

    alist = [item.item() for sublist in numpydata for item in sublist]
            
    return alist

def array_to_image(array):
    # threed= numpy.zeros((len(array[0]),len(array),3))

    # turn the numpy array into an image
    # print(type(array[0][0][0])) (value + 1) 255/2  
    # for i in range(len(array)):
    #     for j in range(len(array[0])):
    #         val = 255*(array[i][j]>0)
    #         threed[i][j] = [val, val, val]
    #threed.transpose(len(array),0,len(array[0])).reshape(len(array),3*len(array[0]))
    # print(threed)
    side = int((len(array))**0.5)
    img = Image.new('RGB', (side, side))
    for i in range(side):
        for j in range(side):
            val = 255*(array[i*side+j]>0)
            img.putpixel((j, i), (val, val, val))
    # print(threed.transpose(2,0,1))
    return img

    #https://pillow.readthedocs.io/en/stable/handbook/concepts.html#concept-modes

array = image_to_array(max_sl = 100, image_name='bat.png')
img = array_to_image(array)
img.save("temp.png")
