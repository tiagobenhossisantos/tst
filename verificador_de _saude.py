peso = float(input("Digite aqui seu peso: "))
altura = float(input("Digite aqui sua altura: "))
imc = peso / (altura ** 2)
print(imc)
if imc < 18.5 :
    print("Abaixo do peso")
elif imc >= 18.5 and imc <24.9:
    print("Peso ideal")
elif imc >= 25 and imc <29.9:
    print("Sobrepeso")
else :
    print("Obesidade")