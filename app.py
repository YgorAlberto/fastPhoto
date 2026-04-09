import os
import shutil
from flask import Flask, render_template, request, send_from_directory, redirect, url_for

app = Flask(__name__)

# --- CONFIGURAÇÕES ---
app.config['UPLOAD_FOLDER'] = os.path.abspath('photos_storage')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024 * 1024  # 5GB

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/')
def root():
    return redirect(url_for('index'))

@app.route('/fastphoto', methods=['GET', 'POST'], strict_slashes=False)
def index():
    if request.method == 'POST':
        new_folder = request.form.get('folder_name', '').strip()
        if new_folder:
            path = os.path.join(app.config['UPLOAD_FOLDER'], new_folder)
            if not os.path.exists(path):
                os.makedirs(path)
            return redirect(url_for('view_folder', foldername=new_folder))
    
    folders = [d for d in os.listdir(app.config['UPLOAD_FOLDER']) 
               if os.path.isdir(os.path.join(app.config['UPLOAD_FOLDER'], d))]
    return render_template('index.html', folders=folders)

@app.route('/fastphoto/<foldername>', methods=['GET', 'POST'])
def view_folder(foldername):
    folder_path = os.path.join(app.config['UPLOAD_FOLDER'], foldername)
    if not os.path.exists(folder_path):
        return redirect(url_for('index'))

    if request.method == 'POST':
        files = request.files.getlist('files')
        for file in files:
            if file and file.filename:
                file.save(os.path.join(folder_path, file.filename))
        return redirect(url_for('view_folder', foldername=foldername))

    try:
        files = os.listdir(folder_path)
    except:
        files = []
    return render_template('folder.html', foldername=foldername, files=files)

@app.route('/download/<foldername>/<filename>')
def download_file(foldername, filename):
    folder_path = os.path.join(app.config['UPLOAD_FOLDER'], foldername)
    return send_from_directory(folder_path, filename)

@app.route('/delete_items/<foldername>', methods=['POST'])
def delete_items(foldername):
    folder_path = os.path.join(app.config['UPLOAD_FOLDER'], foldername)
    selected_files = request.form.getlist('selected_files')
    for filename in selected_files:
        file_path = os.path.join(folder_path, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
    return redirect(url_for('view_folder', foldername=foldername))

@app.route('/delete_folder/<foldername>', methods=['POST'])
def delete_folder(foldername):
    folder_path = os.path.join(app.config['UPLOAD_FOLDER'], foldername)
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=False)
