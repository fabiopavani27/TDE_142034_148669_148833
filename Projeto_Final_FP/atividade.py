class Atividade:
    # Construtor da classe Atividade
    def __init__(self, codigo_atividade, titulo, tema, tipo, duracao_prevista_min):
        self.codigo_atividade = codigo_atividade
        self.titulo = titulo
        self.tema = tema
        self.tipo = tipo
        self.duracao_prevista_min = duracao_prevista_min

    # Getters (consultar dados da atividade)
    def get_codigo_atividade(self):
        return self.codigo_atividade

    def get_titulo(self):
        return self.titulo

    def get_tema(self):
        return self.tema

    def get_tipo(self):
        return self.tipo

    def get_duracao_prevista_min(self):
        return self.duracao_prevista_min

    # Setters (alterar dados da atividade)
    def set_titulo(self, novo_titulo):
        self.titulo = novo_titulo

    def set_tema(self, novo_tema):
        self.tema = novo_tema

    def set_tipo(self, novo_tipo):
        self.tipo = novo_tipo

    def set_duracao_prevista_min(self, nova_duracao):
        self.duracao_prevista_min = nova_duracao

    # Representação em texto da atividade
    def __str__(self):
        return (
            f"{self.codigo_atividade} | {self.titulo} | "
            f"Tema: {self.tema} | Tipo: {self.tipo} | "
            f"Duração prevista: {self.duracao_prevista_min} min"
        )
