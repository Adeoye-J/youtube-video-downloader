import yt_dlp

def on_progress(d):
    """Display progress updates."""
    if d['status'] == 'downloading':
        percent = d.get('_percent_str', '').strip()
        print(f"\rDownloading... {percent}", end='', flush=True)
    elif d['status'] == 'finished':
        print("\n✅ Download complete!\n")


def download_video_or_playlist(url):
    """Download a YouTube video or playlist using yt-dlp."""
    ydl_opts = {
        'outtmpl': r'C:\Users\Jeremiah Bankole\Downloads\%(title)s.%(ext)s',  # Change this path if needed
        'quiet': True,
        'progress_hooks': [on_progress],
        # Removed 'noplaylist': True so it downloads full playlists automatically
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        if 'entries' in info:
            print(f"\n📂 Playlist detected: {info['title']}")
            print(f"Total videos: {len(info['entries'])}")
        else:
            print(f"\n🎥 Video detected: {info['title']}")
        ydl.download([url])


def main():
    print("🎬 YouTube Downloader (type 'exit' to quit)\n")
    while True:
        url = input("Enter YouTube link (video or playlist): ").strip()
        if url.lower() in ['exit', 'quit', 'q']:
            print("👋 Exiting... Goodbye!")
            break
        if not url:
            print("⚠️ Please enter a valid link.\n")
            continue
        try:
            download_video_or_playlist(url)
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
