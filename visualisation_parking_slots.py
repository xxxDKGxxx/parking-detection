import sys
import cv2
import json

class Visualisation:
    def __init__(self, path):
        self.path_to_files = path
                # Czytanie wspolrzenych z pliku
        try:
            file = open("tmp_files/coords.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.parking_coordinates = json.load(file)
        file.close()

        try:
            file = open("tmp_files/empty.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.empty = json.load(file)
        file.close()

        image = cv2.imread(str(self.path_to_files[0]))

        for i in range(len(self.empty)):
            self.start = (self.parking_coordinates[i]['x1'],self.parking_coordinates[i]['y1'])
            self.end = (self.parking_coordinates[i]['x2'],self.parking_coordinates[i]['y2'])
            
            if(self.empty[str(i)] == False):
                cv2.rectangle(image, self.start, self.end, (0,0,255), 5)

            else:
                cv2.rectangle(image, self.start, self.end, (0,255,0), 5)
        # filename = 'results-photos/visualisation_parking_slots.jpg'
  
        # Using cv2.imwrite() method 
        # Saving the image 
        cv2.imwrite('results-photos/visualisation_parking_slots.jpg', image) 

if __name__ == "__main__":
    mod = Visualisation(sys.argv[1:])