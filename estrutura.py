"""
Marco 2 - Pilha, Fila e Deque, todos por composição sobre a ListaLigada.
Nenhuma delas manipula nós diretamente: só chamam métodos da lista.
"""
from lista_ligada import ListaLigada


class Pilha:
    """LIFO. O topo da pilha é o INÍCIO da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def empilhar_0324 (self, dado):
        self.lista.inserir_inicio_0324 (dado)

    def desempilhar_0324 (self):
        return self.lista.remover_inicio_0324 ()

    def topo_0324 (self):
        if self.lista.inicio is None:
            raise IndexError("pilha vazia")
        return self.lista.inicio.dado

    def esta_vazia_0324 (self):
        return self.lista.esta_vazia_0324 ()

    def tamanho_0324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Pilha(topo -> base) " + str(self.lista)


class Fila:
    """FIFO. Entra pelo FIM da lista e sai pelo INÍCIO."""

    def __init__(self):
        self.lista = ListaLigada()

    def enfileirar_0324 (self, dado):
        self.lista.inserir_fim_0324 (dado)

    def desenfileirar_0324 (self):
        return self.lista.remover_inicio_0324 ()

    def esta_vazia_0324 (self):
        return self.lista.esta_vazia_0324 ()

    def tamanho_0324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Fila(frente -> tras) " + str(self.lista)

class Deque:
    """Fila de duas pontas. Frente = início da lista, trás = fim da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def inserir_frente_0324 (self, dado):
        self.lista.inserir_inicio_0324 (dado)

    def inserir_tras_0324 (self, dado):
        self.lista.inserir_fim_0324 (dado)

    def remover_frente_0324 (self):
        return self.lista.remover_inicio_0324 ()

    def remover_tras_0324 (self):
        return self.lista.remover_fim_0324 ()

    def esta_vazia_0324 (self):
        return self.lista.esta_vazia_0324 ()

    def tamanho_0324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Deque(frente -> tras) " + str(self.lista)
