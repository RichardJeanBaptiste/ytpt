import os
import yt_dlp 
import requests
from PIL import Image
from pathlib import Path
from playlist import get_thumbnail, add_metadata

def download_video(url, album = '', artist = '', download_path = 'downloads'):

    thumbnail = get_thumbnail(url)

    response = requests.get(thumbnail)
    with open("thumbnail.jpg", "wb") as f:
        f.write(response.content)

    # Resize Image
    img = Image.open("thumbnail.jpg")
    resized_img = img.resize((3000, 6000)) # width , height
    resized_img.save('resized.jpg')


    output_path = f'{download_path}/{album}/%(title)s.%(ext)s'
    ydl_opts = {
        'cookiesfrombrowser': ('chrome',),
        'outtmpl': output_path,
        'format': 'bestaudio',
        'merge_output_format': 'm4a',
        'postprocessors': [
            {'key': 'FFmpegMetadata','add_metadata': True},
            {'key': 'FFmpegExtractAudio','preferredcodec': 'm4a'}
        ],
    }

    # Download 
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            print("x" * 50)
            ydl.download([url])
        except Exception as e:
            print(f'Something went wrong : {str(e)}')


    # Iterate through all the files 
    directory = Path(f'{download_path}/{album}')

    for file in directory.iterdir():
        if file.is_file():
            print("Found file:", file)

            base_name = os.path.basename(file)  # 'SomeTitle.m4a'
            title = os.path.splitext(base_name)[0]

            add_metadata(file, {
                'title': title,
                'artist': artist,
                'album': album,
                'comment': 'Downloaded with yt-dlp + mutagen'
            })
            
