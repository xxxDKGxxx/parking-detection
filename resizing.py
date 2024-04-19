from skimage import io, exposure
from skimage.transform import resize
import matplotlib as plt
from matplotlib import image
import sys, os
import copy
import errno

class Resize:
    def __init__(self, source_file = 'source-photos/org.jpeg', size_of_image = 1080, number = 0):
        self.source_file = source_file
        self.size_of_image = size_of_image
        self.number = number

    def run(self):

        # Read image
        resize_img = io.imread(self.source_file)

        # Resize
        resize_img = resize(resize_img, (self.size_of_image , self.size_of_image))

        # Save images
        index1 = self.source_file[::-1].find('/')
        if index1 == -1:
            index1 = len(self.source_file)
            
        index2 = self.source_file[::-1].find('.')

        plt.image.imsave('results-photos/resize/' + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + str(self.number) + '.jpg', resize_img)

if __name__ == "__main__":
    
    try:
        os.mkdir('results-photos')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    try:
        os.mkdir('results-photos/resize')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    for i in sys.argv[1:]:
        for j in range(10):
            equalise = Resize(i, (j+1)*100, j)
            equalise.run()