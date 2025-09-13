from flask import Flask, render_template, request
import qrcode
import io
import base64
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    qr_img = None
    if request.method == 'POST':
        url = request.form.get('url')
        if url:
            img = qrcode.make(url)
            buf = io.BytesIO()
            img.save(buf, format='PNG')
            qr_img = base64.b64encode(buf.getvalue()).decode('utf-8')
    return render_template('index.html', qr_img=qr_img)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
