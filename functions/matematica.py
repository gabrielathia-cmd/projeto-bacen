def juros_sobre_juros(montante=None, capital=None, taxa=None, tempo=None):
    decisor_juros_sobre_juros(wrap_juros_sobre_juros([montante, capital, taxa, tempo]))
    montante = capital * (1 + taxa)** tempo
    print(f"Juros: {montante - capital}\'\nMontante Final: {montante}")


def wrap_juros_sobre_juros(wrap: list):
    return {
        "montante": wrap[0],
        "capital": wrap[1],
        "taxa": wrap[2],
        "juros": wrap[3],
    }


def decisor_juros_sobre_juros(informacoes: dict):
    for linha in informacoes:
        if informacoes[linha] is not None:
            print(f"{linha}: {informacoes[linha]}")