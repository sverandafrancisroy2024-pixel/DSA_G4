import os
import json
from Data_Structures.arraylist import ArrayList

class LibraryManager:
    def __init__(self, filename):
        root_dir = os.path.abspath(os.getcwd())
        self.__filename = os.path.join(root_dir, filename)
        self.__tracks = ArrayList()
        self.load()

    def load(self):
        try: 
            with open (self.__filename, "r") as file:
                data = json.load(file)

                for track in data["tracks"]:
                    self.__tracks.add(track)
        except:
            pass
    def save(self):
        tracks_list = []

        for i in range(self.__tracks.length()):
            tracks_list.append(self.__tracks.get(i))   # convert ArrayList to Python list

        with open(self.__filename, "w") as file:
            json.dump({"tracks": tracks_list}, file, indent=4)


    def add(self, track):
        self.__tracks.add(track)
    
    def delete(self, index):
        self.__tracks.remove_at(index)

    def display_tracks(self):
        if self.__tracks.length() == 0:
            print("No tracks found in the library.")
            return

        print("\n--- MUSIC LIBRARY ---")
        for i in range(self.__tracks.length()):
            track = self.__tracks.get(i)
            print(f"[{i+1}] {track['title']} -- {track['artist']}-- ({track['album']})-- [{track['duration']}]")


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

# f = LibraryManager()
# f.add(dict)
# f.display_tracks()