print("Programa para apresentar valor de compra")
print()
valor_com = 0
valor_final = 0
valor = float(input("Informe o valor da compra: "))
meio = float(input("Informe o meio de pagamento, 1 para pagamento com PIX ou dinheiro, 2 para pagamento a vista no catão, 3 para pagamento parcelado em até 3 vezes e 4 para pagamento parcelado e 4 vezes ou mais: "))

if meio == 1:
    valor_com = valor*(10/100)
    valor_final = valor - valor_com
elif meio == 2:
    valor_com = valor*(5/100)
    valor_final = valor - valor_com
elif meio == 3:
    valor_final += valor
elif meio == 4:
    valor_com = valor*(15/100)
    valor_final = valor + valor_com 

valor_final = valor
print(f"O valor total da compra é: {valor_final:.2f}")
