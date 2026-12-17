def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()
    if texto == "":
        return None, 'Texto vazio'
    if texto:
        try: 
            texto = int(texto)
        except ValueError:
            return None, 'O número deve ser inteiro'
    if texto <1 or texto>8:
        return None, 'O número deve ser entre 1 e 8'
    return texto, None

    # 1. Substitua o pass pela sua validação.


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    novo = []
    for oficina in oficinas:
        if oficina["aberta"] == True and oficina["vagas"] >= tamanho:
            novo.append(oficina)
    return novo
    


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#if oficina["aberta"] == True and oficina["vagas"] >= tamanho:
# Robótica e Cinema para um grupo de 4 pessoas:
# A aplicação disponibliza a Robótica porque ela está disponivel, já o Cinema, segundo o dados.py, está indisponível.
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
#para sobrar 1 vaga após acomodar um grupo de 4 pessoas, precisariamos de uma oficina com somente 5 vagas disponíveis.
