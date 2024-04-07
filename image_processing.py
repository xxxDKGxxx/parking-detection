import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
 
#source_file = 'poprawione.jpg'
#source_file = 'test_proc.jpg'
#source_file = 'results-photos/result2.jpg'
#source_file = 'source-photos/or.jpeg'
source_file = 'source-photos/5.jpg'

#Color and grayscale
img = cv.imread(source_file)
assert img is not None, "file could not be read, check with os.path.exists()"

img_gray = cv.imread(source_file, cv.IMREAD_GRAYSCALE)
assert img_gray is not None, "file could not be read, check with os.path.exists()"

color = ('b','g','r')

# create a histogram color curves (RGB)
for i,col in enumerate(color):
      histr = cv.calcHist([img],[i],None,[256],[0,256])
      plt.plot(histr,color = col)

      # print info
      '''
      print(color[i])
      for j in range(len(histr)):
         print(j, int(histr[j][0]))
      ''' 
      plt.xlim([0,256])

# create a histogram bright curve
plt.hist(img_gray.ravel(),256,[0,256], color = '#9f9f9f')


# print window of histogram
plt.show()

'''
#GRAYSCALE
img2 = cv.imread('poprawione.jpg', cv.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"
plt.hist(img.ravel(),256,[0,256])
plt.show()
'''