#para o TED:
# Fazer um programa indicando dados de 15 pessoas como:
# Nome do usuário, gênero e altura.
# apos apresente os seguintes resultados:

#  A maior e a menor altura do grupo;
#  A média de altura das pessoas do gênero Masculino;
#  O número de pessoas do gênero Feminino.

alturas = []
generos = []

soma_masculino = 0
qtd_masculino = 0

for i in range(15):
    altura = float(input("Digite a altura da pessoa: "))
    genero = input("Digite o genero da pessoa: ").strip().upper()

    alturas.append(altura)
    generos.append(genero)

maior_altura = max(alturas)
menor_altura = min(alturas)

for i in range(len(generos)):
    if generos[i] == 'M':
        soma_masculino += alturas[i]
        qtd_masculino += 1

media_masculino = soma_masculino / qtd_masculino if qtd_masculino > 0 else 0
qtd_fem = generos.count('F')

print("\nResultados:")
print(f"A maior altura do grupo: {maior_altura:.2f} m")
print(f"A menor altura do grupo: {menor_altura:.2f} m")
print(f"A média de altura dos homens: {media_masculino:.2f} m")
print(f"O numero de mulheres no grupo: {qtd_fem}")







