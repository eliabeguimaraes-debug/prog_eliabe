"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    """Uma unica passagem completa da esquerda para a direita, trocando
    vizinhos fora de ordem. Devolve uma copia; nao altera a entrada."""
    copia = list(lista)
    for i in range(len(copia) - 1):
        if copia[i] > copia[i + 1]:
            copia[i], copia[i + 1] = copia[i + 1], copia[i]
    return copia


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
    copia = list(lista)
    n = len(copia)
    comparacoes = 0
    trocas = 0

    for i in range(n - 1):
        trocou = False
        for j in range(n - 1 - i):
            comparacoes += 1
            if copia[j] > copia[j + 1]:
                copia[j], copia[j + 1] = copia[j + 1], copia[j]
                trocas += 1
                trocou = True
        if not trocou:
            break

    return copia, comparacoes, trocas


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
    copia = list(lista)
    n = len(copia)
    comparacoes = 0
    trocas = 0

    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            comparacoes += 1
            if copia[j] < copia[menor]:
                menor = j
        if menor != i:
            copia[i], copia[menor] = copia[menor], copia[i]
            trocas += 1

    return copia, comparacoes, trocas


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    copia = list(lista)
    for i in range(1, len(copia)):
        atual = copia[i]
        j = i - 1
        while j >= 0 and copia[j] > atual:
            copia[j + 1] = copia[j]
            j -= 1
        copia[j + 1] = atual
    return copia


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    if len(lista) <= 1:
        return list(lista)

    pivo = lista[0]
    menores = []
    iguais = []
    maiores = []

    for x in lista:
        if x < pivo:
            menores.append(x)
        elif x == pivo:
            iguais.append(x)
        else:
            maiores.append(x)

    return quicksort(menores) + iguais + quicksort(maiores)


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    """True se a sequencia for igual de tras para frente. Maiusculas e
    espacos contam."""
    inicio = 0
    fim = len(texto) - 1

    while inicio < fim:
        if texto[inicio] != texto[fim]:
            return False
        inicio += 1
        fim -= 1

    return True


def par_que_soma(lista, alvo):
    """Lista JA ORDENADA. Dois indices distintos cuja soma e alvo, ou
    (-1, -1). Use dois indices, sem laco dentro de laco."""
    inicio = 0
    fim = len(lista) - 1

    while inicio < fim:
        soma = lista[inicio] + lista[fim]
        if soma == alvo:
            return (inicio, fim)
        if soma < alvo:
            inicio += 1
        else:
            fim -= 1

    return (-1, -1)


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    if not lista:
        return []

    sem_repetidos = [lista[0]]
    for x in lista[1:]:
        if x != sem_repetidos[-1]:
            sem_repetidos.append(x)
    return sem_repetidos


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    soma = sum(lista[:k])
    maior = soma

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]
        if soma > maior:
            maior = soma

    return maior


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    soma = sum(lista[:k])
    total = 0
    if soma > limite:
        total += 1

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]
        if soma > limite:
            total += 1

    return total


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    contagem = {}
    for x in lista:
        if x in contagem:
            contagem[x] += 1
        else:
            contagem[x] = 1
    return contagem


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    contagem = conta_frequencias(lista)
    vencedor = lista[0]

    for x in lista:
        if contagem[x] > contagem[vencedor]:
            vencedor = x

    return vencedor


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    contagem = conta_frequencias(lista)
    for x in lista:
        if contagem[x] == 1:
            return x
    return None
