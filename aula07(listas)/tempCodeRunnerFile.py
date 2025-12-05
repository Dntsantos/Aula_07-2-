livros = {}
lista_cadastro = []

# Cadastro em Dicionários
for i in range(3):
    titulo = input('informe o titulo: ')
    ano = input('informe o ano: ')
    autor = input('informe o autor: ')
    genero = input('informe o genero: ')

    livros = {
        'titulo': titulo,
        'ano': ano,
        'autor': autor,
        'genero': genero
    }

    lista_cadastro.append(livros)
    print(f'Livro {i + 1} CADASTRADO')