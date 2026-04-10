from flask import Flask, render_template
import json

app = Flask(__name__)
@app.route('/')
def index():
    # Load your songs into a list
    song_list = []
    # Replace with your actual file paths
    files = ["songLib/恩典之路.json","songLib/恩典之路.json"] 
    bg_image="background.jpg"
    for file_path in files:
        with open(file_path, "r", encoding="utf8") as f:
            song_list.append(json.load(f))
            
    return render_template('index.html', songs=song_list,background=bg_image)

if __name__ == '__main__':
    app.run(debug=True)