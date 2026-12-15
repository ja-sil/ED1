"""
Marco 1 - Lista Ligada (duplamente ligada) feita com nós e referências.
Nenhuma estrutura pronta da biblioteca padrão é usada.
Sufixo da matrícula nos métodos
"""


class No:
    """Nó da lista: guarda o dado e as referências para o anterior e o próximo."""

    def __init__(self, dado):
        self.dado = dado
        self.ant = None   # ponteiro para o nó anterior
        self.prox = None  # ponteiro para o próximo nó


class ListaLigada:
    def __init__(self):
        self.inicio = None   # primeiro nó
        self.fim = None      # último nó
        self.tamanho = 0     # quantidade de elementos armazenados

    def esta_vazia_SPMO (self):
        return self.tamanho == 0

    def inserir_inicio_SPMO (self, dado):
        novo = No(dado)
        if self.inicio is None:        # lista vazia: novo nó é início e fim
            self.inicio = novo
            self.fim = novo
        else:
            novo.prox = self.inicio    # novo aponta para o antigo início
            self.inicio.ant = novo     # antigo início aponta de volta para o novo
            self.inicio = novo
        self.tamanho += 1

    def inserir_fim_SPMO (self, dado):
        novo = No(dado)
        if self.fim is None:           # lista vazia
            self.inicio = novo
            self.fim = novo
        else:
            novo.ant = self.fim        # novo aponta para o antigo fim
            self.fim.prox = novo       # antigo fim aponta para o novo
            self.fim = novo
        self.tamanho += 1

    