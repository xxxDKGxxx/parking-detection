# dokumentacja

*To read documentation please press: 
**ctr + k and then v** (if u are programming in vscode)
to entry markdown preview mode*

# jak używać githuba
* create minitutorial, please
* important commend: git push -u orgin main *(git push REMOTE-NAME BRANCH-NAME)
* to synch: *(git pull REMOTE-NAME)*
# how to use our program
## instalacja
1. sudo apt install python
2. sudo apt install pip
3. sudo pip install ultralytics
4. cd to your directiory
5. git clone https://github.com/Matuker/parking_detection.git
6. cd parking_detection
7. /bin/python3 ./program.py jako_parametr_wywołania_podaj_ścieżkę_do_pliku *(downloading model)*
8. program is ready to use

## podstawy w kodzie
* jak chcesz zmienić to co ma liczyć to w metodzie init jest lista i wystarczy dopisać nazwę jedną z wypisanych poniżej w sekcji **model**


# Architektura Programu
```mermaid
flowchart
Start1(Pierwsze uruchomienie) --> GUI[GUI - zaznaczanie\nmiejsc parkingowych]
GUI --> Dane[Utowrzenie pliku txt ze współrzędnymi]
Start2(Kolejne uruchomienia) --> |Czyta frame'a\nCzyta współrzędne| Sample[Tworzenie wycinków]
Sample --> Analiza[Analiza samochód czy nie]
Analiza --> Output[Pokazuje gdzie\nsą wolne miejsca]

```

# Model
Can track:

0: 'person', 1: 'bicycle', 2: 'car', 3: 'motorcycle', 4: 'airplane', 5: 'bus', 6: 'train', 7: 'truck', 8: 'boat', 9: 'traffic light', 10: 'fire hydrant', 11: 'stop sign', 12: 'parking meter', 13: 'bench', 14: 'bird', 15: 'cat', 16: 'dog', 17: 'horse', 18: 'sheep', 19: 'cow', 20: 'elephant', 21: 'bear', 22: 'zebra', 23: 'giraffe', 24: 'backpack', 25: 'umbrella', 26: 'handbag', 27: 'tie', 28: 'suitcase', 29: 'frisbee', 30: 'skis', 31: 'snowboard', 32: 'sports ball', 33: 'kite', 34: 'baseball bat', 35: 'baseball glove', 36: 'skateboard', 37: 'surfboard', 38: 'tennis racket', 39: 'bottle', 40: 'wine glass', 41: 'cup', 42: 'fork', 43: 'knife', 44: 'spoon', 45: 'bowl', 46: 'banana', 47: 'apple', 48: 'sandwich', 49: 'orange', 50: 'broccoli', 51: 'carrot', 52: 'hot dog', 53: 'pizza', 54: 'donut', 55: 'cake', 56: 'chair', 57: 'couch', 58: 'potted plant', 59: 'bed', 60: 'dining table', 61: 'toilet', 62: 'tv', 63: 'laptop', 64: 'mouse', 65: 'remote', 66: 'keyboard', 67: 'cell phone', 68: 'microwave', 69: 'oven', 70: 'toaster', 71: 'sink', 72: 'refrigerator', 73: 'book', 74: 'clock', 75: 'vase', 76: 'scissors', 77: 'teddy bear', 78: 'hair drier', 79: 'toothbrush'

# Obsługa programu
* Połącz się lokalnie
* spacja, s, q
* składnia
