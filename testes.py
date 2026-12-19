
from lista_ligada import ListaLigada
from estrutura import Pilha, Fila, Deque

D1, D2, D3, D4 = "0","3", "2","4"         
v1, v2, v3, v4 =  int(D1) + 10, int(D2) + 10, int(D3) + 10, int(D4) + 10


def teste_lista():
    print("=== Lista ===")
    l = ListaLigada()
    l.inserir_inicio_0324 (v1); print("inserir_inicio", v1, l)
    l.inserir_fim_0324(v2);    print("inserir_fim", v2, l)
    l.inserir_inicio_0324(v3); print("inserir_inicio", v3, l)
    l.inserir_fim_0324(v4);    print("inserir_fim", v4, l)
    l.remover_valor_0324(v1);  print("remover", v1, l)
    l.remover_valor_0324 (v3);  print("remover", v3, l)
    assert l.tamanho == 2
    assert l.remover_valor_0324 (999) is False
    l.liberar_0324 ()
    assert l.inicio is None and l.fim is None and l.tamanho == 0


def teste_pilha_fila():
    print("\n=== Pilha e Fila ===")
    p, f = Pilha(), Fila()
    p.empilhar_0324 (v1);  print("empilhar", v1, p)
    p.empilhar_0324 (v2);  print("empilhar", v2, p)
    f.enfileirar_0324 (p.desempilhar_0324 ()); print(p); print(f)
    p.empilhar_0324 (v3);  print("empilhar", v3, p)
    f.enfileirar_0324 (v4); print("enfileirar", v4, f)
    saiu = f.desenfileirar_0324 (); print("desenfileirar ->", saiu, f)
    assert p.topo_0324 () == v3 and p.tamanho_0324 () == 2
    assert f.tamanho_0324 () == 1


def teste_deque():
    print("\n=== Deque ===")
    d = Deque()
    d.inserir_frente_0324 (v1); print("inserir_frente", v1, d)
    d.inserir_tras_0324 (v2);   print("inserir_tras", v2, d)
    d.inserir_frente_0324 (v3); print("inserir_frente", v3, d)
    d.remover_tras_0324 ();     print("remover_tras", d)
    d.inserir_tras_0324 (v4);   print("inserir_tras", v4, d)
    d.remover_frente_0324 ();   print("remover_frente", d)
    assert d.tamanho_0324 () == 2


def teste_bordas():
    print("\n=== Bordas (lista vazia / 1 elemento) ===")
    d = Deque()
    for erro in (d.remover_frente_0324 , d.remover_tras_0324 ):
        try:
            erro()
            assert False
        except IndexError:
            pass
    d.inserir_tras_0324 (1)
    d.remover_frente_0324 ()
    assert d.lista.inicio is None and d.lista.fim is None  # início e fim coerentes
    d.inserir_frente_0324 (2)
    d.remover_tras_0324 ()
    assert d.lista.inicio is None and d.lista.fim is None
    print("ok")


if __name__ == "__main__":
    teste_lista()
    teste_pilha_fila()
    teste_deque()
    teste_bordas()
    print("\nTodos os testes passaram.")
