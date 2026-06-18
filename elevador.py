andares_validos = [-2, -1, 0, 1, 2, 3, 4]


def ler_andar(prompt):
    while True:
        try:
            andar = int(input(prompt))
        except ValueError:
            print("Digite um número inteiro válido.")
            continue
        if andar in andares_validos:
            return andar
        print(f"Andar inválido. Use um dos andares: {andares_validos}")


elevador1 = ler_andar("Digite o andar atual do elevador 1: ")
elevador2 = ler_andar("Digite o andar atual do elevador 2: ")
pessoa1_origem = ler_andar("Digite o andar em que a primeira pessoa está: ")
pessoa1_destino = ler_andar("Digite o andar para onde a primeira pessoa quer ir: ")
pessoa2_origem = ler_andar("Digite o andar em que a segunda pessoa está: ")
pessoa2_destino = ler_andar("Digite o andar para onde a segunda pessoa quer ir: ")
chamadas = [
    {"origem": pessoa1_origem, "destino": pessoa1_destino, "nome": "Pessoa 1"},
    {"origem": pessoa2_origem, "destino": pessoa2_destino, "nome": "Pessoa 2"},
]


def escolher_elevador(andar_chamado, pos1, pos2):
    distancia1 = abs(pos1 - andar_chamado)
    distancia2 = abs(pos2 - andar_chamado)
    if distancia1 <= distancia2:
        return 1
    return 2

print("\nAndares válidos:", andares_validos)
print(f"Elevador 1 está no andar {elevador1}")
print(f"Elevador 2 está no andar {elevador2}\n")
print(f"Pessoa 1 está no andar {pessoa1_origem} e quer ir para o andar {pessoa1_destino}")
print(f"Pessoa 2 está no andar {pessoa2_origem} e quer ir para o andar {pessoa2_destino}\n")

for pedido in chamadas:
    chamada = pedido["origem"]
    escolhido = escolher_elevador(chamada, elevador1, elevador2)
    print(f"{pedido['nome']} chamou no andar {chamada}: elevador {escolhido} atende.")
    if escolhido == 1:
        elevador1 = chamada
    else:
        elevador2 = chamada

    print(f"Elevador {escolhido} chegou ao andar {chamada} para buscar {pedido['nome'].lower()}.")
    if escolhido == 1:
        elevador1 = pedido["destino"]
    else:
        elevador2 = pedido["destino"]

    print(f"{pedido['nome']} entra no elevador {escolhido} e vai para o andar {pedido['destino']}.")
    print()

print("Posição final dos elevadores:")
print(f"Elevador 1: andar {elevador1}")
print(f"Elevador 2: andar {elevador2}")