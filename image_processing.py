from skimage import io, exposure
from skimage.transform import resize
from skimage.color import rgb2gray
import matplotlib as plt
from matplotlib import image
import sys, os
import copy
import errno

class Normalization:
    def __init__(self, source_file = 'source-photos/org.jpeg', output = './', size_of_image = 1080, sub = 'average.jpg'):
        self.source_file = source_file
        self.size_of_image = size_of_image
        self.output = output
        self.sub = sub

    def run(self):

        # Read image
        img = io.imread(self.source_file)
        # Zmodyfikować dla zdjęć nocnych
        #img_sub = io.imread(self.sub)

        # Resize
        img = resize(img, (self.size_of_image , self.size_of_image))
        #img_sub = resize(img_sub, (self.size_of_image , self.size_of_image))

        # Convert to grayscale
        grayscale_equalize_hist = rgb2gray(img)
        grayscale_equalize_adapthist = rgb2gray(img)

        #grayscale_equalize_hist_sub = rgb2gray(img_sub)
        #grayscale_equalize_adapthist_sub = rgb2gray(img_sub)

        # Equalizations
        grayscale_equalize_hist[:, :] = exposure.equalize_hist(grayscale_equalize_hist[:, :], nbins=256)
        grayscale_equalize_adapthist[:, :] = exposure.equalize_adapthist(grayscale_equalize_adapthist[:, :], nbins=256)
        #grayscale_equalize_hist_sub[:, :] = exposure.equalize_hist(grayscale_equalize_hist_sub[:, :], nbins=256)
        #grayscale_equalize_adapthist_sub[:, :] = exposure.equalize_adapthist(grayscale_equalize_adapthist_sub[:, :], nbins=256)

        #grayscale_sub = copy.deepcopy(grayscale_equalize_adapthist)
        #grayscale_sub_equalize_hist = copy.deepcopy(grayscale_equalize_hist)

        # Sub_equalize_adapthist
        #for i in range(len(grayscale_sub)):
         #   for j in range(len(grayscale_sub[0])):
         #       grayscale_sub[i][j] = abs(grayscale_sub[i][j] - grayscale_equalize_adapthist_sub[i][j])

        # Sub_equalize_hist
        # for i in range(len(grayscale_sub_equalize_hist)):
        #     for j in range(len(grayscale_sub_equalize_hist[0])):
        #         grayscale_sub_equalize_hist[i][j] = abs(grayscale_sub_equalize_hist[i][j] - grayscale_equalize_hist_sub[i][j])

        # Save images
        index1 = self.source_file[::-1].find('/')
        if index1 == -1:
            index1 = len(self.source_file)
            
        index2 = self.source_file[::-1].find('.')

        plt.image.imsave('results-photos/equalize_hist/' + self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '.jpg', grayscale_equalize_hist, cmap='gray')
        plt.image.imsave('results-photos/equalize_adapthist/' + self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '.jpg', grayscale_equalize_adapthist, cmap='gray')
        # plt.image.imsave('results-photos/sub_equalize_hist/' + self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '.jpg', grayscale_sub_equalize_hist, cmap='gray')
        # plt.image.imsave('results-photos/sub_equalize_adapthist/' + self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '.jpg', grayscale_sub, cmap='gray')

if __name__ == "__main__":
    
    try:
        os.mkdir('results-photos')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    try:
        os.mkdir('results-photos/equalize_hist')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    try:
        os.mkdir('results-photos/equalize_adapthist')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    try:
        os.mkdir('results-photos/sub_equalize_hist')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    try:
        os.mkdir('results-photos/sub_equalize_adapthist')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass

    for i in sys.argv[1:]:
        equalise = Normalization(i, size_of_image = 900)
        equalise.run()
