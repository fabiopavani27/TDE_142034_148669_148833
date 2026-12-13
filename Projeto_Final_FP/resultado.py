class Resultado:
    # Construtor da classe Resultado
    def __init__(self, codigo_aluno, codigo_atividade, estado, classificacao, tempo_gasto_min):
        self.codigo_aluno = codigo_aluno
        self.codigo_atividade = codigo_atividade
        self.estado = estado
        self.classificacao = classificacao
        self.tempo_gasto_min = tempo_gasto_min

    # Getters (consultar dados do resultado)
    def get_codigo_aluno(self):
        return self.codigo_aluno

    def get_codigo_atividade(self):
        return self.codigo_atividade

    def get_estado(self):
        return self.estado

    def get_classificacao(self):
        return self.classificacao

    def get_tempo_gasto_min(self):
        return self.tempo_gasto_min

    # Setters (alterar dados do resultado)
    def set_estado(self, novo_estado):
        self.estado = novo_estado

    def set_classificacao(self, nova_classificacao):
        self.classificacao = nova_classificacao

    def set_tempo_gasto_min(self, novo_tempo):
        self.tempo_gasto_min = novo_tempo

    # Representação em texto do resultado
    def __str__(self):
        if self.classificacao is None:
            nota_texto = "-"
        else:
            nota_texto = str(self.classificacao)

        return (
            f"Aluno: {self.codigo_aluno} | Atividade: {self.codigo_atividade} | "
            f"Estado: {self.estado} | Nota: {nota_texto} | "
            f"Tempo: {self.tempo_gasto_min} min"
        )
