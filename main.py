from get_frames import get_frames_from_url
from image_processing_main import Normalization
from image_processing_main import SelectionResize
import sys
import cv2 as cv
from analyzing_parking_slots_main import my_model
from ultralytics import YOLO
from visualisation_parking_slots_main import Visualisation
from crop import ImageCropper
import os

IMG_SIZE = 1088


class Selection:
    def __init__(self, link):
        global IMG_SIZE
        self.img_path = link # 'tmp_files/image.jpg'
        #self.img = get_frames_from_url(link, 10, 1)
        #cv.imwrite(self.img_path, self.img[0])
        res = SelectionResize(self.img_path, size_of_image=IMG_SIZE)
        res.do()
        selection = ImageCropper()
        self.img_edit_path = 'tmp_files/' + self.img_path[self.img_path.rfind('/'):self.img_path.rfind('.')] + '_res.jpg'
        if os.path.isdir(self.img_edit_path):
            selection.set_directory(self.img_edit_path)
        elif os.path.isfile(self.img_edit_path):
            selection.set_file(self.img_edit_path)
        else:
            print(self.img_edit_path + ' is not a file or directory')
            sys.exit()
        #if len(sys.argv) > 2:
        #   cropper.set_ratio(float(sys.argv[2]))
        selection.run()
           


class Detection:
    def __init__(self, link: str) -> None:
        """
        Podaj ścieżkę do zdjęcia, które ma być analizowane
        """
        #while True:
        self.frame = get_frames_from_url(link, 10, 1)
        cv.imwrite('tmp_files/frame.jpg', self.frame[0])
        normalization = Normalization('tmp_files/frame.jpg')
        normalization.run()
        mod = my_model('tmp_files/frame_edit.jpg')
        mod.run()
        visualisation = Visualisation('tmp_files/frame.jpg')



if __name__ == "__main__":
    #try:
    if sys.argv[1] == 'detection':
        try:
            detection = Detection(sys.argv[2])
        except:
            print("Nie podano linku lub jest on wadliwy")

    elif sys.argv[1] == 'selection':
        select = Selection(sys.argv[2])
    else:
        print("Nie poprawny arugment wywolania")

<<<<<<< HEAD
    #except:
        #print("Nie podano arugentu wywoloania")
        #print("Poprawna skladnia:")
        #print("./main.py [detection/selection] link")
=======
        else:
            print("Nie poprawny argument wywolania")

    except:
        print("Nie podano argumentu wywolania")
        print("Poprawna skladnia:")
        print("./main.py [detection/selection] link")
>>>>>>> 6211a6ff3bfde042d8b8ee3959741896943ce26f
        
