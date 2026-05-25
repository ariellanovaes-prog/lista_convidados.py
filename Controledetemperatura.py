# Inicialize as duas listas vazias
lista_celsius = []
lista_fahrenheit = []

# 1. Solicite as temperaturas em Celsius até o usuário digitar "sair"
while True:
    entrada = input("Digite a temperatura em Celsius (ou 'sair' para terminar): ")
    
    if entrada == "sair":
        break  # Sai do laço se o usuário digitar "sair"
        
    # Converte o texto digitado em número (substituindo vírgula por ponto)
    graus_celsius = float(entrada.replace(",", "."))
    lista_celsius.append(graus_celsius)

# Checa se o usuário digitou pelo menos uma temperatura antes de fazer as contas
if len(lista_celsius) > 0:

    # 2. Converte as temperaturas da lista Celsius para a nova lista Fahrenheit
    for c in lista_celsius:
        f = (c * 1.8) + 32  # Fórmula de conversão
        lista_fahrenheit.append(f)

    # 3. Calcule as médias de ambas as temperaturas
    # Média = Soma de todos os itens dividida pela quantidade de itens
    media_celsius = sum(lista_celsius) / len(lista_celsius)
    media_fahrenheit = sum(lista_fahrenheit) / len(lista_fahrenheit)

    # Exibe os resultados na tela
    print("\n--- Relatório de Temperaturas ---")
    print(f"Lista em Celsius: {lista_celsius}")
    print(f"Lista em Fahrenheit: {lista_fahrenheit}")
    print(f"Média em Celsius: {media_celsius:.2f}°C")
    print(f"Média em Fahrenheit: {media_fahrenheit:.2f}°F")

else:
    print("\nNenhuma temperatura foi cadastrada.")