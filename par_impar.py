inicio = input('Digite o número inicial: ') 

while not inicio.isdigit():
    inicio = input('Digite apenas números. Digite o número inicial: ')
inicio_int = int(inicio)

fim = input('Digite o número final: ')
while not fim.isdigit():
    fim = input('Digite apenas números. Digite o número final: ')
fim_int = int(fim)


par = 0
impar = 0

for i in range(inicio_int, fim_int + 1):
    if i % 2 == 0:
        par += 1
    else:
        impar += 1

print(f'De {inicio_int} a {fim_int} temos {par} números par e {impar} números impar.')


