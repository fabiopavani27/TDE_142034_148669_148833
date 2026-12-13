import csv

from aluno import Aluno
from atividade import Atividade
from resultado import Resultado


class GestorDados:
    # Caminhos dos ficheiros CSV guardados em atributos do objeto
    def __init__(self):
        self.caminho_alunos = r"Projeto_Final_FP\datasets\alunos.csv"
        self.caminho_atividades = r"Projeto_Final_FP\datasets\atividades.csv"
        self.caminho_resultados = r"Projeto_Final_FP\datasets\resultados.csv"

    # Verifica se os três ficheiros existem e podem ser abertos antes de carregar
    def carregar_datasets(self):
        try:
            f_alunos = open(self.caminho_alunos, "r", encoding="utf-8")
            f_alunos.close()

            f_atividades = open(self.caminho_atividades, "r", encoding="utf-8")
            f_atividades.close()

            f_resultados = open(self.caminho_resultados, "r", encoding="utf-8")
            f_resultados.close()
        except OSError:
            print("Erro: Não foi possível encontrar ou abrir um dos ficheiros CSV.")
            return None

        try:
            alunos = self.carregar_alunos()
            atividades = self.carregar_atividades()
            resultados = self.carregar_resultados(alunos, atividades)
            return alunos, atividades, resultados
        except (OSError, UnicodeError, csv.Error) as erro:
            print("Erro ao ler os ficheiros:", erro)
            return None

    # Carrega e valida alunos.csv
    def carregar_alunos(self):
        lista_alunos = []
        codigos_vistos = []
        rejeitados = 0

        with open(self.caminho_alunos, "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro, delimiter=";")
            next(leitor, None)

            for linha in leitor:
                if len(linha) != 3:
                    rejeitados += 1
                    print("Linha de aluno inválida:", linha)
                    continue

                codigo = linha[0].strip()
                nome = linha[1].strip()
                turma = linha[2].strip()

                if codigo == "" or nome == "" or turma == "":
                    rejeitados += 1
                    print("Aluno rejeitado (campo obrigatório vazio):", linha)
                    continue

                if codigo in codigos_vistos:
                    rejeitados += 1
                    print("Aluno rejeitado (código duplicado):", codigo)
                    continue

                aluno = Aluno(codigo, nome, turma)
                lista_alunos.append(aluno)
                codigos_vistos.append(codigo)

        print("\n--- ALUNOS ---")
        print("Carregados:", len(lista_alunos))
        print("Rejeitados:", rejeitados)
        return lista_alunos

    # Carrega e valida atividades.csv
    def carregar_atividades(self):
        lista_atividades = []
        codigos_vistos = []
        rejeitados = 0
        tipos_validos = ["quiz", "exercicio", "video", "leitura"]

        with open(self.caminho_atividades, "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro, delimiter=";")
            next(leitor, None)

            for linha in leitor:
                if len(linha) != 5:
                    rejeitados += 1
                    print("Linha de atividade inválida:", linha)
                    continue

                codigo = linha[0].strip()
                titulo = linha[1].strip()
                tema = linha[2].strip()
                tipo = linha[3].strip()
                duracao_texto = linha[4].strip()

                if codigo == "" or titulo == "" or tema == "" or duracao_texto == "":
                    rejeitados += 1
                    print("Atividade rejeitada (campo obrigatório vazio):", linha)
                    continue

                if tipo not in tipos_validos:
                    rejeitados += 1
                    print("Atividade rejeitada (tipo inválido):", linha)
                    continue

                if codigo in codigos_vistos:
                    rejeitados += 1
                    print("Atividade rejeitada (código duplicado):", codigo)
                    continue

                try:
                    duracao = float(duracao_texto)
                except ValueError:
                    rejeitados += 1
                    print("Atividade rejeitada (duração inválida):", linha)
                    continue

                if duracao <= 0:
                    rejeitados += 1
                    print("Atividade rejeitada (duração deve ser maior que zero):", linha)
                    continue

                atividade = Atividade(codigo, titulo, tema, tipo, duracao)
                lista_atividades.append(atividade)
                codigos_vistos.append(codigo)

        print("\n--- ATIVIDADES ---")
        print("Carregadas:", len(lista_atividades))
        print("Rejeitadas:", rejeitados)
        return lista_atividades

    # Carrega e valida resultados.csv
    def carregar_resultados(self, lista_alunos, lista_atividades):
        lista_resultados = []
        pares_vistos = []
        rejeitados = 0
        estados_validos = ["em_curso", "concluida"]

        codigos_alunos = []
        for aluno in lista_alunos:
            codigos_alunos.append(aluno.get_codigo_aluno())

        codigos_atividades = []
        for atividade in lista_atividades:
            codigos_atividades.append(atividade.get_codigo_atividade())

        with open(self.caminho_resultados, "r", encoding="utf-8") as ficheiro:
            leitor = csv.reader(ficheiro, delimiter=";")
            next(leitor, None)

            for linha in leitor:
                if len(linha) != 5:
                    rejeitados += 1
                    print("Linha de resultado inválida:", linha)
                    continue

                codigo_aluno = linha[0].strip()
                codigo_atividade = linha[1].strip()
                estado = linha[2].strip()
                classificacao_texto = linha[3].strip()
                tempo_texto = linha[4].strip()

                if codigo_aluno == "" or codigo_atividade == "" or estado == "" or tempo_texto == "":
                    rejeitados += 1
                    print("Resultado rejeitado (campo obrigatório vazio):", linha)
                    continue

                if codigo_aluno not in codigos_alunos or codigo_atividade not in codigos_atividades:
                    rejeitados += 1
                    print("Resultado rejeitado (aluno ou atividade inexistente):", linha)
                    continue

                if estado not in estados_validos:
                    rejeitados += 1
                    print("Resultado rejeitado (estado inválido):", linha)
                    continue

                par = (codigo_aluno, codigo_atividade)
                if par in pares_vistos:
                    rejeitados += 1
                    print("Resultado rejeitado (par duplicado):", par)
                    continue

                try:
                    tempo = float(tempo_texto)
                except ValueError:
                    rejeitados += 1
                    print("Resultado rejeitado (tempo inválido):", linha)
                    continue

                if tempo < 0:
                    rejeitados += 1
                    print("Resultado rejeitado (tempo negativo):", linha)
                    continue

                classificacao = None
                if classificacao_texto != "":
                    if estado != "concluida":
                        rejeitados += 1
                        print("Resultado rejeitado (classificação apenas em atividade concluída):", linha)
                        continue

                    try:
                        valor_nota = float(classificacao_texto)
                    except ValueError:
                        rejeitados += 1
                        print("Resultado rejeitado (classificação inválida):", linha)
                        continue

                    if valor_nota < 0 or valor_nota > 100:
                        rejeitados += 1
                        print("Resultado rejeitado (classificação fora de 0..100):", linha)
                        continue

                    classificacao = valor_nota

                resultado = Resultado(codigo_aluno, codigo_atividade, estado, classificacao, tempo)
                lista_resultados.append(resultado)
                pares_vistos.append(par)

        print("\n--- RESULTADOS ---")
        print("Carregados:", len(lista_resultados))
        print("Rejeitados:", rejeitados)
        return lista_resultados
