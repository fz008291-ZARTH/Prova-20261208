import csv

altura = []

with open("hw_25000.csv" "r", encoding="utf-8", newline="") as arquivo:
    leitor = csv.DictReader(arquivo)

    for linha in leitor:
        altura.append
        "altura": float(linha["altura"]),
        "peso": float(linha["peso"])

menor_valor = min(altura)
maior_valor = max(altura)
media_altura = (altura)
print(f"Amenor altura é: {menor_valor:.2f}")
print(f"A maior altura é: {maior_valor:.2f}")