import numpy as np
import cv2 as cv
from numpy import sqrt

source_file = 'source-photos/noc.jpg'
#source_file = 'source-photos/-Hksevpf.jpeg'
img = cv.imread(source_file)
assert img is not None, "file could not be read, check with os.path.exists()"

img_gray = cv.imread(source_file, cv.IMREAD_GRAYSCALE)
assert img_gray is not None, "file could not be read, check with os.path.exists()"

brightness = img_gray.ravel()
factors = []
for i in range(256):
    factor1 = 2 - i/ 255
    factor2 = i/255
    factors.append(1+
    (factor1 ** 3 - factor1 **2 - factor1 + 3)*((255-i)/255)**4
    - factor2**5*((255-i)/255)
    )


for i in range(len(img)):
   for j in range(len(img[i])):          
        for k in range(3):
            #Wcześniejszy najlepszy: factor1 = factor1 * factor1 * factor1 - factor1 * factor1 - factor1 + 2                         
            img[i][j][k] *= factors[brightness[i*len(img[i]) +  j]]

filename = 'test_proc.jpg'

# Using cv2.imwrite() method 
# Saving the image 
cv.imwrite(filename, img)