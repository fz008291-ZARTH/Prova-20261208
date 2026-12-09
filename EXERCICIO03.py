print("Programa para mostrar 10 números")
print()

numeros = []

for i in range(12):
    numero = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(numero)

print()
for numero in(numeros):
    print(numero)