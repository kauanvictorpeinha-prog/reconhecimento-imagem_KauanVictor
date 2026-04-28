def calcular_estatisticas(lista_numeros):
    """
    Calcula estatísticas básicas de uma lista de números.
    
    Args:
        lista_numeros: Lista de números inteiros ou floats
        
    Returns:
        Tupla contendo: (total, media, maximo, minimo)
    """
    # Calcula o total usando a função built-in sum()
    total = sum(lista_numeros)
    
    # Calcula a média
    media = total / len(lista_numeros)
    
    # Encontra o maior valor
    maximo = max(lista_numeros)
    
    # Encontra o menor valor
    minimo = min(lista_numeros)
    
    return total, media, maximo, minimo


# Lista de números para análise
numeros = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]

# Chama a função e desempacota os resultados
total, media, maior, menor = calcular_estatisticas(numeros)

# Imprime os resultados
print("total:", total)
print("media:", media)
print("maior:", maior)
print("menor:", menor)