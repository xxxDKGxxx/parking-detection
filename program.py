from ultralytics import YOLO

# Ładowanie modelu
model = YOLO('models/yolov8x.pt')  # tutaj biorę gotowy najcięższy model,
                            #bo nie zależy nam na czasie aż takbardzo

results = model(['source-photos/3.png'])  # tutaj w nawiasach [] wpisujemy 
                                # po przecinku pliku, które wrzucamy

# cała zabawa z obrazkiem w petli for (dla jednego obrazka robi się raz)
for result in results:
    print("Podaj ile wszystkich miejsc jest na parkingu: ")
    wszystkich_miejsc = input()
    wszystkich_miejsc = int(wszystkich_miejsc)
    boxes = result.boxes  # Tworzenie ramek wokół znalezionych elementów

    # rzeczy domyślne generalnie niech się dzieją, ale dla nas na razie nie istotne
    masks = result.masks  # Masks object for segmentation masks outputs
    keypoints = result.keypoints  # Keypoints object for pose outputs
    probs = result.probs  # Probs object for classification outputs

    
    names = model.names # pobieram wszystkie możliwe przedmioty do rozpoznawania
    car_id = list(names)[list(names.values()).index('car')] # zapisuje sobie id samochodu
    truck_id = list(names)[list(names.values()).index('truck')] # zapisuje sobie id ciężarówki
    bus_id = list(names)[list(names.values()).index('bus')] # zapisuje sobie id busa
    bicycle_id = list(names)[list(names.values()).index('bicycle')] # zapisuje sobie id busa
    person_id = list(names)[list(names.values()).index('person')] # zapisuje sobie id busa
    motorcycle_id = list(names)[list(names.values()).index('motorcycle')] # zapisuje sobie id busa
    
    # tutaj liczę wystąpienia
    ilosc_samochodow = results[0].boxes.cls.tolist().count(car_id)
    ilosc_ciezarowek = results[0].boxes.cls.tolist().count(truck_id)
    ilosc_autobusow = results[0].boxes.cls.tolist().count(bus_id)
    ilosc_rowerow = results[0].boxes.cls.tolist().count(bicycle_id)
    ilosc_osob = results[0].boxes.cls.tolist().count(person_id)
    ilosc_motorow = results[0].boxes.cls.tolist().count(motorcycle_id)
    zajete_miejsca = ilosc_samochodow + ilosc_ciezarowek + ilosc_autobusow + ilosc_rowerow + ilosc_osob + ilosc_motorow

    #print("\nPoliczylem ", ilosc_samochodow, "samochodow ", ilosc_autobusow ," autobusów, a ciezarowek:", ilosc_ciezarowek, "\n")
    #result.show()  # display to screen
    print("Suma zajętych miejsc:", zajete_miejsca, "\n")
    print("Zatem wolnych jest miejsc:", wszystkich_miejsc - zajete_miejsca, "\n")
    result.save(filename='results-photos/result.jpg')  # tutaj należy podać, gdzie mają zostać zapisane pliki
