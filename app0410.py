from WorshipEngine import *
Pcs = WorshipProcessor()
song_list = ["songLib\恩典之路.json","songLib/goodnessOfGod.json"]
songs = Pcs.loadsongs(song_list)
songs[0]["structure"]=["verse1","chorus1","verse1","chorus2","outro"]
print(songs[0])


Prt = WorshipPresenter(song_data_list=songs)
Prt.run()




