import math

def juros_sobre_juros(montante=None, capital=None, taxa=None, tempo=None):
    decisor_juros_sobre_juros(wrap_juros_sobre_juros([montante, capital, taxa, tempo]))

def wrap_juros_sobre_juros(wrap: list):
    return {
        "montante": wrap[0],
        "capital": wrap[1],
        "taxa": wrap[2],
        "tempo": wrap[3],
    }


def decisor_juros_sobre_juros(informacoes: dict):
    trava_excecao = False
    condicional = ""
    for linha in informacoes:

        if informacoes[linha] is not None:
            continue
        
        if trava_excecao:
            raise ValueError("Não pode ter mais de um valor vazios na conta!")

        trava_excecao = True
        condicional = linha
        print(f"condicional: {condicional}")

    if not trava_excecao:
        raise ValueError("Pelo menos tem que ter 1 valor a descobrir")

    decisor_funcao(condicional, informacoes)
    

def decisor_funcao(linha: str, dicionario:dict):
    if linha == "montante":
        sem_montante(dicionario)
    elif linha == "capital":
        sem_capital(dicionario)
    elif linha == "taxa":
        sem_taxa(dicionario)
    elif linha == "tempo":
        sem_tempo(dicionario)



def sem_montante(dicionario: dict):
    montante = dicionario["capital"] * (1 + dicionario["taxa"])** dicionario["tempo"]
    print(f"Montante Final: {montante}")


def sem_capital(dicionario: dict):
    capital = dicionario["montante"] / (1 + dicionario["taxa"])** dicionario["tempo"]
    print(f"Capital Inicial: {capital}")


def sem_taxa(dicionario: dict):
    taxa = (dicionario["montante"] / dicionario["capital"]) ** (1/dicionario["tempo"]) - 1
    print(f"Taxa: {taxa}")

def sem_tempo(dicionario: dict):
    tempo = math.log(dicionario["montante"]/ dicionario["capital"]) / math.log(1 + dicionario["taxa"])
    print(f"Tempo: {tempo}")