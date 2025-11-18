from classes.AbstractCrud import AbstractCrud

class Produto(AbstractCrud):

    arquivo = 'db/produtos.json'

    def __init__(self, codigo, nome, quantidade = 0, valor = 0):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.valor = valor

    def inserir(self):
        lista = self.consultar()
        produtoDuplicado = filter(lambda p: p['codigo'] == self.codigo, lista)
        #print(list(produtoDuplicado))

        if len(list(produtoDuplicado)):
            print()
            print('Já existente')
        else:
            super().inserir()

'''
    def detalhar(self):
        return self.__dict__

    #Esse método inserir pega os valores dos atributos e joga em um arquivo
    def inserir(self):
        #Criando um arquivo para leitura e dentro desse with ele vai falar se deu tudo ok.
        #A primeira coisa a se fazer é ler os arquivos, mas pra eu conseguir ler preciso importar antes.
        try:
            with open('db/produtos.json') as file:
                lista = json.load(file)
        except Exception:
            lista = []

        lista.append(self.detalhar())

        with open('db/produtos.json', 'w') as file:
            json.dump(lista, file, indent=4)

        print('Registro cadastrado com sucesso!')
'''