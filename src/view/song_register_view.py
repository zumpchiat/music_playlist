import os

class SongRegisterView:
    def register_song_initial(self) -> dict:

        self.__clear()
        print("Implementar Música \n\n")

        title = input("Nome da Música: ")
        artist = input("Nome do Artista: ")
        year = input("Ano: ")

        new_song_information = {
            "title": title,
            "artist": artist,
            "year": year
        }

        return new_song_information
    
    def __clear(self):
        os.system("cls||clear")