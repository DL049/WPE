from WorshipEngine import *
Pcs = WorshipProcessor()
song_list = ["songLib/goodnessOfGod.json"]
songs = Pcs.loadsongs(song_list)
songs[0]["structure"]=[
    "verse1",
    "chorus",
    "verse2",
    "bridge2",
    "bridge1",
    "outro"]
print(songs[0])


Prt = WorshipPresenter(song_data_list=songs)
Prt.run()




