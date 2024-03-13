from ultralytics import YOLO
import sys

class my_model:
    def __init__(self, path):
        # Ładowanie modelu
        self.path_to_files = path
        self.model = YOLO('models/yolov8x.pt')  # tutaj biorę gotowy najcięższy model,
                                                # bo nie zależy nam na czasie aż takbardzo

        self.results = self.model(self.path_to_files, conf=0.3)   # tutaj w nawiasach [] wpisujemy
                                                        # po przecinku pliku, które wrzucamy
        self.names = self.model.names

        # wpisz nazwy obiektów, które mają być zliczane
        self.list_of_object = ['car', 'truck', 'bus', 'bicycle', 'person', 'motorcycle']
        
        self.number_of_objects = {}

    def __input_spots(self):
        print("\nPodaj ile wszystkich miejsc jest na parkingu:")
        self.wszystkich_miejsc = input()
        self.wszystkich_miejsc = int(self.wszystkich_miejsc)

    def __output_console(self, result, i):
        print("Zliczone obiekty:\n", self.number_of_objects)
        # print("\nSuma zajętych miejsc:", self.zajete_miejsca)
        # print("Zatem wolnych jest miejsc:", self.wszystkich_miejsc - self.zajete_miejsca, "\n")
        result.save(filename=str('results-photos/result' + str(i + 1) +'.jpg'))  # tutaj należy podać, gdzie mają zostać zapisane pliki

    # cała zabawa z obrazkiem w petli for (dla jednego obrazka robi się raz)
    def process(self):       
        #zmienna i zeby mozna bylo kilka zdjec na raz
        i = 0

        for result in self.results:

            self.__input_spots() # Pobiera od użytkownika całkowitą ilość miejsc na parkingu

            self.boxes = result.boxes  # Tworzenie ramek wokół znalezionych elementów

            # rzeczy domyślne generalnie niech się dzieją, ale dla nas na razie nie istotne
            self.masks = result.masks  # Masks object for segmentation masks outputs
            self.keypoints = result.keypoints  # Keypoints object for pose outputs
            self.probs = result.probs  # Probs object for classification outputs
            

            # tutaj liczę wystąpienia (tworzę słownik i wartości to ilość wystąpień)
            # sorry koledzy, wiem, że z tego nic nie widać, ale działa i jak coś to pytajcie
            for object in self.list_of_object:
                self.number_of_objects[object] = self.results[i].boxes.cls.tolist().count(list(self.names)[list(self.names.values()).index(object)])

            self.zajete_miejsca = 0 #tutaj jakas funkcja zliczajaca, ale na razie jest nie potrzebna
            self.__output_console(result, i)

            #result.show()  # display to screen
            i+=1

if __name__ == "__main__":
    mod = my_model(sys.argv[1:])
    mod.process()
