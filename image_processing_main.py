from skimage import io, exposure
from skimage.transform import resize
from skimage.color import rgb2gray
import matplotlib as plt
from matplotlib import image
import sys, os
import copy
import errno

class Normalization:
    def __init__(self, source_file: str, size_of_image: int = 1080) -> None:
        """
        Podaj ścieżkę do zdjęcia i rozmiar do jakiego ma zostać skonwertowane
        """
        self.source_file = source_file
        self.size_of_image = size_of_image

    def run(self):
        """
        Przeprowadza normalizację zdjęcia podanego jako argument
        przy inicjalizacji obiektu, zapisuje w tmp_files
        """
        # Read image
        img = io.imread(self.source_file)

        # Resize
        img = resize(img, (self.size_of_image , self.size_of_image))

        # Convert to grayscale
        grayscale_equalize_hist = rgb2gray(img)

        # Equalization
        grayscale_equalize_hist[:, :] = exposure.equalize_hist(grayscale_equalize_hist[:, :], nbins=256)

        # Save images
        # Start index
        index1 = self.source_file[::-1].find('/')
        if index1 == -1:
            index1 = len(self.source_file)
        # End index
        index2 = self.source_file[::-1].find('.')
        # Save
        plt.image.imsave('tmp_files/' + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '_edit.jpg', grayscale_equalize_hist, cmap='gray')


class SelectionResize:
    def __init__(self, source_file, output = './tmp_files/', size_of_image = 1088):

        #image read
        self.size_of_image = size_of_image
        self.source_file = source_file
        self.output = output
        self.img = io.imread(self.source_file)
    def do(self):
        #image resize
        self.img = resize(self.img, (self.size_of_image, self.size_of_image))
        
        #image save to output var
        index1 = self.source_file[::-1].find('/')
        if index1 == -1:
            index1 = len(self.source_file)

        index2 = self.source_file[::-1].find('.')

        plt.image.imsave(self.output + self.source_file[len(self.source_file)-index1:len(self.source_file)-index2-1] + '_res.jpg', self.img)
      
