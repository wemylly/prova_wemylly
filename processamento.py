def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    # 1. Substitua o pass pela sua validação.
    validar_texto = texto.strip()

    if validar_texto == "":
        return None , "campo vazio"

    try:
        quantidade = int(validar_texto)
    except ValueError:
        return None ,"a quantidade deve ser um número inteiro"

    if not 1 <= quantidade <=8:
        return None, "o limite deve ser de 1 a 8 "

    return (validar_texto,None)




def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    # 2. Substitua o pass pela sua consulta.
    oficinasA = []

    for oficina in oficinas :
        if oficina['aberta'] == True :
            if tamanho <= oficina['vagas']:
                oficinasA.append(oficina)
    return oficinasA



# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#    for oficina in oficinas :
#        if oficina['aberta'] == True :
#            if tamanho <= oficina['vagas']:
#                oficinasA.append(oficina)

# Robótica e Cinema para um grupo de 4 pessoas:
# pois robótica tem 4 vagas e está aberta, então aceita essa quantidade , já 
# cinema esta fechado . sendo visível aqui :
#    {"nome": "Robótica", "aberta": True, "vagas": 4},
#    {"nome": "Cinema", "aberta": False, "vagas": 8},
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#  poderia fazer filtrando somente os que tem 5 vagas e estão abertos
