# Inicializar a lista vazia para guardar as tarefas
lista_de_tarefas = []

# Cria um laço que vai rodar repetidamente
while True:
    tarefa = input("Digite uma tarefa (ou 'fim' para encerrar): ")
    
    # Verifique se o usuário digitou exatamente a palavra "fim"
    if tarefa == "fim":
        break  # O comando break interrompe o laço na hora
        
    # Se não digitou "fim", adicione a tarefa na lista
    lista_de_tarefas.append(tarefa)

# Exibe todas as tarefas guardadas
print("\n--- Lista de Tarefas ---")
print(lista_de_tarefas)
