from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow, QPushButton, QLineEdit, QVBoxLayout, QLabel, QHBoxLayout
from utils import get_playlist_info
from components import InfoWindow
import sys

app = QApplication(sys.argv)

# https://www.youtube.com/playlist?list=PLPRWtKgY2MOvUF1Nw4Hr5BLJcsPeHOLZZ

# Ralo - Chosen
# https://www.youtube.com/playlist?list=PLPRWtKgY2MOtgYUb7qaeqHdboJhOFaJut

# Coca Vango - Healing in Miami
# https://www.youtube.com/playlist?list=PLPRWtKgY2MOtU7cZ48rY6l_5bhkYTAVLc


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        self.innerLayout = QHBoxLayout()
        self.downloadList = QVBoxLayout()
        self.url = ""
        self.artist = ""
        self.album = ""
        self.counter = 0

        label = QLabel(f'"Added Widget - {self.counter}"')        

        def add_widget():
            label = QLabel(f'"Added Widget - {self.url}"')
            layout.addWidget(label)

        def clear():
            self.artist = ""
            self.album = ""
            self.url = ""
            #line_edit.clear()
            artist_edit.clear()
            album_edit.clear()

        self.setWindowTitle("Youtube Playlist Downloader")

        # Buttons
        button = QPushButton("Download")
        button.clicked.connect(self.download_playlist)

        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(clear)

        # LineEditWidgets
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Enter your URL")
        self.line_edit.textChanged.connect(self.text_edited)

        artist_edit = QLineEdit()
        artist_edit.setPlaceholderText("Artist")
        artist_edit.textChanged.connect(lambda s: setattr(self, 'artist', s))

        album_edit = QLineEdit()
        album_edit.setPlaceholderText("Album")
        album_edit.textChanged.connect(lambda s: setattr(self, 'album', s))
        

        # Add Widgets
        layout.addWidget(self.line_edit)
        # layout.addWidget(mButton)

        # Button Row
        layout.addLayout(self.innerLayout)
        layout.addLayout(self.downloadList)
        self.innerLayout.addWidget(clear_btn)
        self.innerLayout.addWidget(button)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        self.setMinimumSize(550,550)
        
    def click(self):
        print(self.url)

    def text_edited(self, s):
        self.url = s
        
    def download_playlist(self):
        info = get_playlist_info(self.url)
        self.url = ""
        self.line_edit.clear()
        dialog = InfoWindow(self, info[0], info[1], info[2])
        dialog.exec_()


window = MainWindow()
window.show()

app.exec_()