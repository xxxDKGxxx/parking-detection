from ultralytics import YOLO
import sys, copy, json
# test dla Domina
<<<<<<< HEAD
#LubieracuszkiziemniaczaneifavoursdlaArka
=======
# rucham Ci kod
>>>>>>> bcf1f6fbc52aef7d0beeb3343b96493ce5e79000
class my_model:
    def __init__(self, path, i):
        # Ładowanie modelu
        self.path_to_files = path
        self.filename = self.path_to_files[self.path_to_files.rfind('/') + 1:self.path_to_files.rfind('.')]
        self.i = i
        # Tutaj biorę gotowy najcięższy model, bo nie zależy nam na czasie aż tak bardzo
        self.model_path = "yolov8l.pt"
        self.model = YOLO(self.model_path)

        # Ścieżka, którą czyta i pewność
        self.results = self.model(self.path_to_files, conf=0.3)
        self.names = self.model.names

        # wpisz nazwy obiektów, które mają być zliczane
        self.list_of_object = ['car'] #, 'truck', 'bus', 'bicycle', 'person', 'motorcycle']

        # nazwy obiektów na id
        self.list_of_object_ids = []
        for object in self.list_of_object:
            self.list_of_object_ids.append(list(self.names)[list(self.names.values()).index(object)])

        # Ilość obiektów danego typu
        self.number_of_objects = {}
        # Lista dictów ze współrzędnymi kolejnych obiektów 
        self.objects_coordinates = []

        # Czytanie wspolrzenych z pliku
        try:
            file = open("tmp_files/coords.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.parking_coordinates = json.load(file)
        file.close()

    # funkcje pomocnicze:
    def __input_spots(self):
        print("\nPodaj ile wszystkich miejsc jest na parkingu:")
        self.wszystkich_miejsc = input()
        self.wszystkich_miejsc = int(self.wszystkich_miejsc)
    
    def __sum(self):
        self.sum = 0
        for object in self.number_of_objects:
            self.sum = self.sum + self.number_of_objects[object]

    def __get_coords(self):
        coords = {} #zmienna pomocnicza do czytania kordów poszczególnych obiektów (lewy górny, prawy dolny)
        for i in range(len(self.boxes.xyxy)):
            if int(self.boxes.cls.tolist()[i]) in self.list_of_object_ids:
                coords['x1'] = (int(self.boxes.xyxy[i][0].item()))
                coords['y1'] = (int(self.boxes.xyxy[i][1].item()))
                coords['x2'] = (int(self.boxes.xyxy[i][2].item()))
                coords['y2'] = (int(self.boxes.xyxy[i][3].item()))
                self.objects_coordinates.append(copy.deepcopy(coords))

    def __colision_detection(self):
        # raz czy obiekty w miejscach parkingowych
        # dwa czy miejsca parkingowe w obiektach 
        # czy się przecinają krzyżowo
        # Przechowywanie zajetosci miejsc
        self.empty = {}
        for i in range(len(self.parking_coordinates)):
            self.empty[i] = True
        for i in range(len(self.parking_coordinates)):
            for j in range(len(self.objects_coordinates)):
                if ((self.objects_coordinates[j]['x1'] >= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x1'] <= int(self.parking_coordinates[i]['x2']) and
                    self.objects_coordinates[j]['y1'] >= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y1'] <= int(self.parking_coordinates[i]['y2'])) 
                    or
                    (self.objects_coordinates[j]['x2'] >= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x2'] <= int(self.parking_coordinates[i]['x2']) and
                    self.objects_coordinates[j]['y2'] >= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y2'] <= int(self.parking_coordinates[i]['y2']))
                    or
                    (self.objects_coordinates[j]['x1'] <= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x2'] >= int(self.parking_coordinates[i]['x1']) and
                    self.objects_coordinates[j]['y1'] <= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y2'] >= int(self.parking_coordinates[i]['y1']))
                    or
                    (self.objects_coordinates[j]['x1'] <= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x2'] >= int(self.parking_coordinates[i]['x1']) and
                    self.objects_coordinates[j]['y1'] <= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y2'] >= int(self.parking_coordinates[i]['y1']))
                    or
                    (self.objects_coordinates[j]['x1'] <= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x2'] >= int(self.parking_coordinates[i]['x2']) and
                    self.objects_coordinates[j]['y1'] >= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y2'] <= int(self.parking_coordinates[i]['y2']))
                    or
                    (self.objects_coordinates[j]['x1'] >= int(self.parking_coordinates[i]['x1']) and 
                    self.objects_coordinates[j]['x2'] >= int(self.parking_coordinates[i]['x2']) and
                    self.objects_coordinates[j]['y1'] <= int(self.parking_coordinates[i]['y1']) and 
                    self.objects_coordinates[j]['y2'] >= int(self.parking_coordinates[i]['y2']))
                    ):
                    self.empty[i] = False
                else:
                    if self.empty[i] == False:
                        pass
                    else:
                        self.empty[i] = True

    def __output(self, result, i):
        print("\n\nObrazek", self.i, "podsumowanie")
        print("Zliczone obiekty:\n", self.number_of_objects)
        print("Wykrytych obiektow:", self.sum)
        #print("Kordy obiektow na zdjeciu:", self.objects_coordinates)
        print("Wolne miejsca:", self.empty)
        result.save(filename=str('results-photos/' + self.filename  + '_result' +'.jpg'))  # tutaj należy podać, gdzie mają zostać zapisane pliki
        try:
            TABfile = open("tmp_files/empty.txt", 'w')
        except FileNotFoundError:
            TABfile = open("tmp_files/empty.txt", 'x')
        json.dump(self.empty, TABfile, indent=2)
        TABfile.close()

        try:
            RESfile = open("tmp_files/count.txt", 'a')
        except FileNotFoundError:
            RESfile = open("tmp_files/empty.txt", 'x')
        RESfile.write(str(self.i) + '. Image: ' + str(self.filename) + ' Number: ' + str(self.sum) + " <type: car> " + '\n')
        RESfile.close()
    # koniec fukncji pomocniczych

    # cała zabawa z obrazkiem w petli for (dla jednego obrazka robi się raz)
    def run(self):       
        #zmienna i zeby mozna bylo kilka zdjec na raz
        i = 0

        for result in self.results:

            # self.__input_spots() # Pobiera od użytkownika całkowitą ilość miejsc na parkingu

            self.boxes = result.boxes  # Tworzenie ramek wokół znalezionych elementów

            # tutaj liczę wystąpienia (tworzę słownik i wartości to ilość wystąpień)
            # sorry koledzy, wiem, że z tego nic nie widać, ale działa i jak coś to pytajcie
            for object in self.list_of_object:
                self.number_of_objects[object] = self.results[i].boxes.cls.tolist().count(list(self.names)[list(self.names.values()).index(object)])

            # Zlicza ilość znalezionych obiektów
            self.__sum()
            # Pobiera współrzędne w pixelach wykrytych obiektów
            self.__get_coords()
            # Wykrywanie zajętych miejsc
            self.__colision_detection()

            # Wyświetlanie na konsole i zapisywanie do pamięci wyników
            self.__output(result, i)

            # Ustawianie zmiennych pod nowe zdjęcie
            i+=1
            self.objects_coordinates.clear()


if __name__ == "__main__":
    i = 0
    try:
        RESfile = open("tmp_files/count.txt", 'w')
    except FileNotFoundError:
        RESfile = open("tmp_files/empty.txt", 'x')
    RESfile.write("Zliczanie: \n")
    RESfile.close()
    for image in sys.argv[1:]:
        i += 1
        mod = my_model(image, i)
        mod.run()
#koemntarz na samym dole
#KochamPTI
