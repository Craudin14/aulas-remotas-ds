# 1. Pergunta o nome e guarda na variável 'nome'
nome = input("Qual é o seu nome? ")

# 2. Pergunta a idade e guarda na variável 'idade_texto'
idade_texto = input("Qual é a sua idade? ")

# 3. Converte a idade de texto para número inteiro
idade_numero = int(idade_texto)

# 4. Verifica se é maior ou menor de idade
if idade_numero >= 18:
    print(f"Olá, {nome}, você é maior de idade.")
else:
    print(f"Olá, {nome}, você é menor de idade.")