# Explicação dos Erros Encontrados no Código debug.py

## Código Original (Com Erros)

```python
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input(Preço do item 1? ))  # ERRO 1

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))  # ERRO 2
desconto = subtotal * (desconto_cupom / 100)  # ERRO 3

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(" Item 2:        R$ {total_item2:.2f}")  # ERRO 4
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")  # ERRO 5

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```

---

## Erros Identificados e Correções

### ERRO 1: String sem aspas (Linha 5)

**Código com erro:**
```python
item1 = float(input(Preço do item 1? ))
```

**Problema:** A string de prompt está sem aspas, causando `NameError`

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### ERRO 2: Input retornando string (Linha 24)

**Código com erro:**
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

**Problema:** O `input()` retorna uma string, mas precisa ser usado em cálculos matemáticos

**Correção:**
```python
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

---

### ERRO 3: Cálculo com string (Linha 25)

**Código com erro:**
```python
desconto = subtotal * (desconto_cupom / 100)
```

**Problema:** Como `desconto_cupom` era string, a divisão causava erro de tipo

**Correção:** Corrigido ao converter o input para float no ERRO 2

---

### ERRO 4: F-string malformada (Linha 34)

**Código com erro:**
```python
print(" Item 2:        R$ {total_item2:.2f}")
```

**Problema:** Falta o prefixo `f` antes das aspas, então as variáveis não são interpoladas

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### ERRO 5: Indentação incorreta (Linha 39)

**Código com erro:**
```python
if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Problema:** O `print` do desconto está fora do bloco `if` devido à indentação incorreta

**Correção:**
```python
if desconto_cupom > 0: 
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

## Resumo dos Erros

| # | Linha | Tipo de Erro | Descrição |
|---|-------|--------------|-----------|
| 1 | 5 | Sintaxe | String sem aspas no input |
| 2 | 24 | Tipo | Input não convertido para float |
| 3 | 25 | Tipo | Cálculo com string (consequência do erro 2) |
| 4 | 34 | Sintaxe | F-string sem prefixo `f` |
| 5 | 39 | Indentação | Print fora do bloco if |

---

## Código Corrigido

```python
# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0: 
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```