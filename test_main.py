from main import adicionar_norma

def test_adicionar_norma():
    lista = []
    adicionar_norma(lista, "Teste", 2008)
    assert len(lista) == 1
    assert lista[0]["titulo"] == "Teste"