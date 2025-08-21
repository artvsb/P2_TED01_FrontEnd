h = []
g = []
alturas_M = []

numero_pessoas = 15
numero_homem = 0
numero_mulher = 0

for i in range(numero_pessoas):
    altura = float(input("Qual a sua altura em metros? \n"))
    h.append(altura)

    genero = input('Qual o seu gênero? Digite "M" para Masculino e "F" para Feminino: \n')

    if (genero == 'M' or genero == 'F'):
        g.append(genero)
    else:
        while (genero != 'M' and genero != 'F'):
            print(f'{genero} não é uma resposta válida! \n')
            genero = input('Qual o seu gênero? Digite "M" para Masculino e "F" para Feminino: \n')
    
    if genero == 'M':
        alturas_M.append(altura)

k = max(h)
l = min(h)
numero_homem = g.count('M')
numero_mulher = g.count('F')

print(f'A maior altura foi {k}, a menor foi {l}. \n')
print(f'O número de homens foi de {numero_homem}, e o de mulheres foi de {numero_mulher}. \n')
    
if len(alturas_M) > 0:
    media = (sum(alturas_M)) / len(alturas_M)    
    print(f'A média da altura dos homens foi de {media:.2f}. \n')
