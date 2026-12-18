from flask import Flask, request, jsonify, send_from_directory
import yt_dlp
app = Flask(__name__)

@app.route('/')
def home():
    return send_from_directory('.', 'Index.html')

@app.route('/download')
def download():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'Link daalo pehle'})
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': 'best[ext=mp4]/best',
        'noplaylist': True,
        'nocheckcertificate': True,
        'http_headers': {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return jsonify({'title': info.get('title'), 'thumbnail': info.get('thumbnail'), 'video_url': info.get('url')})
    except Exception as e:
        return jsonify({'error': 'YouTube ne block kiya, dobara try karo'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
