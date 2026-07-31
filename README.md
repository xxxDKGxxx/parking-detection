# 🅿️ Parking Spot Detection & Real-Time Monitoring System

System do automatycznej detekcji wolnych i zajętych miejsc parkingowych w czasie rzeczywistym z wykorzystaniem modeli wizji komputerowej **YOLOv8**, biblioteki **OpenCV** oraz interaktywnego panelu WWW.

---

## 🚀 Główne Funkcje

* **Interaktywne Wyznaczanie Miejsc Parkingowych (GUI):** Wygodny interfejs Tkinter pozwalający użytkownikowi na ręczne zaznaczenie obszarów miejsc parkingowych (z obsługą miejsc zwykłych oraz dla niepełnosprawnych).
* **Detekcja w Czasie Rzeczywistym:** Analiza zdjęć, nagrań wideo oraz strumieni na żywo (np. transmisji z serwisów YouTube).
* **Wykrywanie Pojazdów YOLOv8:** Użycie zaawansowanego modelu głębokiego uczenia (`models/model_rap4.pt`) zoptymalizowanego pod kątem rozpoznawania samochodów.
* **Filtracja Czasowa (Temporal Smoothing):** Analiza historii z ostatnich $N$ klatek eliminująca migotanie stanu miejsca i fałszywe detekcje.
* **Wizualizacja Na Żywo:** Generowanie obrazów wyjściowych z nałożonymi ramkami (zielone = wolne miejsce, czerwone = zajęte).
* **Panel WWW (Web Dashboard):** Strona internetowa wyświetlająca aktualny stan wolnych miejsc na podstawie dynamicznie aktualizowanego pliku JSON.

---

## 🏗️ Architektura Systemu

System składa się z dwóch głównych faz działania: **Konfiguracji (Selection)** oraz **Detekcji (Detection)**.

### 1. Faza Konfiguracji Miejsc (Selection)

```mermaid
flowchart TD
    A[Uruchomienie main.py selection URL/Plik] --> B[Pobranie / Przeskalowanie Klatki]
    B --> C[Otwarcie Interfejsu GUI Tkinter]
    C --> D[Użytkownik Zaznacza Prostokąty Miejsc]
    D --> E[Zapis Koordynatów do coords.txt]
```

### 2. Faza Detekcji i Monitorowania (Detection)

```mermaid
flowchart TD
    A[Uruchomienie main.py detection URL/Plik] --> B[Wczytanie coords.txt & Modelu YOLOv8]
    B --> C[Pobranie Klatki Wideo / YouTube]
    C --> D[Normalizacja i Resizing Obrazu]
    D --> E[Inferencja Modelu YOLOv8]
    E --> F[Wyznaczenie Nakładania Pojazdów na Miejsca]
    F --> G[Buforowanie Czasowe - N ostatnich klatek]
    G --> H[Zapis Stanu Miejsc do is_free.json]
    G --> I[Wygenerowanie Obrazu z Nałożoną Wizualizacją]
    H --> J[Aktualizacja Panelu WWW]
```

---

## 📁 Struktura Projektu

```text
parking_detection/
├── main.py                             # Główny skrypt uruchomieniowy (tryby detection / selection)
├── crop.py                             # Interaktywny moduł GUI (Tkinter) do zaznaczania miejsc
├── analyzing_parking_slots_main.py     # Klasa detekcji YOLO i obliczania zajętości miejsc
├── image_processing_main.py            # Moduł normalizacji i przygotowania obrazów
├── visualisation_parking_slots_main.py # Rysowanie ramek i informacji o miejscach na obrazie
├── get_frames.py                       # Pobieranie klatek ze strumieni i nagrań
├── youtube_get.py                      # Pobieranie klatek z transmisji YouTube
├── resizing.py                         # Skalowanie obrazów wejściowych
├── histogram_drawing.py                # Narzędzia pomocnicze analizy histogramu
├── train_model.py                      # Skrypt do trenowania własnego modelu YOLOv8
├── coords.txt                          # Plik ze współrzędnymi wyznaczonych miejsc (JSON)
├── models/                             # Katalog z plikami modeli (.pt)
│   └── model_rap4.pt                   # Wytrenowany model YOLOv8
├── strona_internetowa/                 # Kod źródłowy panelu WWW
│   └── kod_strony/
│       ├── main.html                   # Główny widok dashboardu
│       ├── style.css                   # Style interfejsu
│       └── data/
│           └── is_free.json            # Dynamiczny plik ze stanem miejsc (true/false)
└── tmp_files/                          # Pliki tymczasowe generowane podczas pracy
```

