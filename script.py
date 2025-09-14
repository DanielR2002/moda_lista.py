def determina_moda(lista):
    if not lista:
        return None

    max_contagem = 0
    moda = lista[0]

    for i in range(len(lista)):
        elemento_atual = lista[i]
        contagem = 0

        for j in range(len(lista)):
            if lista[j] == elemento_atual:
                contagem += 1

        if contagem > max_contagem:
            max_contagem = contagem
            moda = elemento_atual

    return moda



lista = [1, 3, 2, 1, 5, 4]
print(determina_moda(lista))
