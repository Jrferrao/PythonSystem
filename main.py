normas = [
    {"titulo": "Lei Orgânica do DF", "ano" : 1993},
]

def adicionar_norma(lista, titulo, ano):
    lista.append({"titulo": titulo, "ano": ano})

adicionar_norma(normas, "Lei de Acesso à Informação", 2011)
print(adicionar_norma)

def listar_normas(lista):
    for norma in lista:
        print(f"{norma['titulo']} ({norma['ano']})")

listar_normas(normas)

def buscar_norma(lista, palavra):
    for norma in lista:
        if palavra in norma['titulo']:
            return norma
    return None

resultado = buscar_norma(normas, "Acesso")



