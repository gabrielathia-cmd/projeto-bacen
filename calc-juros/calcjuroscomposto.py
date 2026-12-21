# a = C (capital inicial), b = P (aporte mensal)
# c = i (taxa mensal em decimal), d = t (meses)
#C + P × t

from calc import montante
from calc import investido
from calc import ganho_juros


while True: 
    try:
        capital_inicial = float(input("Capital inicial: "))

        aporte_mensal = float(input("Aporte mensal: "))

        taxa_juros = float(input("Taxa de juros (0-100%): ")) 
        taxa_decimal = taxa_juros / 100 

        periodo = int(input("Tempo (meses): "))

        montantecalculo = montante(capital_inicial, aporte_mensal, taxa_decimal, periodo)
        bolso  = investido(capital_inicial, aporte_mensal, periodo)
        somente_juros = ganho_juros(montantecalculo,bolso)


        texto = f"""
        {50 * "="}

        Montante que voce investiu R$: {bolso:,.2f}

        Montando que voce acumulou R$: {montantecalculo:,.2f}

        Total ganha com os juros  R$: {somente_juros:,.2f}

        {50 * "="}
        """.replace(",", "X").replace(".", ",").replace("X", ".")
        print(texto)    

        continuar = input("Deseja continuar?: \n") 
        continuar.lower()  
        if continuar.startswith("s") or continuar.startswith("S"): 
            continue
        else: 
            break            

    except ValueError:
        print("Apenas numeros!!")        