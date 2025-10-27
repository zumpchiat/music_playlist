import os

class PlaylistCreatorView:
    def playlist_creator_success(self, controller_response) -> None:
        self.__clear()

        print("Playlist criada com sucesso!!!\n")

        for muscic in controller_response["playlist"]:
            message = '''
            Titulo da musica {}
            Artista {}
            Ano {}
            '''.format(
                muscic.title,
                muscic.artist,
                muscic.year
            )
            print(message)


    def playlist_creator_fail(self, controller_response:dict) -> None:
        self.__clear()
        message = '''
        Erro ao criar plylist:
        *Erro {}
        '''.format(
            controller_response["error"]
        )
        print(message)


    def __clear(self):
        os.system("cls||clear")
