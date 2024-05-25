# Nasze skrypty
from image_processing_main import Normalization
from image_processing_main import SelectionResize
from analyzing_parking_slots_main import my_model
from visualisation_parking_slots_main import Visualisation
from youtube_get import YouTube
from crop import ImageCropper

# Zewnętrzne pliki
from get_frames import get_frames_from_url
from ultralytics import YOLO
import cv2 as cv
import sys
import os
import errno
import json


IMG_SIZE = 1088


class Selection:
    def __init__(self, link: str) -> None:
        global IMG_SIZE
        if os.path.isfile(link):
            self.img_path = link # 'tmp_files/image.jpg'
            #self.img = get_frames_from_url(link, 10, 1)
            #cv.imwrite(self.img_path, self.img[0])
        else:
            try:
                self.img_path = 'tmp_files/frame.jpg'
                if link.find("youtu") > 0:
                    take_frame = YouTube(link)
                    take_frame.run()
                else:
                    self.img = get_frames_from_url(link, 10, 1)
                    cv.imwrite(self.img_path, self.img[0])
            except:
                print("Błąd linku: ", link)
                sys.exit()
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
        self.n = 3
        self.i = -1

        # Init empty history
        self.empty_history = {}
        try:
            file = open("tmp_files/coords.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.parking_coordinates = json.load(file)
        file.close()
        for x in self.parking_coordinates:
            self.empty_history.update({x["id"]: [True for i in range(self.n)]})
        try:
            if os.path.isfile(link):
                print("--- Rozpoczeta analiza zdjecia ---")
                print("\n\n---------------------------------------------")
                print("Zdjecie " + link + " zostalo pobrane")
                normalization = Normalization(link)
                normalization.run()
                print("\nNormalizacja wykonana")
                mod = my_model('tmp_files/frame' + '_edit.jpg')
                mod.run()
                visualisation = Visualisation(link, IMG_SIZE, str(self.i % 10))
                print("\nAnaliza zdjecia" + " " + link + " " +  "wyeksportowana do 'tmp_files/frame.jpg'")
                print("---------------------------------------------")

            else:
                if link.find("youtu") > 0:
                    yt = YouTube(link)
                print("--- Rozpoczeta analiza nagrania ---")
                while True:
                    self.i += 1
                    print("\n\n---------------------------------------------")
                    if link.find("youtu") > 0:
                        yt.run()
                    else:
                        self.frame = get_frames_from_url(link, 10, 1)
                        cv.imwrite('tmp_files/frame.jpg', self.frame[0])
                    print("Klatka", self.i, "zostala pobrana")
                    normalization = Normalization('tmp_files/frame.jpg')
                    normalization.run()
                    print("\nNormalizacja wykonana")
                    mod = my_model('tmp_files/frame_edit.jpg')
                    mod.run()
                    # Autor: Dominik Zieliński
                    # Funkcja analizująca n ostanich klatek
                    empty_current = mod.get_empty()
                    print(empty_current)
                    for key in empty_current:
                        self.empty_history[key].append(empty_current[key])
                        self.empty_history[key].pop(0)
                    print(self.empty_history)
                    try:
                        TABfile = open("tmp_files/empty.txt", 'w')
                    except FileNotFoundError:
                        TABfile = open("tmp_files/empty.txt", 'x')
                    new_empty = {}
                    for key in self.empty_history:
                        logic = self.empty_history[key][self.n-1]
                        for state in self.empty_history[key]:
                            if state == logic:
                                continue
                            else:
                                logic = not(logic)
                                break
                        new_empty.update({key: logic})
                    print(new_empty)
                    json.dump(new_empty, TABfile, indent=2)
                    TABfile.close()
                    # try:
                    #     TABfile2 = open("strona_internetowa/kod_strony/data/is_free.json", 'w')
                    # except FileNotFoundError:
                    #     TABfile2 = open("strona_internetowa/kod_strony/data/is_free.json", 'x')         
                    # json.dump(new_empty, TABfile2, indent=2)
                    # TABfile2.close()

                    visualisation = Visualisation('tmp_files/frame.jpg', IMG_SIZE, str(self.i % 10))
                    print("\nAnaliza klatki", self.i, "wyeksportowana do 'tmp_files/frame.jpg'")
                    print("---------------------------------------------")
        except:
           print("\n\n--------------------------------------")
           print("Cos poszlo nie tak, analiza zakonczona")
           print("--------------------------------------")


if __name__ == "__main__":
    """
    Poprawne wywołanie:
    python3 ./main.py [detection/selection] link
    detection/selection - dwa mody: wykrywanie lub ustawianie
    link - link URL do nagrania na żywo
    """
    print("--------------------------------------------------------------------------")
    print("Tworzenie lokalnych folderow niezbednych do poprawnego dzialania programu:")
    try:
        os.mkdir('tmp_files')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass
    print("* tmp_files - przygotowany")

    try:
            os.mkdir('tmp_files/frames')
    except OSError as exc:
        if exc.errno != errno.EEXIST:
            raise
        pass
    print("* tmp_files/frames - przygotowany")
    print("--------------------------------------------------------------------------")
    try:
        if sys.argv[1] == 'detection':
            try:
                detection = Detection(sys.argv[2])
            except:
                print("Nie podano linku lub jest on wadliwy")

        elif sys.argv[1] == 'selection':
            select = Selection(sys.argv[2])

        else:
            print("Nie poprawny argument wywolania")

    except:
        print("Nie podano argumentu wywolania")
        print("Poprawna skladnia:")
        print("./main.py [detection/selection] link")
        
