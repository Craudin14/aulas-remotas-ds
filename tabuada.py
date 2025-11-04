# 1. Pede um número e converte para inteiro
numero_str = input("Digite um número para ver a tabuada: ")
numero = int(numero_str)

print(f"--- Tabuada do {numero} ---")

# 2. Cria o loop de 1 a 10
for i in range(1, 11):
    # 3. Calcula o resultado da multiplicação
    resultado = numero * i

    # 4. Imprime a tabuada formatada
    print(f"{numero} x {i} = {resultado}")