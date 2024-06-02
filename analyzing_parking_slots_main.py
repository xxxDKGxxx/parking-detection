from ultralytics import YOLO
import sys, copy, json
from numpy import sqrt



const_num_of_frames = 3

class my_model:
    def __init__(self, path: str, i: int = 1) -> None:
        """
        Podaj ścieżkę do pliku
        """
        # Inicjowanie zmiennych
        global const_num_of_frames
        self.n = const_num_of_frames
        self.path_to_files = path
        self.filename = self.path_to_files[self.path_to_files.rfind('/') + 1:self.path_to_files.rfind('.')]
        self.i = i
        # Ładowanie modelu
        # Tutaj biorę gotowy najcięższy model, bo nie zależy nam na czasie aż tak bardzo
        self.model_path = "models/model_rap4.pt"
        self.model = YOLO(self.model_path)

        # Ścieżka, którą czyta i pewność
        self.results = self.model(self.path_to_files, conf=0.3)
        self.names = self.model.names

        # wpisz nazwy obiektów, które mają być zliczane
        self.list_of_object = ['car']

        # nazwy obiektów na id
        self.list_of_object_ids = []
        for object in self.list_of_object:
            self.list_of_object_ids.append(list(self.names)[list(self.names.values()).index(object)])

        # Ilość obiektów danego typu
        self.number_of_objects = {}

        # Lista dictów ze współrzędnymi kolejnych obiektów 
        self.objects_coordinates = []

        # Czytanie współrzędnych z pliku
        try:
            file = open("tmp_files/coords.txt", "r")
        except FileNotFoundError:
            print("Nie istnieje plik z definicją pól parkingowych!")
            quit()
        self.parking_coordinates = json.load(file)
        file.close()

    # Funkcje pomocnicze:
    def __input_spots(self) -> None:
        print("\nPodaj ile wszystkich miejsc jest na parkingu:")
        self.wszystkich_miejsc = input()
        self.wszystkich_miejsc = int(self.wszystkich_miejsc)
    
    def __sum(self) -> None:
        self.sum = 0
        for object in self.number_of_objects:
            self.sum = self.sum + self.number_of_objects[object]
    def get_empty(self):
        return self.empty
    def get_parking_coordinates(self):
        return self.parking_coordinates
    def __get_coords(self) -> None:
        """
        Funkcja zwracająca kordy do objects_coordinates
        lista dictów z kordami x1, y1, x2, y2
        """

        # Zmienna pomocnicza do czytania kordów poszczególnych      
        # obiektów (lewy górny, prawy dolny)
        coords = {} 

        for i in range(len(self.boxes.xyxy)):
            if int(self.boxes.cls.tolist()[i]) in self.list_of_object_ids:
                coords['x1'] = (int(self.boxes.xyxy[i][0].item()))
                coords['y1'] = (int(self.boxes.xyxy[i][1].item()))
                coords['x2'] = (int(self.boxes.xyxy[i][2].item()))
                coords['y2'] = (int(self.boxes.xyxy[i][3].item()))
                self.objects_coordinates.append(copy.deepcopy(coords))

    def __collision_detection(self) -> None:
        """
        Wyznaczanie środków miejsca parkingowe i obiektu, a następnie
        sprawdzenie czy okręgi o promieniach połowa krótszego boku
        się przecinają lub zawierają - jeśli tak to miejsce jest zajęte
        """
        # Przygotowanie środków i promieni miejsc parkingowych
        self.parking = list(dict())
        for i in range(len(self.parking_coordinates)):
            srodek_miejsca_x = 0.5 * (self.parking_coordinates[i]['x2'] + self.parking_coordinates[i]['x1'])
            srodek_miejsca_y = 0.5 * (self.parking_coordinates[i]['y2'] + self.parking_coordinates[i]['y1'])
        
            # Wyznaczanie promienia parkingu - połowa długości krótszego boku
            if (self.parking_coordinates[i]['x2'] - self.parking_coordinates[i]['x1']) < (self.parking_coordinates[i]['y2'] - self.parking_coordinates[i]['y1']):
                parking_r = 0.5 * (self.parking_coordinates[i]['x2'] - self.parking_coordinates[i]['x1'])
            else: 
                parking_r = 0.5 * (self.parking_coordinates[i]['y2'] - self.parking_coordinates[i]['y1'])
            
            dictionary = {}
            dictionary['r'] = parking_r
            dictionary['x'] = srodek_miejsca_x
            dictionary['y'] = srodek_miejsca_y
            self.parking.append(copy.deepcopy(dictionary))

        # Przygotowanie środków i promieni samochodów
        self.objects = list(dict())
        for j in range(len(self.objects_coordinates)):
            # Wyznaczanie środka obiektu i miejsca parkingowego
            srodek_obiektu_x = 0.5 * (self.objects_coordinates[j]['x2'] + self.objects_coordinates[j]['x1'])  
            srodek_obiektu_y = 0.5 * (self.objects_coordinates[j]['y2'] + self.objects_coordinates[j]['y1'])
                          
            # Wyznaczanie promienia obiektu - połowa długości krótszego boku
            if (self.objects_coordinates[j]['x2'] - self.objects_coordinates[j]['x1']) < (self.objects_coordinates[j]['y2'] - self.objects_coordinates[j]['y1']):
                obiekt_r = 0.5 * (self.objects_coordinates[j]['x2'] - self.objects_coordinates[j]['x1'])
            else:
                obiekt_r = 0.5 * (self.objects_coordinates[j]['y2'] - self.objects_coordinates[j]['y1'])
            
            dictionary = {}
            dictionary['r'] = obiekt_r
            dictionary['x'] = srodek_obiektu_x
            dictionary['y'] = srodek_obiektu_y
            self.objects.append(copy.deepcopy(dictionary))

        # Przygotowanie listy wynikowej - puste/zajęte
        self.empty = {}
        for i in range(len(self.parking_coordinates)):
            self.empty[i] = True

        # Detekcja        
        for i in range(len(self.parking_coordinates)):
            for j in range(len(self.objects_coordinates)):
                if self.empty[i] == False:
                        pass
                else:     
                    distance = sqrt((self.objects[j]['x']-self.parking[i]['x'])**2 + (self.objects[j]['y']-self.parking[i]['y'])**2)
                    
                    if (distance < (self.objects[j]['r'] + self.parking[i]['r'])):
                        self.empty[i] = False
                    else:
                        self.empty[i] = True

    def __output(self, result, i):
        # print("\n\nObrazek", self.i, "podsumowanie")
        print("\n--- Wyniki anazliy modelu ---")
        print("Zliczone obiekty:\n", self.number_of_objects)
        print("Wykrytych obiektow:", self.sum)
        #print("Kordy obiektow na zdjeciu:", self.objects_coordinates)
        print("Wolne miejsca:", self.empty)
        count = 0
        for park in self.empty:
            if self.empty[park] == True:
                count += 1
        print("Liczba wolnych miejsc:", count)
        print("-----------------------------")
        #print("Wspolrzedne: ", self.objects_coordinates)
        result.save(filename=str('tmp_files/' + self.filename  + '_detection' +'.jpg'))  # tutaj należy podać, gdzie mają zostać zapisane pliki
        # Zapisanie wolnych miejsc do pliku "tmp_files/empty.txt"
        # try:
        #    TABfile = open("tmp_files/empty.txt", 'w')
        # except FileNotFoundError:
        #    TABfile = open("tmp_files/empty.txt", 'x')
        # json.dump(self.empty, TABfile, indent=2)
        # TABfile.close()
    # koniec funkcji pomocniczych

    # cała zabawa z obrazkiem w petli for (dla jednego obrazka robi się raz)
    def run(self):       
        #zmienna i zeby mozna było kilka zdjec na raz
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
            self.__collision_detection()

            # Wyświetlanie na konsole i zapisywanie do pamięci wyników
            self.__output(result, i)

            # Ustawianie zmiennych pod nowe zdjęcie
            i+=1
            self.objects_coordinates.clear()

