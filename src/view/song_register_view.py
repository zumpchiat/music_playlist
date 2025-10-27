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
    

    def register_song_success(self, controller_response: dict) ->None:
        self.__clear()
        message = '''
        Música cadastrada com Sucesso!!!!

        * Titulo: {}
        * Musica: {}
        '''.format(
            controller_response["attributes"]["title"],
            controller_response["count"]
        )
        print(message)

    def register_song_fail(self, controller_response: dict) ->None:
        self.__clear()
        message = '''
        Ops!! Falhou o cadastro

        * Error: {}
        
        '''.format(
            controller_response["error"]
            
        )
        print(message)
    
    def __clear(self):
        os.system("cls||clear")