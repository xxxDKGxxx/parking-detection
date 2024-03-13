from ultralytics import YOLO
import sys

class my_model:
    def __init__(self, pliki):
        # Ładowanie modelu
        self.pliki = pliki
        self.model = YOLO('models/yolov8x.pt')  # tutaj biorę gotowy najcięższy model,
                                    #bo nie zależy nam na czasie aż takbardzo

        self.results = self.model(self.pliki)  # tutaj w nawiasach [] wpisujemy
                                        # po przecinku pliku, które wrzucamy

        # cała zabawa z obrazkiem w petli for (dla jednego obrazka robi się raz)
    def process(self):
        #zmienna i zeby mozna bylo kilka zdjec na raz
        i = 0
        for result in self.results:
            print("\nPodaj ile wszystkich miejsc jest na parkingu:")
            self.wszystkich_miejsc = input()
            self.wszystkich_miejsc = int(self.wszystkich_miejsc)
            self.boxes = result.boxes  # Tworzenie ramek wokół znalezionych elementów

            # rzeczy domyślne generalnie niech się dzieją, ale dla nas na razie nie istotne
            self.masks = result.masks  # Masks object for segmentation masks outputs
            self.keypoints = result.keypoints  # Keypoints object for pose outputs
            self.probs = result.probs  # Probs object for classification outputs


            names = self.model.names # pobieram wszystkie możliwe przedmioty do rozpoznawania
            car_id = list(names)[list(names.values()).index('car')] # zapisuje sobie id samochodu
            truck_id = list(names)[list(names.values()).index('truck')] # zapisuje sobie id ciężarówki
            bus_id = list(names)[list(names.values()).index('bus')] # zapisuje sobie id busa
            bicycle_id = list(names)[list(names.values()).index('bicycle')] # zapisuje sobie id busa
            person_id = list(names)[list(names.values()).index('person')] # zapisuje sobie id busa
            motorcycle_id = list(names)[list(names.values()).index('motorcycle')] # zapisuje sobie id busa

            # tutaj liczę wystąpienia
            ilosc_samochodow = self.results[i].boxes.cls.tolist().count(car_id)
            ilosc_ciezarowek = self.results[i].boxes.cls.tolist().count(truck_id)
            ilosc_autobusow = self.results[i].boxes.cls.tolist().count(bus_id)
            ilosc_rowerow = self.results[i].boxes.cls.tolist().count(bicycle_id)
            ilosc_osob = self.results[i].boxes.cls.tolist().count(person_id)
            ilosc_motorow = self.results[i].boxes.cls.tolist().count(motorcycle_id)
            self.zajete_miejsca = ilosc_samochodow + ilosc_ciezarowek + ilosc_autobusow + ilosc_rowerow + ilosc_motorow
            mod.__output_console(result, i)
            #print("\nPoliczylem ", ilosc_samochodow, "samochodow ", ilosc_autobusow ," autobusów, a ciezarowek:", ilosc_ciezarowek, "\n")
            #result.show()  # display to screen
            i+=1

    def __output_console(self, result, i):
        print("Suma zajętych miejsc:", self.zajete_miejsca)
        print("Zatem wolnych jest miejsc:", self.wszystkich_miejsc - self.zajete_miejsca, "\n")
        result.save(filename=str('results-photos/result' + str(i) +'.jpg'))  # tutaj należy podać, gdzie mają zostać zapisane pliki

if __name__ == "__main__":
    mod = my_model(sys.argv[1:])
    mod.process()