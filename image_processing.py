import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
 
class Visualisation:
      def __init__(self, source_file):
            self.source_file = source_file
            self.img = cv.imread(source_file)
            assert self.img is not None, "file could not be read, check with os.path.exists()"

            self.img_gray = cv.imread(source_file, cv.IMREAD_GRAYSCALE)

      #Color and grayscale
      def run(self):

            color = ('b','g','r')

            # create a histogram color curves (RGB)
            for i,col in enumerate(color):
                  histr = cv.calcHist([self.img],[i],None,[256],[0,256])
                  plt.plot(histr,color = col)

                  # print info
                  '''
                  print(color[i])
                  for j in range(len(histr)):
                  print(j, int(histr[j][0]))
                  ''' 
                  
            # create a histogram bright curve
            plt.hist(self.img_gray.ravel(),256,[0,256], color = '#9f9f9f')
            # print window of histogram
            start_index = self.source_file[::-1].find('/')
            if start_index != -1:
                  plt.title(self.source_file[start_index:len(self.source_file)], fontsize = 25)
            else:
                  plt.title(self.source_file, fontsize = 25)
            plt.xlim([0,256])
            plt.xlabel("value", fontsize = 20)
            plt.ylabel("number", fontsize = 20)
            plt.grid('both')
            plt.show()

if __name__ == "__main__":
      #source_file = 'poprawione.jpg'
      #source_file = 'test_proc.jpg'
      #source_file = 'results-photos/result2.jpg'
      visualisation = Visualisation('test_proc.jpg')
      visualisation.run()