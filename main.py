from get_frames import get_frames_from_url
from image_processing_main import Normalization
import sys
import cv2 as cv
from analyzing_parking_slots_main import my_model
from ultralytics import YOLO
from visualisation_parking_slots_main import Visualisation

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
    try:
        if sys.argv[1] == 'detection':
            try:
                detection = Detection(sys.argv[2])
            except:
                print("Nie podano linku lub jest on wadliwy")

        elif sys.argv[1] == 'selection':
            print("selection")

        else:
            print("Nie poprawny argument wywolania")

    except:
        print("Nie podano argumentu wywolania")
        print("Poprawna skladnia:")
        print("./main.py [detection/selection] link")
        
