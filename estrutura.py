"""
Marco 2 - Pilha, Fila e Deque, todos por composição sobre a ListaLigada.
Nenhuma delas manipula nós diretamente: só chamam métodos da lista.
"""
from lista import ListaLigada


class Pilha:
    """LIFO. O topo da pilha é o INÍCIO da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def empilhar_O324 (self, dado):
        self.lista.inserir_inicio_O324 (dado)

    def desempilhar_O324 (self):
        return self.lista.remover_inicio_O324 ()

    def topo_O324 (self):
        if self.lista.inicio is None:
            raise IndexError("pilha vazia")
        return self.lista.inicio.dado

    def esta_vazia_O324 (self):
        return self.lista.esta_vazia_O324 ()

    def tamanho_O324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Pilha(topo -> base) " + str(self.lista)


class Fila:
    """FIFO. Entra pelo FIM da lista e sai pelo INÍCIO."""

    def __init__(self):
        self.lista = ListaLigada()

    def enfileirar_O324 (self, dado):
        self.lista.inserir_fim_O324 (dado)

    def desenfileirar_O324 (self):
        return self.lista.remover_inicio_O324 ()

    def esta_vazia_O324 (self):
        return self.lista.esta_vazia_O324 ()

    def tamanho_O324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Fila(frente -> tras) " + str(self.lista)

class Deque:
    """Fila de duas pontas. Frente = início da lista, trás = fim da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def inserir_frente_O324 (self, dado):
        self.lista.inserir_inicio_O324 (dado)

    def inserir_tras_O324 (self, dado):
        self.lista.inserir_fim_O324 (dado)

    def remover_frente_O324 (self):
        return self.lista.remover_inicio_O324 ()

    def remover_tras_O324 (self):
        return self.lista.remover_fim_O324 ()

    def esta_vazia_O324 (self):
        return self.lista.esta_vazia_O324 ()

    def tamanho_O324 (self):
        return self.lista.tamanho

    def __str__(self):
        return "Deque(frente -> tras) " + str(self.lista)
