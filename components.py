from PyQt5.QtWidgets import QVBoxLayout, QDialog, QLabel, QLineEdit, QPushButton, QFileDialog
from utils import download_video

class InfoWindow(QDialog):
    def __init__(self, parent = None, link='', title = 'title', uploader = 'uploader'):
        
        super().__init__(parent)
        self.title = title
        self.uploader = uploader
        self.artist = ""
        self.album = ""
        self.file_location = ""
        self.link = link

        self.setWindowTitle(f"Info - {title}")

        layout = QVBoxLayout()
        title_label = QLabel(title)
        upload_label = QLabel(uploader)
        self.file_loc_label = QLabel("")
        
        artist_edit = QLineEdit()
        artist_edit.setPlaceholderText("Artist")
        artist_edit.textChanged.connect(lambda s: setattr(self, 'artist', s))

        album_edit = QLineEdit()
        album_edit.setPlaceholderText("Album")
        album_edit.textChanged.connect(lambda s: setattr(self, 'album', s))

        file_button = QPushButton("File Selector")
        file_button.clicked.connect(self.open_file_dialog)

        download_button = QPushButton("Download")
        download_button.clicked.connect(self.check_download)

        layout.addWidget(title_label)
        layout.addWidget(upload_label)
        layout.addWidget(artist_edit)
        layout.addWidget(album_edit)
        layout.addWidget(self.file_loc_label)
        layout.addWidget(file_button)
        layout.addWidget(download_button)
        self.setLayout(layout)
    
    def open_file_dialog(self):
        directory_path = QFileDialog.getExistingDirectory(self, "Select Directory")
        if directory_path:
            self.file_location = directory_path
            self.file_loc_label.setText(directory_path)
        return

    def check_download(self):
        print(f"Artist = {self.artist} - Album = {self.album} - File Location = {self.file_location} - Youtube Link = {self.link}")
        download_video(self.link, self.album, self.artist, self.file_location)
        self.reject()
        return  