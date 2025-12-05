notas = []

for num in range(5):
    num = float(input('informe a nota: '))
    notas.append(num)

print(notas)

for num in notas:
    if num >= 7:
        print('APROVADO')
    else:
        print('REPROVADO')


