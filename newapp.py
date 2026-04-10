from WorshipEngine import WorshipPresenter,WorshipProcessor

# 1. Process your data outside the library
files = ["songLib/恩典之路.json", "songLib/goodnessOfGod.json"]

bg = "background.jpg"
processor = WorshipProcessor()
songs = processor.loadsongs(files)

print(songs[0]["lyrics"])



# 2. Pass the FINISHED data into the library object
presenter = WorshipPresenter(song_data_list=songs, bg_image=bg)
presenter.run(debug=True)