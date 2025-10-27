# from pytube import YouTube
# from sys import argv
#
# link = argv[1]
# yt = YouTube(link)
#
# print(yt.title)
# print(yt.description)

# from pytube import YouTube
#
# try:
#     url = "https://www.youtube.com/watch?v=VGphODdrtKU"
#     # url = "https://www.youtube.com/watch?v=vEQ8CXFWLZU&pp=ygUOcHl0aG9uIHByb2plY3Q%3D"
#     yt = YouTube(url)
#     print("Title:", yt.title)
#     stream = yt.streams.get_highest_resolution()
#     stream.download()
#     print("Download complete!")
# except Exception as e:
#     print("Error:", e)


# >> > from pytube import YouTube
# >> > YouTube('https://youtu.be/2lAe1cqCOXo').streams.first().download()
# >> > yt = YouTube('http://youtube.com/watch?v=2lAe1cqCOXo')
# >> > yt.streams
# ....filter(progressive=True, file_extension='mp4')
# ....order_by('resolution')
# ....desc()
# ....first()
# ....download()


# import yt_dlp
#
# url = "https://www.youtube.com/watch?v=VGphODdrtKU"
#
# ydl_opts = {'outtmpl': '%(title)s.%(ext)s'}
#
# with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#     ydl.download([url])


import yt_dlp

def download_video(url):
    """Download a YouTube video using yt-dlp."""
    ydl_opts = {
        'outtmpl': r'C:\Users\Jeremiah Bankole\Downloads\%(title)s.%(ext)s',  # Change this if you prefer
        'noplaylist': True,  # Ignore playlists, download single video
        'quiet': True,       # Suppress verbose logs
        'progress_hooks': [on_progress],  # Show progress
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def on_progress(d):
    """Display progress updates."""
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        print(f"\rDownloading... {percent}", end='', flush=True)
    elif d['status'] == 'finished':
        print("\n✅ Download complete!\n")


def main():
    print("🎬 YouTube Downloader (type 'exit' to quit)\n")
    while True:
        url = input("Enter YouTube link: ").strip()
        if url.lower() in ['exit', 'quit', 'q']:
            print("👋 Exiting... Goodbye!")
            break
        if not url:
            print("⚠️ Please enter a valid link.\n")
            continue
        try:
            download_video(url)
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()


