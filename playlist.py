class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add_song(self, title, artist, genre='Unknown'):
        self.songs.append({'title': title, 'artist': artist, 'genre': genre})


    def __contains__(self, item):
        if isinstance(item, str):
            return any(song['artist'].lower() == item.lower() for song in self.songs)
        elif isinstance(item, dict):
            return item in self.songs
        return False
    

    def __len__(self): 
        return len(self.songs)
    

    def __getitem__(self, index):
        return self.songs[index]
    

    def __setitem__(self, index, song): 
        if isinstance(song, dict) and 'title' in song and 'artist' in song:
            self.songs[index] = song
        else:
            raise ValueError("Song must be a dict with at least 'title' and 'artist'")

    def __delitem__(self, index):
        del self.songs[index]

    def __repr__(self):   
        return f"Playlist(name={self.name!r}, songs={self.songs!r})"

    def __iter__(self):  
        return iter(self.songs)

    def __call__(self, n=None):
        if n is None:
            print("Please enter songs. Leave title empty to finish.")
        else:
            print(f"Please enter {n} songs:")

        count = 0
        while True:
            if n is not None and count >= n:
                break

            title = input("Song title: ").strip()
            if not title:
                if n is None:
                    break
                else:
                    print("Song title is required.")
                    continue

            artist = input("Artist name: ").strip()
            if not artist:
                artist = "Unknown"
            genre = input("Genre (optional): ").strip()
            if not genre:
                genre = "Unknown"

            exists = any(
                s['title'].lower() == title.lower() and s['artist'].lower() == artist.lower()
                for s in self.songs
            )
            if exists:
                print(f"The song '{title}' by '{artist}' is already in the playlist.")
            else:
                self.add_song(title, artist, genre)
                print(f"Added '{title}' by '{artist}' to the playlist.")
                count += 1

        self.songs.sort(key=lambda s: (s['artist'].lower(), s['title'].lower()))

        print("\nYour playlist:")
        for s in self.songs:
            print(f"{s['artist']} - {s['title']} ({s['genre']})")

pl = Playlist("My Playlist")
pl.add_song("NDA", "Billie Eilish", "Pop")
pl.add_song("Shape of You", "Ed Sheeran", "Pop")
pl.add_song("Blinding Lights", "The Weeknd", "Pop")


print("Is 'Adele' in playlist?", "Adele" in pl) 
print(pl[1]['artist']) 


pl[1] = {
    'title': 'Someone Like You',
    'artist': 'Adele',
    'genre': 'Pop'
}
print(pl[1])  
del pl[1]