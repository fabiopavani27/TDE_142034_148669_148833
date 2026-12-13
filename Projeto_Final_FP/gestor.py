from gestorDados import GestorDados
from meta import Meta


class Gestor:
    # Inicializa as listas principais da aplicação
    def __init__(self):
        self.lista_alunos = []
        self.lista_atividades = []
        self.lista_resultados = []
        self.lista_metas = []

    # Carrega os três ficheiros CSV e substitui os dados anteriores apenas se correr bem
    def carregar_datasets(self):
        gd = GestorDados()
        dados = gd.carregar_datasets()

        if dados is None:
            print("Falha ao carregar os datasets. Os dados anteriores (se existirem) foram mantidos.")
        else:
            self.lista_alunos = dados[0]
            self.lista_atividades = dados[1]
            self.lista_resultados = dados[2]
            print("Datasets carregados com sucesso!")

        input("\nClique Enter para continuar...")

    # Lista todos os alunos ou filtra por turma, ordenados por nome
    def listar_alunos(self):
        if len(self.lista_alunos) == 0:
            print("Não existem alunos carregados.")
            input("\nClique Enter para continuar...")
            return

        print("\n--- LISTAR ALUNOS ---")
        print("1 - Todos os alunos")
        print("2 - Filtrar por turma")
        opcao = input("Escolha uma opção: ").strip()

        # Copia a lista e ordena alfabeticamente pelo nome (sem lambda)
        alunos_ordenados = list(self.lista_alunos)
        alunos_ordenados.sort(key=self._chave_nome_aluno)

        if opcao == "2":
            turmas_disponiveis = []
            for aluno in alunos_ordenados:
                turma = aluno.get_turma()
                if turma not in turmas_disponiveis:
                    turmas_disponiveis.append(turma)
            turmas_disponiveis.sort()

            print("Turmas disponíveis:", ", ".join(turmas_disponiveis))
            turma_escolhida = input("Turma selecionada: ").strip()

            alunos_filtrados = []
            for aluno in alunos_ordenados:
                if aluno.get_turma().lower() == turma_escolhida.lower():
                    alunos_filtrados.append(aluno)

            if len(alunos_filtrados) == 0:
                print("Não existem alunos nessa turma.")
            else:
                print("\nCODIGO\tNOME\t\tTURMA")
                for aluno in alunos_filtrados:
                    print(f"{aluno.get_codigo_aluno()}\t{aluno.get_nome()}\t{aluno.get_turma()}")
            print(f"Total de alunos listados: {len(alunos_filtrados)}")

        elif opcao == "1":
            print("\nCODIGO\tNOME\t\tTURMA")
            for aluno in alunos_ordenados:
                print(f"{aluno.get_codigo_aluno()}\t{aluno.get_nome()}\t{aluno.get_turma()}")
            print(f"Total de alunos listados: {len(alunos_ordenados)}")
        else:
            print("Opção inválida.")

        input("\nClique Enter para voltar ao menu:")

    # Função auxiliar simples para ordenar alunos pelo nome
    def _chave_nome_aluno(self, aluno):
        return aluno.get_nome().lower()

    # Procura um aluno pelo código na lista de alunos
    def _encontrar_aluno(self, codigo_aluno):
        for aluno in self.lista_alunos:
            if aluno.get_codigo_aluno() == codigo_aluno:
                return aluno
        return None

    # Procura uma meta pelo código na lista de metas
    def _encontrar_meta(self, codigo_meta):
        for meta in self.lista_metas:
            if meta.get_codigo_meta() == codigo_meta:
                return meta
        return None

    # Calcula taxa de conclusão, classificação média e tempo total de um aluno
    def calcular_indicadores(self, codigo_aluno):
        total_atividades = len(self.lista_atividades)
        resultados_aluno = []

        for resultado in self.lista_resultados:
            if resultado.get_codigo_aluno() == codigo_aluno:
                resultados_aluno.append(resultado)

        # 1. Taxa de conclusão (%)
        if total_atividades == 0:
            taxa_conclusao = None
        else:
            concluidas = 0
            for resultado in resultados_aluno:
                if resultado.get_estado() == "concluida":
                    concluidas += 1
            taxa_conclusao = (concluidas / total_atividades) * 100

        # 2. Classificação média (0 a 100) apenas de atividades concluídas com nota
        soma_notas = 0.0
        qtd_notas = 0
        for resultado in resultados_aluno:
            if resultado.get_estado() == "concluida" and resultado.get_classificacao() is not None:
                soma_notas += resultado.get_classificacao()
                qtd_notas += 1

        if qtd_notas == 0:
            classificacao_media = None
        else:
            classificacao_media = soma_notas / qtd_notas

        # 3. Tempo total de participação (minutos), incluindo em_curso
        tempo_total = 0.0
        for resultado in resultados_aluno:
            tempo_total += resultado.get_tempo_gasto_min()

        return {
            "taxa_conclusão": taxa_conclusao,
            "classificação_média": classificacao_media,
            "tempo_total": tempo_total,
        }

    # Consulta dados, atividades e indicadores de um aluno
    def consultar_aluno(self):
        codigo = input("Introduza o código do aluno: ").strip()
        aluno = self._encontrar_aluno(codigo)

        if aluno is None:
            print("Erro: O código do aluno não existe.")
            input("\nClique Enter para continuar...")
            return

        print("\nCONSULTAR ALUNO")
        print(f"Código: {aluno.get_codigo_aluno()}")
        print(f"Nome: {aluno.get_nome()} | Turma: {aluno.get_turma()}\n")

        print(f"{'ATIVIDADE':<25} {'ESTADO':<15} {'NOTA':<8} {'TEMPO (min)':<12}")
        for atividade in self.lista_atividades:
            resultado_encontrado = None
            for resultado in self.lista_resultados:
                if (
                    resultado.get_codigo_aluno() == codigo
                    and resultado.get_codigo_atividade() == atividade.get_codigo_atividade()
                ):
                    resultado_encontrado = resultado
                    break

            if resultado_encontrado is None:
                estado = "não iniciada"
                nota_texto = "-"
                tempo_texto = "-"
            else:
                estado = resultado_encontrado.get_estado()
                if resultado_encontrado.get_classificacao() is None:
                    nota_texto = "-"
                else:
                    nota_texto = str(resultado_encontrado.get_classificacao())
                tempo_texto = str(resultado_encontrado.get_tempo_gasto_min())

            descricao_atividade = f"{atividade.get_codigo_atividade()} {atividade.get_titulo()}"
            print(f"{descricao_atividade:<25} {estado:<15} {nota_texto:<8} {tempo_texto:<12}")

        indicadores = self.calcular_indicadores(codigo)
        print("\nINDICADORES")

        if indicadores["taxa_conclusão"] is None:
            print("Taxa de conclusão: sem dados")
        else:
            print(f"Taxa de conclusão: {indicadores['taxa_conclusão']:.2f}%")

        if indicadores["classificação_média"] is None:
            print("Classificação média: sem dados")
        else:
            print(f"Classificação média: {indicadores['classificação_média']:.2f} (0 a 100)")

        print(f"Tempo total de participação: {indicadores['tempo_total']:.2f} min")
        input("\nClique Enter para continuar...")

    # Compara os indicadores de dois alunos distintos
    def comparar_alunos(self):
        codigo_1 = input(" Código do primeiro aluno: ").strip()
        codigo_2 = input(" Código do segundo aluno: ").strip()

        if codigo_1 == codigo_2:
            print("Erro: Escolha dois alunos diferentes.")
            input("\nClique Enter para continuar...")
            return

        aluno_1 = self._encontrar_aluno(codigo_1)
        aluno_2 = self._encontrar_aluno(codigo_2)

        if aluno_1 is None or aluno_2 is None:
            print("Erro: Um ou ambos os códigos de aluno não existem.")
            input("\nClique Enter para continuar...")
            return

        ind_1 = self.calcular_indicadores(codigo_1)
        ind_2 = self.calcular_indicadores(codigo_2)

        print(f"\nCOMPARAÇÃO DE ALUNOS: {aluno_1.get_nome()} vs {aluno_2.get_nome()}")
        print("-" * 50)

        pares_indicadores = [
            ("taxa_conclusão", "Taxa de Conclusão (%)"),
            ("classificação_média", "Classificação Média (0 a 100)"),
            ("tempo_total", "Tempo Total (min)"),
        ]

        for chave, rotulo in pares_indicadores:
            valor_1 = ind_1[chave]
            valor_2 = ind_2[chave]

            if valor_1 is None:
                texto_1 = "sem dados"
            else:
                texto_1 = f"{valor_1:.2f}"

            if valor_2 is None:
                texto_2 = "sem dados"
            else:
                texto_2 = f"{valor_2:.2f}"

            print(f"{rotulo}:")
            print(f"  - {aluno_1.get_nome()}: {texto_1}")
            print(f"  - {aluno_2.get_nome()}: {texto_2}")

            if valor_1 is None or valor_2 is None:
                print("  => Sem dados suficientes para comparar.")
            elif valor_1 > valor_2:
                print(f"  => Maior valor: {aluno_1.get_nome()}")
            elif valor_2 > valor_1:
                print(f"  => Maior valor: {aluno_2.get_nome()}")
            else:
                print("  => Empate (valores iguais).")
            print()

        input("\nClique Enter para continuar...")

    # Valida se o valor objetivo e coerente com o indicador escolhido
    def _valor_objetivo_valido(self, indicador, valor):
        if indicador in ["taxa_conclusão", "classificação_média"]:
            return 0 <= valor <= 100
        elif indicador == "tempo_total":
            return valor >= 0
        return False

    # Cria uma nova meta de aprendizagem com validações
    def criar_meta(self):
        print("\n--- CRIAR META DE APRENDIZAGEM ---")
        codigo = input("Código da meta: ").strip()
        if codigo == "":
            print("Erro: O código da meta não pode estar vazio.")
            input("\nClique Enter para continuar...")
            return

        if self._encontrar_meta(codigo) is not None:
            print("Erro: Já existe uma meta com esse código.")
            input("\nClique Enter para continuar...")
            return

        nome = input("Nome da meta: ").strip()
        if nome == "":
            print("Erro: O nome da meta não pode estar vazio.")
            input("\nClique Enter para continuar...")
            return

        indicadores_validos = ["taxa_conclusão", "classificação_média", "tempo_total"]
        print("Indicadores válidos: taxa_conclusão, classificação_média, tempo_total")
        indicador = input("Indicador: ").strip()
        if indicador not in indicadores_validos:
            print("Erro: Indicador inválido.")
            input("\nClique Enter para continuar...")
            return

        relacoes_validas = [">", "<", "==", ">=", "<="]
        relacao = input("Relação (>, <, ==, >=, <=): ").strip()
        if relacao not in relacoes_validas:
            print("Erro: Relação inválida.")
            input("\nClique Enter para continuar...")
            return

        try:
            valor = float(input("Valor objetivo: ").strip())
        except ValueError:
            print("Erro: Valor objetivo tem de ser numérico.")
            input("\nClique Enter para continuar...")
            return

        if not self._valor_objetivo_valido(indicador, valor):
            print("Erro: Valor objetivo fora do intervalo permitido para o indicador.")
            input("\nClique Enter para continuar...")
            return

        nova_meta = Meta(codigo, nome, indicador, valor, relacao)
        self.lista_metas.append(nova_meta)
        print("Meta criada com sucesso!")
        input("\nClique Enter para continuar...")

    # Lista todas as metas criadas pela ordem de criação
    def listar_metas(self):
        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("\nClique Enter para continuar...")
            return

        print("\n--- LISTA DE METAS ---")
        for meta in self.lista_metas:
            print(meta)
        input("\nClique Enter para continuar...")

    # Edita uma meta existente mantendo o código e aplicando as validações
    def editar_meta(self):
        codigo = input("Código da meta a editar: ").strip()
        meta = self._encontrar_meta(codigo)

        if meta is None:
            print("Erro: Meta não encontrada.")
            input("\nClique Enter para continuar...")
            return

        print(f"A editar meta: {meta.get_codigo_meta()} - {meta.get_nome()}")

        novo_nome = input(f"Novo nome [{meta.get_nome()}]: ").strip()
        if novo_nome != "":
            meta.set_nome(novo_nome)

        indicadores_validos = ["taxa_conclusão", "classificação_média", "tempo_total"]
        novo_indicador = input(f"Novo indicador [{meta.get_indicador()}]: ").strip()
        if novo_indicador != "":
            if novo_indicador in indicadores_validos:
                meta.set_indicador(novo_indicador)
            else:
                print("Indicador inválido; mantido o anterior.")

        relacoes_validas = [">", "<", "==", ">=", "<="]
        nova_relacao = input(f"Nova relação [{meta.get_relacao()}]: ").strip()
        if nova_relacao != "":
            if nova_relacao in relacoes_validas:
                meta.set_relacao(nova_relacao)
            else:
                print("Relação inválida; mantida a anterior.")

        valor_texto = input(f"Novo valor objetivo [{meta.get_valor_objetivo()}]: ").strip()
        if valor_texto != "":
            try:
                novo_valor = float(valor_texto)
                if self._valor_objetivo_valido(meta.get_indicador(), novo_valor):
                    meta.set_valor_objetivo(novo_valor)
                else:
                    print("Valor fora do intervalo válido para o indicador; mantido o anterior.")
            except ValueError:
                print("Valor inválido; mantido o anterior.")

        print("Meta atualizada com sucesso!")
        input("\nClique Enter para continuar...")

    # Apaga uma meta e mostra as restantes
    def apagar_meta(self):
        codigo = input("Código da meta a apagar: ").strip()
        meta = self._encontrar_meta(codigo)

        if meta is None:
            print("Erro: Meta não encontrada.")
            input("\nClique Enter para continuar...")
            return

        self.lista_metas.remove(meta)
        print("Meta apagada com sucesso.")

        if len(self.lista_metas) == 0:
            print("Não restam metas.")
        else:
            print("\n--- METAS RESTANTES ---")
            for m in self.lista_metas:
                print(m)

        input("\nClique Enter para continuar...")

    # Lista os alunos que cumprem uma meta selecionada
    def visualizar_alunos_cumprem_meta(self):
        if len(self.lista_alunos) == 0:
            print("Aviso: É necessário carregar os dados primeiro.")
            input("\nClique Enter para continuar...")
            return

        if len(self.lista_metas) == 0:
            print("Não existem metas criadas.")
            input("\nClique Enter para continuar...")
            return

        codigo = input("Código da meta: ").strip()
        meta = self._encontrar_meta(codigo)

        if meta is None:
            print("Erro: Meta não encontrada.")
            input("\nClique Enter para continuar...")
            return

        cumprem = []
        sem_dados = 0
        indicador = meta.get_indicador()

        for aluno in self.lista_alunos:
            indicadores = self.calcular_indicadores(aluno.get_codigo_aluno())
            valor = indicadores[indicador]

            if valor is None:
                sem_dados += 1
            else:
                if meta.cumprida(valor):
                    cumprem.append((aluno, valor))

        if indicador == "taxa_conclusão":
            unidade = "%"
        elif indicador == "classificação_média":
            unidade = "pontos (0 a 100)"
        else:
            unidade = "min"

        print(f"\nALUNOS QUE CUMPREM A META {meta.get_codigo_meta()}")
        print(f"Condição: {indicador} {meta.get_relacao()} {meta.get_valor_objetivo()} ({unidade})")

        if len(cumprem) == 0:
            print("\nNenhum aluno cumpre esta meta.")
        else:
            print("\nCODIGO\tNOME\t\tTURMA\tVALOR")
            for aluno, valor in cumprem:
                print(f"{aluno.get_codigo_aluno()}\t{aluno.get_nome()}\t{aluno.get_turma()}\t{valor:.2f} {unidade}")

        print(f"\nTotal de alunos que cumprem: {len(cumprem)}")
        print(f"Alunos sem dados no indicador: {sem_dados}")
        input("\nClique Enter para continuar...")
