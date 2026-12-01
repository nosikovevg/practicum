import yt_dlp

def video_downloader(video_url):

    ydl_opts = {        
        'format': 'bestvideo[height<=480]+bestaudio/best[height<=480]/bestvideo[height<=720]+bestaudio/best[height<=720]/best',
        'outtmpl': r'D:\YouTube\%(title)s.%(ext)s'
        }                

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=True)
        file_name = f'{info["title"]}.{info["ext"]}'

    print(file_name, "скачан!")
    return file_name
    


if __name__ == '__main__':
    url = input('введите ссылку на видео: ')

    filename =video_downloader(url)

