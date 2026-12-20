def ler_valor(mensagem):
    entrada = input(mensagem).strip()
    return float(entrada) if entrada else None