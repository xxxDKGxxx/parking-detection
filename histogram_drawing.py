import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt
import sys
 
class Hist:
      def __init__(self, source_file):
            self.source_file = source_file
            self.img = cv.imread(source_file)
            assert self.img is not None, "file could not be read, check with os.path.exists()"

            self.img_gray = cv.imread(source_file, cv.IMREAD_GRAYSCALE)

      #Color and grayscale
      def run(self):

            #color = ('b','g','r')

            # create a histogram color curves (RGB)
            '''
            for i,col in enumerate(color):
                  histr = cv.calcHist([self.img],[i],None,[256],[0,256])
                  plt.plot(histr,color = col)'''
                  
            # create a histogram bright curve
            plt.hist(self.img_gray.ravel(),256,[0,256], color = '#9f9f9f')
            # print window of histogram
            start_index = self.source_file[::-1].find('/')
            if start_index != -1:
                  title = self.source_file[len(self.source_file) - start_index:len(self.source_file)]
            else:
                  title = self.source_file
            plt.title(title, fontsize = 25)
            plt.xlim([0,256])
            plt.xlabel("jasność", fontsize = 15)
            plt.ylabel("liczba pikseli", fontsize = 15)
            plt.grid('both')
            plt.savefig('results-photos/histograms/' + title, bbox_inches = 'tight')
            plt.show()

if __name__ == "__main__":
      for image in sys.argv[1:]:
            histogram = Hist(image)
            histogram.run()