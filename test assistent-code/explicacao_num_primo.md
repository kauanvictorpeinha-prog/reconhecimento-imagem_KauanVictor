# Explicação Linha a Linha do Código Python

## Código Analisado

```python
def verificar_primo(n):
    """
    Verifica se um número é primo.
    
    Args:
        n: Número inteiro a ser verificado
    
    Returns:
        True se o número for primo, False caso contrário
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True


# Testes
if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 17, 18, 19, 20, 100]
    
    for num in numeros:
        resultado = verificar_primo(num)
        print(f"{num} é primo? {resultado}")
```

---

## Explicação Detalhada

### Linha 1: `def verificar_primo(n):`
- Define uma função chamada `verificar_primo` que recebe um parâmetro `n`
- Esta é a função principal que verifica se um número é primo

### Linhas 2-10: Docstring
- Documentação da função em formato docstring
- Explica o propósito da função, seus argumentos e retorno
- **Args**: descreve o parâmetro `n` (número inteiro)
- **Returns**: descreve o valor retornado (True ou False)

### Linha 12: `if n < 2:`
- Verifica se o número é menor que 2
- Números menores que 2 não são primos por definição

### Linha 13: `return False`
- Retorna False se a condição anterior for verdadeira
- Números 0 e 1 não são primos

### Linha 14: `if n == 2:`
- Verifica se o número é exatamente 2
- O número 2 é o único número primo par

### Linha 15: `return True`
- Retorna True se o número for 2
- 2 é primo por definição

### Linha 16: `if n % 2 == 0:`
- Verifica se o número é divisível por 2 (número par)
- Usa o operador módulo (%) que retorna o resto da divisão

### Linha 17: `return False`
- Retorna False se o número for par (exceto o 2)
- Todos os outros números pares não são primos

### Linha 19: `for i in range(3, int(n ** 0.5) + 1, 2):`
- Loop que percorre números ímpares de 3 até a raiz quadrada de n
- `n ** 0.5` calcula a raiz quadrada de n
- `int()` converte o resultado para inteiro
- `range(3, ..., 2)` gera apenas números ímpares (step de 2)
- **Otimização**: não é necessário verificar divisores acima da raiz quadrada

### Linha 20: `if n % i == 0:`
- Verifica se o número `n` é divisível pelo contador `i`
- Se for divisível, significa que `n` tem um divisor além de 1 e ele mesmo

### Linha 21: `return False`
- Retorna False se encontrar um divisor
- O número não é primo

### Linha 23: `return True`
- Retorna True se o loop terminar sem encontrar divisores
- O número é primo

### Linha 26: `# Testes`
- Comentário indicando a seção de testes

### Linha 27: `if __name__ == "__main__":`
- Bloco que executa apenas quando o arquivo é rodado diretamente
- Evita que o código de teste execute se o arquivo for importado como módulo

### Linha 28: `numeros = [1, 2, 3, 4, 5, 17, 18, 19, 20, 100]`
- Cria uma lista com números para testar a função
- Inclui números primos (2, 3, 5, 17, 19) e não primos

### Linha 30: `for num in numeros:`
- Loop que itera sobre cada número da lista

### Linha 31: `resultado = verificar_primo(num)`
- Chama a função `verificar_primo` para cada número
- Armazena o resultado na variável `resultado`

### Linha 32: `print(f"{num} é primo? {resultado}")`
- Imprime o resultado formatado
- Usa f-string para interpolação de variáveis
- Mostra o número e se é primo (True/False)

---

## Resumo do Algoritmo

1. **Números menores que 2** → Não são primos
2. **Número 2** → É primo (único número primo par)
3. **Números pares** → Não são primos
4. **Números ímpares** → Verifica divisores apenas até a raiz quadrada
5. **Se nenhum divisor for encontrado** → É primo

---

## Complexidade

- **Tempo**: O(√n) - devido à verificação apenas até a raiz quadrada
- **Espaço**: O(1) - usa apenas variáveis de tamanho fixo