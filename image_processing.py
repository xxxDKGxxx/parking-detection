import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
 
#Color and grayscale
img = cv.imread('poprawione.jpg')
img_gray = cv.imread('poprawione.jpg', cv.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"
color = ('b','g','r')
for i,col in enumerate(color):
 histr = cv.calcHist([img],[i],None,[256],[0,256])
 plt.plot(histr,color = col)
 print(color[i])
 for j in range(len(histr)):
    print(j, int(histr[j][0]))
 plt.xlim([0,256])

plt.hist(img_gray.ravel(),256,[0,256], color = '#9f9f9f')
plt.show()

'''
#GRAYSCALE
img2 = cv.imread('poprawione.jpg', cv.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"
plt.hist(img.ravel(),256,[0,256])
plt.show()
'''