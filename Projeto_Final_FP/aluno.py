class Aluno:
    # Construtor da classe Aluno
    def __init__(self, codigo_aluno, nome, turma):
        self.codigo_aluno = codigo_aluno
        self.nome = nome
        self.turma = turma

    # Getters (consultar dados do aluno)
    def get_codigo_aluno(self):
        return self.codigo_aluno

    def get_nome(self):
        return self.nome

    def get_turma(self):
        return self.turma

    # Setters (alterar dados do aluno)
    def set_nome(self, novo_nome):
        self.nome = novo_nome

    def set_turma(self, nova_turma):
        self.turma = nova_turma

    # Representação em texto do aluno
    def __str__(self):
        return f"{self.codigo_aluno} - {self.nome} - {self.turma}"
