def conta_frequencias(lista):
    frequencias = {}
    for item in lista:
        frequencias[item] = frequencias.get(item, 0) + 1
    return frequencias


def hash_soma(palavra, tamanho):
    soma_caracteres = sum(ord(caractere) for caractere in palavra)
    return soma_caracteres % tamanho


def gavetas_com_colisao(palavras, tamanho):
    tabela = [[] for _ in range(tamanho)]
    
    for palavra in palavras:
        indice = hash_soma(palavra, tamanho)
        tabela[indice].append(palavra)
        
    return tabela


def mais_frequente(lista):
    if not lista:
        return None
        
    frequencias = conta_frequencias(lista)
    return max(frequencias, key=frequencias.get)
