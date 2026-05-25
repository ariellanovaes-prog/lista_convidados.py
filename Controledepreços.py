# O .replace(",", ".") muda a vírgula por ponto antes de converter para float
precos = [
    float(input("Digite o 1º preço: R$ ").replace(",", ".")),
    float(input("Digite o 2º preço: R$ ").replace(",", ".")),
    float(input("Digite o 3º preço: R$ ").replace(",", ".")),
    float(input("Digite o 4º preço: R$ ").replace(",", ".")),
    float(input("Digite o 5º preço: R$ ").replace(",", "."))
]

maior_preco = max(precos)
print(f"\nO maior preço é: R$ {maior_preco:.2f}")

menor_preco = min(precos)
print(f"O menor preço é: R$ {menor_preco:.2f}")
