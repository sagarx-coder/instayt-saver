from flask import Flask, request, jsonify, send_from_directory
import yt_dlp
app = Flask(__name__)

@app.route('/')
def home():
    return send_from_directory('.', 'Index.html')

@app.route('/download')
def download():
    url = request.args.get('url')
    ydl_opts = {'quiet': True, 'format': 'best'}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return jsonify({'title': info.get('title'), 'thumbnail': info.get('thumbnail'), 'video_url': info.get('url')})
    except Exception as e:
        return jsonify({'error': 'Link sahi nahi hai'})
        
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
