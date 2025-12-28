import os
from yt_dlp import YoutubeDL

# ✅ Your actual ffmpeg bin path
FFMPEG_PATH = r"C:\Users\Siyam\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-7.1.1-full_build\bin"

def download_media(video_url, choice="audio", output_path="."):
    try:
        if choice == "audio":
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'ffmpeg_location': FFMPEG_PATH,
            }
        elif choice == "video":
            ydl_opts = {
                'format': 'bestvideo+bestaudio/best',
                'merge_output_format': 'mp4',
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'ffmpeg_location': FFMPEG_PATH,
            }
        else:
            print("❌ Invalid choice. Please select 'audio' or 'video'.")
            return

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

        print(f"✅ {choice.capitalize()} downloaded successfully!")

    except Exception as e:
        print(f"❌ An error occurred: {e}")


# ---------------- MAIN ----------------
video_url = input("Enter the YouTube video URL: ").strip()
choice = input("Do you want to download as MP3 (audio) or MP4 (video)? ").strip().lower()

download_media(video_url, choice)
