def maximo_manual(lista):
    if len(lista) == 0:
        return None

    maximo = lista[0]

    for num in lista:
        if num > maximo:
            maximo = num

    return maximo


def minimo_manual(lista):
    if len(lista) == 0:
        return None

    minimo = lista[0]

    for num in lista:
        if num < minimo:
            minimo = num

    return minimo


# Leer 8 números
numeros = []

for i in range(8):
    valor = int(input(f"Número {i + 1}: "))
    numeros.append(valor)

# Usando funciones integradas
mayor_builtin = max(numeros)
menor_builtin = min(numeros)

# Usando funciones manuales
mayor_manual = maximo_manual(numeros)
menor_manual = minimo_manual(numeros)

# Mostrar resultados
print("\nLista:", numeros)
print("Mayor (función max):", mayor_builtin)
print("Menor (función min):", menor_builtin)
print("Mayor (manual):", mayor_manual)
print("Menor (manual):", menor_manual)