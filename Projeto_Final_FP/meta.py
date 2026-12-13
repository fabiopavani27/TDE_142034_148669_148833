class Meta:
    # Construtor da classe Meta
    def __init__(self, codigo_meta, nome, indicador, valor_objetivo, relacao):
        self.codigo_meta = codigo_meta
        self.nome = nome
        self.indicador = indicador
        self.valor_objetivo = valor_objetivo
        self.relacao = relacao

    # Getters (consultar dados da meta)
    def get_codigo_meta(self):
        return self.codigo_meta

    def get_nome(self):
        return self.nome

    def get_indicador(self):
        return self.indicador

    def get_valor_objetivo(self):
        return self.valor_objetivo

    def get_relacao(self):
        return self.relacao

    # Setters (alterar dados da meta)
    def set_nome(self, novo_nome):
        self.nome = novo_nome

    def set_indicador(self, novo_indicador):
        self.indicador = novo_indicador

    def set_valor_objetivo(self, novo_valor):
        self.valor_objetivo = novo_valor

    def set_relacao(self, nova_relacao):
        self.relacao = nova_relacao

    # Verificar se um valor cumpre a condição da meta
    def cumprida(self, valor):
        if self.relacao == ">":
            return valor > self.valor_objetivo
        elif self.relacao == "<":
            return valor < self.valor_objetivo
        elif self.relacao == "==":
            return valor == self.valor_objetivo
        elif self.relacao == ">=":
            return valor >= self.valor_objetivo
        elif self.relacao == "<=":
            return valor <= self.valor_objetivo
        else:
            return False

    # Representação em texto da meta
    def __str__(self):
        return (
            f"{self.codigo_meta} - {self.nome} | "
            f"{self.indicador} {self.relacao} {self.valor_objetivo}"
        )
