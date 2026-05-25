# Inicializar a lista de compras vazia
lista_compras = []

# Cria o laço para o menu rodar continuamente
while True:
    print("\n--- MENU LISTA DE COMPRAS ---")
    print("1 - Adicionar à lista")
    print("2 - Pesquisar item")
    print("3 - Remover item")
    print("4 - Alterar item")
    print("5 - Listar produtos")
    print("6 - Sair")
    
    opcao = input("Escolha uma opção (1-6): ")

    # Opção 1: Adicionar
    if opcao == "1":
        item = input("Digite o nome do item para adicionar: ")
        lista_compras.append(item)
        print(f"'{item}' foi adicionado com sucesso!")

    # Opção 2: Pesquisar
    elif opcao == "2":
        item = input("Digite o nome do item para pesquisar: ")
        # O operador "in" checa se o item existe dentro da lista
        if item in lista_compras:
            print(f"Sim, '{item}' está na lista!")
        else:
            print(f"Não, '{item}' NÃO foi encontrado na lista.")

    # Opção 3: Remover
    elif opcao == "3":
        item = input("Digite o nome do item para remover: ")
        if item in lista_compras:
            lista_compras.remove(item)  # Remove o item pelo nome
            print(f"'{item}' foi removido com sucesso!")
        else:
            print(f"O item '{item}' não está na lista.")

    # Opção 4: Alterar
    elif opcao == "4":
        item_antigo = input("Digite o nome do item que deseja alterar: ")
        if item_antigo in lista_compras:
            item_novo = input("Digite o novo nome para este item: ")
            
            # Descobre a posição (índice) do item antigo na lista
            posicao = lista_compras.index(item_antigo)
            # Substitui o valor antigo pelo novo nessa posição
            lista_compras[posicao] = item_novo
            print(f"'{item_antigo}' foi alterado para '{item_novo}'!")
        else:
            print(f"O item '{item_antigo}' não foi encontrado.")

    # Opção 5: Listar produtos
    elif opcao == "5":
        if len(lista_compras) == 0:
            print("A sua lista de compras está vazia.")
        else:
            print("\n--- Itens na Lista ---")
            for produto in lista_compras:
                print(f"- {produto}")

    # Opção 6: Sair
    elif opcao == "6":
        print("Saindo do programa... Boas compras!")
        break  # Quebra o laço while e encerra o programa

    # Se o usuário digitar qualquer outra coisa
    else:
        print("Opção inválida! Por favor, digite um número de 1 a 6.")