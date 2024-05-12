import cv2
import yt_dlp as youtube_dl  

class YouTube():
    def __init__(self, url = 'https://youtu.be/e9LYewJGQlk', url_yt = 'https://www.youtube.com'):
        self.url_yt = url_yt #The Youtube URL
        self.url = url
        ydl_opts={}
        ydl=youtube_dl.YoutubeDL(ydl_opts)
        info_dict=ydl.extract_info(self.url, download=False)

        formats = info_dict.get('formats', None)

        for f in formats:
            if f.get('resolution',None) == '1920x1080':
                if f.get('acodec', None) == 'none':
                    url = f.get('url',None)
                    cap = cv2.VideoCapture(url)
                    ret, frame = cap.read()           
                    cv2.imwrite("tmp_files/frame.jpg", frame)
                    cap.release()
