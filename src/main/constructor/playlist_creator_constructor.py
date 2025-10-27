from src.view.playlist_creator_view import PlaylistCreatorView
from src.controllers.playlist_creator_controller import PlaylistCreatorControler


def playlist_creator_proccess():
    playlist_creator_view = PlaylistCreatorView()
    playlist_creator_controller = PlaylistCreatorControler()

    response = playlist_creator_controller.create_playlist()
    if response["success"]:
        playlist_creator_view.playlist_creator_success(response)
    else:
        playlist_creator_view.playlist_creator_fail(response)