---

## 💻 Wymagania i Instalacja

### 1. Wymagania Systemowe
* Python 3.8 lub nowszy
* System operacyjny Linux / macOS / Windows
* Biblioteka Tkinter (do obsługi interfejsu graficznego zaznaczania miejsc)

### 2. Instalacja Zależności

Zaleca się użycie wirtualnego środowiska Python:

```bash
# Klonowanie repozytorium
git clone https://github.com/Matuker/parking_detection.git
cd parking_detection

# (Opcjonalnie) Tworzenie i aktywacja virtualenv
python3 -m venv venv
source venv/bin/activate  # Dla Linux/macOS
# venv\Scripts\activate   # Dla Windows

# Instalacja pakietów Python
pip install ultralytics opencv-python pillow yt-dlp numpy
```

*(W systemie Ubuntu/Debian może być wymagana instalacja pakietu `python3-tk`: `sudo apt install python3-tk`)*

---

## 📖 Instrukcja Użycia

Program uruchamiany jest z poziomu wiersza poleceń poprzez plik [`main.py`](file:///mnt/GAMMIX/Code%20Projekty/parking_detection/main.py).

### Krok 1: Wyznaczanie Miejsc Parkingowych (`selection`)

Przed uruchomieniem detekcji należy zdefiniować punkty parkingowe na wybranej klatce obrazu lub strumieniu wideo.

```bash
python3 main.py selection <sciezka_do_obrazu_lub_link_yt>
```

**Przykłady:**
```bash
python3 main.py selection source-photos/parking.jpg
python3 main.py selection https://www.youtube.com/watch?v=EXAMPLE_ID
```

#### Skróty klawiszowe w trybie Selection:
* **Przeciągnięcie Lewym Przyciskiem Myszy:** Zaznaczenie obszaru miejsca parkingowego.
* **Strzałki (`Góra` / `Dół` / `Lewo` / `Prawo`):** Precyzyjne przesuwanie zaznaczonego ramką obszaru.
* **Spacja (`Space`):** Zatwierdzenie i dodanie zaznaczonego miejsca do listy.
* **`n`:** Przełączenie statusu miejsca (zwykłe miejsce ↔ miejsce dla niepełnosprawnych).
* **`s`:** Zapisanie wszystkich koordynatów do pliku `tmp_files/coords.txt`.
* **`q`:** Wyjście z programu selection.

---

### Krok 2: Uruchomienie Detekcji Miejsc (`detection`)

Po utworzeniu pliku `tmp_files/coords.txt` można uruchomić automatyczną detekcję w czasie rzeczywistym.

```bash
python3 main.py detection <sciezka_do_obrazu_lub_link_yt>
```

**Przykłady:**
```bash
python3 main.py detection source-photos/parking.jpg
python3 main.py detection https://www.youtube.com/watch?v=EXAMPLE_ID
```

Podczas działania programu:
1. Wyniki analizy klatek są zapisywane i podglądowe pliki trafiają do `tmp_files/frame.jpg`.
2. Aktualny stan zajętości miejsc jest eksportowany do `strona_internetowa/kod_strony/data/is_free.json`.

---

## 🌐 Panel WWW Dashboard

W folderze `strona_internetowa/kod_strony/` znajduje się panel wizualizacyjny.

1. Otwórz plik [`main.html`](file:///mnt/GAMMIX/Code%20Projekty/parking_detection/strona_internetowa/kod_strony/main.html) w dowolnej przeglądarce internetowej.
2. Panel automatycznie odczytuje dane z pliku `data/is_free.json` i prezentuje aktualne dane dotyczące wolnych i zajętych miejsc parkingowych.

---

## 🧠 Trening Modelu YOLOv8

Jeśli chcesz przeszkolić własny model na nowym zbiorze danych parkingowych:

1. Przygotuj zbiór danych w formacie YOLO.
2. Uruchom skrypt treningowy:
   ```bash
   python3 train_model.py
   ```
3. Zapisany plik wag `.pt` umieść w katalogu `models/`.
