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
size_of_image = 1080
img0 = cv.resize(image, (size_of_image, size_of_image))
file_help = 'help.png'
cv.imwrite(file_help, img0)


img = cv.imread(file_help)
assert img is not None, "file could not be read, check with os.path.exists()"
img_gray = cv.imread(file_help, cv.IMREAD_GRAYSCALE)

assert img_gray is not None, "file could not be read, check with os.path.exists()"

'''Old version
# Create factors
brightness = img_gray.ravel()
factors = []size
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
'''
# Histogram equalization:
# https://en.wikipedia.org/wiki/Histogram_equalization?fbclid=IwAR0SzinQAQVs0v8Rh6p5pApRpSV1CTZpjSr34s_sl0hHGTumwVYqM-IcTnw
'''L = 256

# Create histogram
probabilty_histogram = []
for i in range(L):
    probabilty_histogram.append(0)

for i in range(len(img_gray)):
    for brightness in img_gray[i]:
        probabilty_histogram[brightness] += 1

for i in range(L):
    probabilty_histogram[i] = probabilty_histogram[i] / size_of_image**2

# Create cumulative distribution function
cdf = []
cdf.append(probabilty_histogram[0])
for i in range(L-1):
    cdf.append(cdf[i] + probabilty_histogram[i+1])

print(probabilty_histogram)
print(cdf)

cdfy = []

'''
# Save the final image
filename = 'test_proc.jpg'
cv.imwrite(filename, img)