import random
cartas_jogador = []
cartas_dealer = []
soma_jogador = 0
soma_dealer = 0
simnao = ['S', 'N']
baralho = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10,]


def soma(cartas):
    return sum(cartas)


def inicio():
    carta_1_jogador = random.choice(baralho)
    carta_2_jogador = random.choice(baralho)
    cartas_jogador.append(carta_1_jogador)
    cartas_jogador.append(carta_2_jogador)
    carta_1_dealer = random.choice(baralho)
    carta_2_dealer = random.choice(baralho)
    cartas_dealer.append(carta_1_dealer)
    cartas_dealer.append(carta_2_dealer)
    print(f'Cartas jogador: {cartas_jogador}')
    print(f'Cartas dealer: {cartas_dealer[1]}, ?')


inicio()
while True:
    decisao = int(input('Gostaria de mais uma carta? (1.sim / 2. nao): '))
    if decisao not in (1, 2):
        print('Digite uma opcao valida')
        continue
    if decisao == 1:
        cartas_jogador.append(random.choice(baralho))
        soma_jogador = soma(cartas_jogador)
        print(f'{cartas_jogador} = {soma_jogador}')
        if soma_jogador > 21:
            print('GAME OVER')
            break
        elif soma_jogador == 21:
            break
    else:
        soma_jogador = soma(cartas_jogador)
        break
if soma_jogador <= 21:
    while True:
        soma_dealer = soma(cartas_dealer)
        if soma_dealer < 17:
            cartas_dealer.append(random.choice(baralho))
            soma_dealer = soma(cartas_dealer)
            print(f'Jogador: {cartas_jogador} = {soma_jogador}')
            print(f'Dealer: {cartas_dealer} = {soma_dealer}')
        else:
            break
print(f'\n=== RESULTADO FINAL ===')
print(f'Jogador: {cartas_jogador} = {soma_jogador}')
print(f'Dealer: {cartas_dealer} = {soma_dealer}')
print('='*25)
if soma_jogador > 21:
    print('Game Over')
elif soma_dealer > 21:
    print('Voce ganhou')
elif soma_jogador > soma_dealer:
    print('Voce ganhou')
elif soma_dealer > soma_jogador:
    print('Game Over')
else:
    print('Empate')
