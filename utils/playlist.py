import yt_dlp 
import os
import platform
import requests
from pathlib import Path
from mutagen.mp4 import MP4, MP4Cover
from PIL import Image
from dotenv import load_dotenv

# GNX - https://www.youtube.com/playlist?list=PLFF0hzeQGf0_I3AiG9qmzED_k1Mb-I7b6
# Get Rich or Die Tryin - https://www.youtube.com/playlist?list=PLOFZMp5SZNnZsic17muDOG8WccRom5ylo
# Reloaded Side B - https://www.youtube.com/playlist?list=PLPRWtKgY2MOvETqhBdyGvB1bh1GFS5-Bv -
    # ERROR: [youtube] wnEezqSuKcg: Sign in to confirm your age. This video may be inappropriate for some users. 
    # Use --cookies-from-browser or --cookies for the authentication. 
    # See  https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp  for how to manually pass cookies. 
    # Also see  https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies  for tips on effectively exporting YouTube cookies

load_dotenv()
cookies_txt = os.getenv("COOKIES")
system = platform.system()
ffmpeg_path = os.path.join("bin", "ffmpeg.exe" if system == "Windows" else "ffmpeg")


def get_playlist_info(url):
    info = None
    # Configure yt_dlp options
    ydl_opts = {
        "extract_flat": True,   # Don’t download, just get metadata
        "quiet": True           # Suppress verbose logs
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    playlist_info = [url, info.get("title"), info.get("uploader")]
    return playlist_info

def get_thumbnail(playlist_url):

    ydl_opts = {
        'cookiesfrombrowser': ('chrome',),
        'quiet' : True,
        'skip_download': True,
    }

    thumbnail_url = ''

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info_dict = ydl.extract_info(playlist_url, download=False)
            x = " ".join(info_dict)
            print(x)
            thumbnail_url = info_dict.get('thumbnails')[0]['url']
            print(f"Thumbnail URL: {thumbnail_url}")
        except Exception as e:
            print(e)

    return thumbnail_url


def add_metadata(file_path, metadata):
    try:
        audio = MP4(file_path)
        if 'title' in metadata:
            audio["\xa9nam"] = metadata['title']
        if 'artist' in metadata:
            audio["\xa9ART"] = metadata['artist']
        if 'album' in metadata:
            audio["\xa9alb"] = metadata['album']
        if 'comment' in metadata:
            audio["\xa9cmt"] = metadata['comment']

        try:
            with open("resized.jpg", 'rb') as img_file:
                audio["covr"] = [
                    MP4Cover(img_file.read(), imageformat=MP4Cover.FORMAT_JPEG)
                ]
        except Exception as e:
            print("Error adding thumbnail")
            print(e)
        
        audio.save()
    except Exception as e:
        print("Something went wrong adding metadata:")
        print(e)

def download_video(url, album = '', artist = '', download_path = 'downloads'):
    try:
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
        return
    except Exception as e:
        print(e)

            
#download_video('https://www.youtube.com/playlist?list=PLFF0hzeQGf0_I3AiG9qmzED_k1Mb-I7b6', 'ABC', 'Michael Jackson', '/Users/rich/Desktop')