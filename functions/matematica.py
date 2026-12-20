def juros_sobre_juros(montante=None, capital=None, taxa=None, tempo=None):
    dicionario = decisor_juros_sobre_juros(wrap_juros_sobre_juros([montante, capital, taxa, tempo]))
    montante = dicionario["capital"] * (1 + dicionario["taxa"])** dicionario["tempo"]
    print(f"Juros: {montante - dicionario["capital"]}\nMontante Final: {montante}")


def wrap_juros_sobre_juros(wrap: list):
    return {
        "montante": wrap[0],
        "capital": wrap[1],
        "taxa": wrap[2],
        "tempo": wrap[3],
    }


def decisor_juros_sobre_juros(informacoes: dict):
    trava_excecao = False
    for linha in informacoes:
        if informacoes[linha] is not None:
            print(f"{linha}: {informacoes[linha]}")
            continue
        
        if trava_excecao:
            raise ValueError("Não pode ter mais de um valor vazios na conta!")
        
        print(f"Só uma vez, né?")

        trava_excecao = True

    return informacoes


# def sem_montante(dicionario: dict):
