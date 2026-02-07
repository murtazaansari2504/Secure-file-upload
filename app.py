from flask import Flask, render_template, request, redirect, flash
import os

app = Flask(__name__)
app.secret_key = "secure123"

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'txt'}
MAX_FILE_SIZE = 2 * 1024 * 1024  # 2MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']

        if file.filename == '':
            flash("No file selected")
            return redirect('/')

        if not allowed_file(file.filename):
            flash("File type not allowed!")
            return redirect('/')

        file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))
        flash("File uploaded securely ✅")

    return render_template('index.html')

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run()
