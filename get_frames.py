import cv2  # wersion 4.9.0.80

# author: srebrek

# time_in_ms - time in milliseconds during which we want to get frames
# number_of_frames - number of frames we want to get
# url - url address for example: "http://192.168.0.9:4747/video" (http works better than https)


def get_frames_from_url(url, time_in_ms=10000, number_of_frames=3):  # returns open-cv style list of frames
    cap = cv2.VideoCapture(url)

    if cap.isOpened() is not True:
        print('get_frames function error.')

    frames = []
    frame_number = 1
    i = 0
    limit = time_in_ms // 20
    while i <= limit:
        ret, frame = cap.read()

        # Handling lost connection error
        if not ret:
            break

        if i == limit // number_of_frames * frame_number:
            # cv2.imwrite("frame%d.jpg" % frame_number, frame)     # ___Uncomment if u want to save photos___
            frames.append(frame)
            frame_number += 1

        # cv2.imshow('frame', frame)                               # ___Uncomment if u want to see the camera___
        # if cv2.waitKey(1) & 0xFF == ord('q'):                    # ___Uncomment if u want to see the camera___
        #     break                                                # ___Uncomment if u want to see the camera___
        i += 1

    cap.release()
    cv2.destroyAllWindows()

    return frames


if __name__ == '__main__':

    # a = get_frames_from_url("http://192.168.50.135:8080/video")  # ___Uncomment if u want to test___
    # cv2.imshow('frame0', a[0])                                   # ___Uncomment if u want to test___
    # cv2.imshow('frame1', a[1])                                   # ___Uncomment if u want to test___
    # cv2.imshow('frame2', a[2])                                   # ___Uncomment if u want to test___

    # cv2.waitKey(0)                                               # ___Uncomment if u want to test___
    # cv2.destroyAllWindows()                                      # ___Uncomment if u want to test___
    pass
