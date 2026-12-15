"""
Marco 2 - Pilha, Fila e Deque, todos por composição sobre a ListaLigada.
Nenhuma delas manipula nós diretamente: só chamam métodos da lista.
"""
from lista import ListaLigada


class Pilha:
    """LIFO. O topo da pilha é o INÍCIO da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def empilhar_SPMO (self, dado):
        self.lista.inserir_inicio_SPMO (dado)

    def desempilhar_SPMO (self):
        return self.lista.remover_inicio_SPMO ()

    def topo_SPMO (self):
        if self.lista.inicio is None:
            raise IndexError("pilha vazia")
        return self.lista.inicio.dado

    def esta_vazia_SPMO (self):
        return self.lista.esta_vazia_SPMO ()

    def tamanho_SPMO (self):
        return self.lista.tamanho

    def __str__(self):
        return "Pilha(topo -> base) " + str(self.lista)


class Fila:
    """FIFO. Entra pelo FIM da lista e sai pelo INÍCIO."""

    def __init__(self):
        self.lista = ListaLigada()

    def enfileirar_SPMO (self, dado):
        self.lista.inserir_fim_SPMO (dado)

    def desenfileirar_SPMO (self):
        return self.lista.remover_inicio_SPMO ()

    def esta_vazia_SPMO (self):
        return self.lista.esta_vazia_SPMO ()

    def tamanho_SPMO (self):
        return self.lista.tamanho

    def __str__(self):
        return "Fila(frente -> tras) " + str(self.lista)

class Deque:
    """Fila de duas pontas. Frente = início da lista, trás = fim da lista."""

    def __init__(self):
        self.lista = ListaLigada()

    def inserir_frente_SPMO (self, dado):
        self.lista.inserir_inicio_SPMO (dado)

    def inserir_tras_SPMO (self, dado):
        self.lista.inserir_fim_SPMO (dado)

    def remover_frente_SPMO (self):
        return self.lista.remover_inicio_SPMO ()

    def remover_tras_SPMO (self):
        return self.lista.remover_fim_SPMO ()

    def esta_vazia_SPMO (self):
        return self.lista.esta_vazia_SPMO ()

    def tamanho_SPMO (self):
        return self.lista.tamanho

    def __str__(self):
        return "Deque(frente -> tras) " + str(self.lista)
