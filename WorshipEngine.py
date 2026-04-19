from flask import Flask, render_template,json

class WorshipPresenter:
    def __init__(self, song_data_list=None, bg_image="background.jpg"):
        self.app = Flask(__name__)
        
        # We assume song_data_list is already a list of dictionaries/objects
        self.songs = song_data_list or []
        self.bg_image = bg_image
        
        # Route mapping
        self.app.add_url_rule('/', 'index', self.index)

    def index(self):
        # Render the page using the data injected during initialization
        return render_template('index.html', songs=self.songs, background=self.bg_image)

    def run(self, **kwargs):
        self.app.run(**kwargs,host="0.0.0.0")

class WorshipProcessor:
    def __init__(self):
        pass

    def loadsongs(self,file_paths):
        loaded_data = []
        for path in file_paths:
            try:
                with open(path, "r", encoding="utf8") as f:
                    loaded_data.append(json.load(f))
            except Exception as e:
                print(f"Error loading {path}: {e}")
        return loaded_data
