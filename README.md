# Introduction
This project is built for creating a simple workflow for worship presentation of lyrics (the purpose when create)

The basic idea is to use AI to create a json file and directly load to present the worship lyrics with some simple python code
we can now:
1. Use designed prompt to turn plain lyrics into json file.
2. use simple python code to load song_json, and perform some simple modification in song structure, in order to comfort the time consideration of worship.
3. run localhost website for slides.

# Getting Started
1. pull the repo
```bash
  git clone https://github.com/DL049/WPE.git
```
2. inside the repo create main python filereate a main file ,for example main.py (can be any filename)
```python
from WorshipEngine import *
#initiate loader
Pcs = WorshipProcessor()
#list of json file name (two song in this example)
song_list = ["songLib\song1.json","songLib/song2.json"]
#load songs
songs = Pcs.loadsongs(song_list)
#optional to modify the structure of first song
songs[0]["structure"]=["verse1","chorus1","verse1","chorus2","outro"]
#check the modification
print(songs[0])
#Present songs
Prt = WorshipPresenter(song_data_list=songs)
Prt.run()
```

# The Creation Of Json File
use template.md to in a new ai prompt(ex:Gemini) ,and paste the whole song lyrics(include song name)
create songname.json and paste the json notation.
For better usage, it is recommended to save the file inside repos/songLib/
