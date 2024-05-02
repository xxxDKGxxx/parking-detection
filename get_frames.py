import cv2  # wersja 4.9.0.80


# autor: srebrek

# time_in_cs - setne sekundy
# number_of_frames - liczba klatek jaką chcemy uzyskać
# url - adres nagrania
# url = "http://192.168.0.9:4747/video", http dziala lepiej niz https


def get_frames_from_url(url, time_in_cs=100, number_of_frames=3):  # zwraca liste z kadrami w formie cv2
    cap = cv2.VideoCapture(url)

    if cap.isOpened() is not True:
        print('get_frames function error.')

    frames = []
    frame_number = 1
    i = 0
    limit = time_in_cs // 3
    while i <= limit:
        ret, frame = cap.read()

        # Obsluga gdy wideo sie urwie
        if not ret:
            break

        if i == limit // number_of_frames * frame_number:
            cv2.imwrite("frame%d.jpg" % frame_number, frame)
            frames.append(frame)
            frame_number += 1

        # Odkomentuj jezeli chcesz zobaczyc kamere
        # cv2.imshow('frame', frame)
        # if cv2.waitKey(1) & 0xFF == ord('q'):
        #     break
        i += 1

    # Sprzatanie po sobie
    cap.release()
    cv2.destroyAllWindows()

    return frames


if __name__ == '__get_frames__':
    # a = get_frames_from_url("http://192.168.0.8:8080/video")
    # cv2.imshow('frame0', a[0])
    # cv2.imshow('frame1', a[1])
    # cv2.imshow('frame2', a[2])
    #
    # cv2.waitKey(0)
    #
    # cv2.destroyAllWindows()
    pass
