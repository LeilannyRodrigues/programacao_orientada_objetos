from classes.Produto import Produto

def menu():
    print()
    print("1 - Listar Produtos")
    print("2 - Inserir Produto")
    print("3 - Alterar Produto")
    print("4 - Excluir Produto")
    print("0 - Sair")
    print()

opcao = 1

while opcao != 0:

    menu()
    opcao = int(input('Digite uma opção: '))

    match opcao:
        case 1:
            Produto.listarTodos()
        case 2:
            codigo = input('Digite o código: ')
            nome = input('Digite o nome: ')
            quantidade = input('Digite a quantidade: ')
            valor = input('Digite o valor: ')

            produto = Produto(codigo, nome, quantidade, valor)
            produto.inserir()
        case 3:
            Produto.listarTodos()
            selecionado = int(input('Qual item deseja alterar? '))
            item = Produto.consultar(selecionado)
            print(selecionado)
            print(item)

            codigo = int(input('Qual o novo código? '))

            nome = input('Qual o novo nome? ')

            quantidade = int(input('Qual a nova quantidade? '))

            valor = int(input('Qual o novo valor? '))

            produto = Produto(codigo , nome , quantidade, valor)
            produto.alterar(selecionado)
        case 4:
            Produto.listarTodos()
            selecionado = int(input('Qual item deseja excluir? '))
            
            Produto.excluir(selecionado)

print()
print('Até a próxima!')



#from classes.Categoria import Categoria

#Produto.excluir(0)

#item = 2
#itemAlterar = Produto.consultar(item)

#produto = Produto(itemAlterar['codigo'], itemAlterar['nome'], 200, 29)
#produto.alterar(item)

#produto = Produto('001234', 'Tênis', 2000, 3500)
#produto.inserir()
#produto.listarTodos()

#categoria = Categoria('Eletrônicos')
#categoria.inserir()


