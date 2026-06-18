# Sistema de Seleção de Elevadores

## Descrição

Um programa em Python que simula um sistema de seleção automática de elevadores. O sistema escolhe o elevador mais próximo para atender a uma chamada em um andar específico.

## Funcionalidades

- ✅ Validação de andares válidos (de -2 a 4)
- ✅ Entrada interativa para posição inicial dos elevadores
- ✅ Seleção automática do elevador mais próximo
- ✅ Atualização da posição dos elevadores após atender chamadas
- ✅ Relatório final das posições dos elevadores

## Andares Válidos

O edifício possui os seguintes andares:
- Garagem: -2, -1
- Térreo: 0
- Andares: 1, 2, 3, 4

## Como Usar

### Requisitos
- Python 3.x

### Executar o Programa

```bash
python python1.py
```

### Exemplo de Execução

```
Digite o andar do elevador 1: 0
Digite o andar do elevador 2: 3

Andares válidos: [-2, -1, 0, 1, 2, 3, 4]
Elevador 1 está no andar 0
Elevador 2 está no andar 3

Chamada no andar 0: elevador 1 atende.
Chamada no andar 3: elevador 2 atende.

Posição final dos elevadores:
Elevador 1: andar 0
Elevador 2: andar 3
```

## Funcionamento

1. O programa solicita a posição inicial dos dois elevadores
2. Para cada chamada, calcula a distância de cada elevador até o andar chamado
3. Seleciona o elevador mais próximo (critério de desempate: elevador 1)
4. Atualiza a posição do elevador selecionado
5. Exibe o resultado final das posições

## Estrutura do Código

- **andares_validos**: Lista de andares disponíveis no edifício
- **ler_andar()**: Função que valida e lê a entrada do usuário
- **escolher_elevador()**: Função que calcula qual elevador deve atender a chamada
- **chamadas**: Lista de andares com chamadas pendentes

## Autor

Sistema desenvolvido para fins educacionais.

## Licença

Uso livre para fins educacionais.
