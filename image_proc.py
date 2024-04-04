import numpy as np
import cv2 as cv
from numpy import sqrt

source_file = 'source-photos/noc.jpg'
#source_file = 'source-photos/-Hksevpf.jpeg'
img = cv.imread(source_file)
assert img is not None, "file could not be read, check with os.path.exists()"

img_gray = cv.imread(source_file, cv.IMREAD_GRAYSCALE)
assert img_gray is not None, "file could not be read, check with os.path.exists()"


for i in range(len(img)):
   for j in range(len(img[i])):
          for k in range(3):
            factor1 = (2 - img[i][j][k]/ 255)
            #Wcześniejszy najlepszy: factor1 = factor1 * factor1 * factor1 - factor1 * factor1 - factor1 + 2
            factor2 = img[i][j][k]/ 255
            factor2 = (255-img[i][j][k])/ 255 + factor2 * sqrt(factor2)
            factor1 = (factor1 * factor1 * factor1 - factor1 * factor1 - factor1 + 2) * (255 - img[i][j][k])/255 + img[i][j][k]/255*factor2 
            #factor2 = sqrt(factor2)
            
            #img[i][j][k] = 0.37*img[i][j][k] + 80
                
            img[i][j][k] = img[i][j][k] * factor1 #* factor2
            #img[i][j][k] = img[i][j][k] / factor2
            #if(img_gray.ravel()[i*len(img[i]) +  j]) < 100:
                #img[i][j][k] = img[i][j][k] * factor
            #img[i][j][k] = ((img[i][j][k] + 127)/255) * ((img[i][j][k] + 127)/255) * img[i][j][k]

'''
            if(img_gray.ravel()[i*len(img[i]) +  j]) > 127:
                img[i][j][k] = (img[i][j][k] - 127)*(img[i][j][k] - 127) + img[i][j][k]
            elif(img_gray.ravel()[i*len(img[i]) +  j]) > 127:
                img[i][j][k] = img[i][j][k] - (img[i][j][k] - 127)*(img[i][j][k] - 127)
                '''
    #       img[i][j][1] *= 0.5
    #       img[i][j][2] *= 0.5
    #   elif(img_gray.ravel()[i*len(img[i]) +  j]) < 50:
    #       img[i][j][0] *= 10
    #       img[i][j][1] *= 2
    #       img[i][j][2] *= 2

filename = 'test_proc.jpg'

# Using cv2.imwrite() method 
# Saving the image 
cv.imwrite(filename, img)