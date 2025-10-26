def introduction_page() -> str:
    message = '''
    =====PROGRAMA MUSICAL=====

    * CADASTRAR MUSICA 1
    * CRIAR PLAYLIST 2
    * SAIR 5

    '''

    print(message)
    command = input("Comando: ")
    return command