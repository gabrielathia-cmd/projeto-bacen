# M = C × (1 + i)^t + P × [((1 + i)^t − 1) / i] 
# a = C (capital inicial), b = P (aporte mensal)
# c = i (taxa mensal em decimal), d = t (meses)

def montante(a, b, c, d):
    e = a * (1 + c) ** d + b * (((1 + c) ** d - 1) / c)
    return e


#C + P × t

def investido(a,b,c):
    m = a + b * c
    return m 


def ganho_juros (montante,investido):
    ganho_juros = montante - investido 
    return ganho_juros