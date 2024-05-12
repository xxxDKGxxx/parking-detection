import sys
import cv2
import json

class Visualisation:
    def __init__(self, path: str) -> None:
        self.path_to_files = path

        # Czytanie współrzędnych z pliku
        try:
            file = open("tmp_files/coords.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.parking_coordinates = json.load(file)
        file.close()

        # Otwieranie pliku z orzekanie [pusty/zajęty]
        try:
            file = open("tmp_files/empty.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.empty = json.load(file)
        file.close()

        # Otwieranie zdjęcia, na którym zaznaczane będą prostokąty
        image = cv2.imread(self.path_to_files)

        for i in range(len(self.empty)):
            # Tu będzie trzeba zrobić skalowanie wewnątrz int
            self.start = (int(self.parking_coordinates[i]['x1']), int(self.parking_coordinates[i]['y1']))
            self.end = (int(self.parking_coordinates[i]['x2']), int(self.parking_coordinates[i]['y2']))

            if(self.empty[str(i)] == False):
                cv2.rectangle(image, self.start, self.end, (0,0,255), 5)

            else:
                cv2.rectangle(image, self.start, self.end, (0,255,0), 5)

        # Saving the image 
        cv2.imwrite('tmp_files/vis.jpg', image)