import json
from Services.libmanager import LibraryManager
# t = input("enter t: ")
# ar = input("enter ar: ")
# al = input("enter al: ")
# d = input("enter d: ")
# dict = {
#     "title": t,
#     "artist": ar,
#     "album": al,
#     "duration": d
# } 
library = LibraryManager("Data/library.json")
# library.add(dict)
# # library.load()
# library.save()
library.display_tracks()
# import os
# print("CURRENT WORKING DIRECTORY:", os.getcwd())
