#Faça um programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever:

#F - Feminino
#M - Masculino
#Sexo Inválido.
# Programa para verificar o sexo a partir de uma letra digitada

letra = input("Digite F para Feminino ou M para Masculino: ")

letra = letra.upper()

if letra == "F":
    print("F - Feminino")
elif letra == "M":
    print("M - Masculino")
else:
    print("Sexo Inválido.")
