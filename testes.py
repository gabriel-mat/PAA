from skyline import skyline, Edificio

testes = [
    # 0. Exemplo fornecido
    {
        "nome": "Teste 00 - Exemplo",
        "entrada": "testes/entrada.txt",
        "saida_esperada": "testes/saida_esperada.txt"
    },
    # 1. Entrada vazia
    {
        "nome": "Teste 01 - Entrada vazia",
        "entrada": "testes/entrada1.txt",
        "saida_esperada": "testes/saida_esperada1.txt"
    },
    # 2. Um unico edificio
    {
        "nome": "Teste 02 - Um único edifício",
        "entrada": "testes/entrada2.txt",
        "saida_esperada": "testes/saida_esperada2.txt"
    },
    # 3. Edificios separados
    {
        "nome": "Teste 03 - Edifícios separados",
        "entrada": "testes/entrada3.txt",
        "saida_esperada": "testes/saida_esperada3.txt"
    },
    # 4. Sobreposicao parcial
    {
        "nome": "Teste 04 - Sobreposição parcial",
        "entrada": "testes/entrada4.txt",
        "saida_esperada": "testes/saida_esperada4.txt"
    },
    # 5. Edificio contido em outro
    {
        "nome": "Teste 05 - Edifício contido em outro",
        "entrada": "testes/entrada5.txt",
        "saida_esperada": "testes/saida_esperada5.txt"
    },
    # 6. Mesma altura
    {
        "nome": "Teste 06 - Mesma altura",
        "entrada": "testes/entrada6.txt",
        "saida_esperada": "testes/saida_esperada6.txt"
    },
    # 7. Mesmo inicio ou mesmo fim
    {
        "nome": "Teste 07 - Mesmo início ou mesmo fim",
        "entrada": "testes/entrada7.txt",
        "saida_esperada": "testes/saida_esperada7.txt"
    },
    # 8. Comeca onde outro termina
    {
        "nome": "Teste 08 - Começa onde outro termina",
        "entrada": "testes/entrada8.txt",
        "saida_esperada": "testes/saida_esperada8.txt"
    },
    # 9. Edificios repetidos
    {
        "nome": "Teste 09 - Edifícios repetidos",
        "entrada": "testes/entrada9.txt",
        "saida_esperada": "testes/saida_esperada9.txt"
    },
    # 10. Ordem embaralhada
    {
        "nome": "Teste 10 - Ordem embaralhada",
        "entrada": "testes/entrada10.txt",
        "saida_esperada": "testes/saida_esperada10.txt"
    },
    # 11. Ordem decrescente
    {
        "nome": "Teste 11 - Ordem decrescente",
        "entrada": "testes/entrada11.txt",
        "saida_esperada": "testes/saida_esperada11.txt"
    },
]

def ler_edificios(arquivo):
    edificios = []

    with open(arquivo, 'r') as f:
        n = int(f.readline())

        for linha in f:
            e, h, d = map(int, linha.split())
            edificios.append(Edificio(e, h, d))

    return edificios

def ler_saida(arquivo):
    pares = []

    with open(arquivo, 'r') as f:
        k = int(f.readline())

        for linha in f:
            x, h = map(int, linha.split())
            pares.append((x, h))

    return k, pares

def verificar_silhueta(pares):
    erros = []

    # Verifica se as coordenadas x estão em ordem estritamente crescente
    for i in range(1, len(pares)):
        if pares[i][0] <= pares[i - 1][0]:
            erros.append("Coordenadas x não estão em ordem crescente.")

    # Verifica se não existem alturas consecutivas iguais
    for i in range(1, len(pares)):
        if pares[i][1] == pares[i - 1][1]:
            erros.append("Existem pares consecutivos com a mesma altura.")

    # Verifica as alturas inicial e final, quando a silhueta não é vazia
    if pares:
        if pares[0][1] <= 0:
            erros.append("A primeira altura não é positiva.")

        if pares[-1][1] != 0:
            erros.append("A última altura não é zero.")

    return erros


for teste in testes:
    edificios = ler_edificios(teste["entrada"])
    k_esperado, esperado = ler_saida(teste["saida_esperada"])

    resultado = skyline(edificios)
    pares = resultado.pares

    erros = verificar_silhueta(pares)

    # Verifica a quantidade de pares
    if len(pares) != k_esperado:
        erros.append("Quantidade de pares diferente da esperada.")

    # Verifica se os pares correspondem à saída esperada
    if pares != esperado:
        erros.append("Pares diferentes da saída esperada.")

    if erros:
        print(f'{teste["nome"]}: FALHOU')

        for erro in erros:
            print(f"  - {erro}")

        print("Esperado:", esperado)
        print("Obtido:  ", pares)

    else:
        print(f'{teste["nome"]}: OK')