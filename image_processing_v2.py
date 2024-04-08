from skimage import io, exposure
from skimage.transform import resize
from skimage.color import rgb2gray
import matplotlib as plt
from matplotlib import image
#import copy

class Normalization:
    def __init__(self, source_file = 'source-photos/org.jpeg', output = './', size_of_image = 1080):
        self.source_file = source_file
        self.size_of_image = size_of_image
        self.output = output

    def run(self):

        # Read image
        img = io.imread(self.source_file)

        # Resize
        img = resize(img, (self.size_of_image , self.size_of_image))

        # Prepare for colors
        '''
        img_equalize_hist = copy.deepcopy(img)
        img_equalize_adapthist = copy.deepcopy(img)
        '''

        # Convert to grayscale

        grayscale_equalize_hist = rgb2gray(img)
        grayscale_equalize_adapthist = rgb2gray(img)

        # Equalizations
        grayscale_equalize_hist[:, :] = exposure.equalize_hist(grayscale_equalize_hist[:, :], nbins=256)
        grayscale_equalize_adapthist[:, :] = exposure.equalize_adapthist(grayscale_equalize_adapthist[:, :], nbins=256)

        '''
        for channel in range(img_equalize_hist.shape[2]):
            img_equalize_hist[:, :, channel] = exposure.equalize_hist(img_equalize_hist[:, :, channel])

        for channel in range(img_equalize_adapthist.shape[2]):
            img_equalize_adapthist[:, :, channel] = exposure.equalize_hist(img_equalize_adapthist[:, :, channel])
        '''
        # Save images
        index1 = self.source_file[::-1].find('/')
        if index1 == -1:
            index1 = len(self.source_file)
            
        index2 = self.source_file[::-1].find('.')

        plt.image.imsave(self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '_equalize_hist.png', grayscale_equalize_hist, cmap='gray')
        plt.image.imsave(self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '_equalize_adapthist.png', grayscale_equalize_adapthist, cmap='gray')

        #plt.image.imsave('equalize_hist_color.png', img_equalize_hist)
        #plt.image.imsave('equalize_adapthist_color.png', img_equalize_adapthist)

if __name__ == "__main__":
    equalise = Normalization()
    equalise.run()