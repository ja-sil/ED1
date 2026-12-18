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

    def esta_vazia_O324 (self):
        return self.tamanho == 0

    def inserir_inicio_O324 (self, dado):
        novo = No(dado)
        if self.inicio is None:        # lista vazia: novo nó é início e fim
            self.inicio = novo
            self.fim = novo
        else:
            novo.prox = self.inicio    # novo aponta para o antigo início
            self.inicio.ant = novo     # antigo início aponta de volta para o novo
            self.inicio = novo
        self.tamanho += 1

    def inserir_fim_O324 (self, dado):
        novo = No(dado)
        if self.fim is None:           # lista vazia
            self.inicio = novo
            self.fim = novo
        else:
            novo.ant = self.fim        # novo aponta para o antigo fim
            self.fim.prox = novo       # antigo fim aponta para o novo
            self.fim = novo
        self.tamanho += 1

    def remover_inicio_O324 (self):
        if self.inicio is None:
            raise IndexError("lista vazia")
        no = self.inicio
        dado = no.dado
        self.inicio = no.prox
        if self.inicio is None:        # ficou vazia: fim também deve ser None
            self.fim = None
        else:
            self.inicio.ant = None     # novo início não tem anterior
        no.prox = None                 # desconecta o nó removido
        self.tamanho -= 1
        return dado

    def remover_fim_O324 (self):
        if self.fim is None:
            raise IndexError("lista vazia")
        no = self.fim
        dado = no.dado
        self.fim = no.ant
        if self.fim is None:           # ficou vazia: início também deve ser None
            self.inicio = None
        else:
            self.fim.prox = None       # novo fim não tem próximo
        no.ant = None
        self.tamanho -= 1
        return dado

    def buscar_O324 (self, valor):
        """Retorna o nó que contém o valor ou None se não existir."""
        atual = self.inicio
        while atual is not None:
            if atual.dado == valor:
                return atual
            atual = atual.prox
        return None

    def remover_valor_O324 (self, valor):
        """Remove a primeira ocorrência do valor. Retorna True se removeu."""
        no = self.buscar_O324 (valor)
        if no is None:
            return False
        if no is self.inicio:
            self.remover_inicio_O324 ()
        elif no is self.fim:
            self.remover_fim_O324 ()
        else:
            no.ant.prox = no.prox      # religa o anterior ao próximo
            no.prox.ant = no.ant       # religa o próximo ao anterior
            no.ant = None
            no.prox = None
            self.tamanho -= 1
        return True

    def liberar_O324 (self):
        """Desconecta todos os nós (em Python o coletor de lixo libera a memória)."""
        atual = self.inicio
        while atual is not None:
            prox = atual.prox
            atual.ant = None
            atual.prox = None
            atual = prox
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def __str__(self):
        itens = []
        atual = self.inicio
        while atual is not None:
            itens.append(str(atual.dado))
            atual = atual.prox
        return "[" + " <-> ".join(itens) + "]"
