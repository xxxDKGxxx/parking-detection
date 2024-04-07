import numpy as np
import cv2 as cv
from numpy import sqrt

#source_file = 'source-photos/noc.jpg'
source_file = 'source-photos/org.jpeg'
#source_file = 'source-photos/-Hksevpf.jpeg'

# Open image
image = cv.imread(source_file)
assert image is not None, "file could not be read, check with os.path.exists()"

# Change size
#fc = 640/len(image[0])
fc = 1
img0 = cv.resize(image, (0,0),fx=fc, fy=fc)
file_help = 'help.png'
cv.imwrite(file_help, img0)


img = cv.imread(file_help)
assert img is not None, "file could not be read, check with os.path.exists()"
img_gray = cv.imread(file_help, cv.IMREAD_GRAYSCALE)
assert img_gray is not None, "file could not be read, check with os.path.exists()"

# Create factors
brightness = img_gray.ravel()
factors = []
for i in range(256):
    factor1 = 2 - i/ 255
    factor2 = i/255
    factors.append(1+
    (factor1 **2 - factor1 + 1)*((255-i)/255)**6
    - factor2**7*((255-i)/255)
    )
    #print(i, factors[i])

# Change histogram
for i in range(len(img)):
   for j in range(len(img[i])):          
        for k in range(3):
            #Wcześniejszy najlepszy: factor1 = factor1 * factor1 * factor1 - factor1 * factor1 - factor1 + 2                         
            img[i][j][k] *= factors[brightness[i*len(img[i]) +  j]]

# Save the final image
filename = 'test_proc.jpg'
cv.imwrite(filename, img)