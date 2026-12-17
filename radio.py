def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    codigo = codigo.strip().upper()

    for faixa in faixa:
        if faixa["codigo"] == codigo:
            return faixa
    return None

def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    total = 0
    for faixa in faixas:
        if not faixa ["tocada"]:
            total += faixa ["minutos"]
    return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    codigo = texto.strip().upper()

    if not codigo:
        return "vazio"

    faixa = localizar (faixas, codigo)

    if faixa is None: 
        return "inexistente"

    if faixa["tocada"]:
        return "repetida" 

    faixa ["tocada"] = True 
    return "ok"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#quando busca compara faixa ["codigo"] == codigo. entao A7 E A8 é identificadas separadas mesmo com o mesmo titulo
#

# 2. Total após o primeiro envio e motivo:
#primeiro envio é d8. o strip tira os espaços e upper transforma o codigo em d8, e essa faixa tem 2 minutos e ainda nao tocou, o total inicial é 3 + 4 = 7 minutos
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#se usasse o titulo "Maré" e marcasse a primeira sequencia seria marcada A7 que tem os 3 m inutos ao invés de D8, e sobraria 2 + 4 = 6 minutos D8 e C5
