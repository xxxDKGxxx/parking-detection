import get_frames
import sys

if __name__ == "__main__":
    try:
        if sys.argv[1] == 'detection':
            print("detection")
        elif sys.argv[1] == 'selection':
            print("selection")
        else:
            print("Nie poprawny arugment wywolania")
    except:
        print("Nie podano arugentu wywoloania")
        print("Poprawna skladnia:")
        print("./main.py [detection/selection] link")
        
