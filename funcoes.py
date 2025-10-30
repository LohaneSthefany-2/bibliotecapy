def adicionar_livro(listaLivros):
    livro = {
        'titulo' : '',
        'autor' : '',
        'status' : 'DISPONÍVEL'
    }

    livro['titulo'] = input("digite o titulo do livro: ")
    livro['autor'] = input("digite o autor do livro: ")
    listaLivros.append(livro)
    return listaLivros


def emprestarlivro(listaLivros):
    titulo = input("digite o titulo do livro: ")
    titulos = [livro['titulo'] for livro in listaLivros]
    pos = titulos.index(titulo)