# main.py
# Pipeline de auditoria de QMEs com CrewAI.
# Pós-processamento determinístico e consolidação das violações.
import argparse
import os
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"

from crewai import Crew, Process
from esquemas import ViolacaoAgregada, ViolacaoDistrator
from questoes import Q1, QUESTOES_NOMEADAS

# Importação dos módulos de factory
import agentes
import tasks
from gerador_relatorio import gerar_relatorio_csv, gerar_relatorio_txt

# Matriz de Apoio de Bloom para contextualizar a análise do agente
matriz_bloom_texto = """
1. LEMBRAR: Memorizar fatos.
2. COMPREENDER: Comparar, interpretar, resumir.
3. APLICAR: Resolver problemas aplicando regras a cenários práticos passo a passo.
4. ANALISAR: Desestruturar regras para deduzir casos impossíveis ou isolar variáveis.
5. AVALIAR: Julgar validade, criticar, provar.
6. CRIAR: Desenhar novas soluções ou propor padrões inovadores.
"""

def _executar_analise_principal(nome: str, entrada: dict, agente_factory, task_factory):
    """Executa uma análise primária em um Crew isolado e retorna a saída do kickoff."""
    agente = agente_factory()
    tarefa = task_factory(agente)
    crew = Crew(
        agents=[agente],
        tasks=[tarefa],
        process=Process.sequential,
        verbose=True,
    )
    return crew.kickoff(inputs=entrada)


def _executar_analise_cronometrada(nome: str, entrada: dict, agente_factory, task_factory):
    """Executa uma análise e retorna também o tempo e eventuais falhas."""
    inicio = time.perf_counter()
    try:
        resultado = _executar_analise_principal(
            nome,
            entrada,
            agente_factory,
            task_factory,
        )
        return resultado, time.perf_counter() - inicio, None
    except Exception as exc:
        return None, time.perf_counter() - inicio, exc


def _filtrar_violacoes_confirmadas(analise, flags_por_diretriz: dict[str, str]):
    """Mantém somente violações cuja flag correspondente foi confirmada como True."""
    if analise is None:
        return []
    # Normaliza as chaves para maiúsculas: sem isso, códigos com letra (G28a a G28f)
    # não eram encontrados após o .upper() e as violações da G28 eram descartadas (v1.0).
    flags = {codigo.upper(): flag for codigo, flag in flags_por_diretriz.items()}
    return [
        violacao
        for violacao in analise.violacoes
        if getattr(analise, flags.get(violacao.diretriz.strip().upper(), ""), False) is True
    ]


def executar_auditoria(
    caminho_saida: str,
    questao_dados: dict = Q1,
    caminho_csv: str = "relatorios/relatorio_auditoria_unificado.csv",
    id_questao: str = "Q1",
    execucao: int = 1,
) -> list[ViolacaoAgregada]:
    """Executa uma rodada completa, salva os relatórios e retorna as violações."""
    inicio_auditoria = time.perf_counter()
    gabarito_oficial = questao_dados["gabarito"].strip().upper()
    if len(gabarito_oficial) != 1 or not "A" <= gabarito_oficial <= "Z":
        raise ValueError("O gabarito oficial deve ser uma única letra de alternativa.")

    inputs_base = {
        "matriz_bloom":             matriz_bloom_texto,
        "enunciado":                questao_dados["enunciado"],
        "alternativas":             questao_dados["alternativas"],
        "enunciado_e_alternativas": questao_dados["enunciado_e_alternativas"],
    }

    print("Iniciando Auditoria Multiagente de QME (Modelo Local)...\n")
    print("Executando análises primárias em paralelo...\n")

    entrada_cega = {
        "enunciado_e_alternativas": questao_dados["enunciado_e_alternativas"],
    }
    entrada_distratores = {
        "enunciado_e_alternativas": questao_dados["enunciado_e_alternativas"],
        "gabarito": gabarito_oficial,
    }

    with ThreadPoolExecutor(max_workers=4) as executor:
        futuros = {
            "bloom": executor.submit(
                _executar_analise_cronometrada,
                "bloom",
                inputs_base,
                agentes.criar_agente_bloom,
                tasks.criar_task_bloom,
            ),
            "enunciado": executor.submit(
                _executar_analise_cronometrada,
                "enunciado",
                inputs_base,
                agentes.criar_agente_enunciado,
                tasks.criar_task_enunciado,
            ),
            "distratores": executor.submit(
                _executar_analise_cronometrada,
                "distratores",
                entrada_distratores,
                agentes.criar_agente_distratores,
                tasks.criar_task_distratores,
            ),
            "gabarito_cego": executor.submit(
                _executar_analise_cronometrada,
                "gabarito_cego",
                entrada_cega,
                agentes.criar_agente_auditor_gabarito,
                tasks.criar_task_gabarito_cego,
            ),
        }

        resultados_cronometrados = {}
        falhas_validacao = []
        tempos_por_analise = {}
        for nome, futuro in futuros.items():
            resultado, tempo, falha = futuro.result()
            resultados_cronometrados[nome] = resultado
            tempos_por_analise[nome] = tempo
            if falha is not None:
                falhas_validacao.append({
                    "analise": nome,
                    "tipo": type(falha).__name__,
                    "mensagem": str(falha).strip().replace("\n", " "),
                })
                print(f"[FALHA DE VALIDAÇÃO] {nome}: {type(falha).__name__}: {falha}")

    resultado_bloom = resultados_cronometrados["bloom"]
    resultado_enunciado = resultados_cronometrados["enunciado"]
    resultado_distratores = resultados_cronometrados["distratores"]
    resultado_gabarito_cego = resultados_cronometrados["gabarito_cego"]

    print("\n" + "=" * 50)
    print("          PÓS-PROCESSAMENTO DETERMINÍSTICO          ")
    print("=" * 50)

    dados_bloom = getattr(resultado_bloom, "tasks_output", [None])[0].pydantic if getattr(resultado_bloom, "tasks_output", [None])[0] is not None else None
    dados_enunciado = getattr(resultado_enunciado, "tasks_output", [None])[0].pydantic if getattr(resultado_enunciado, "tasks_output", [None])[0] is not None else None
    dados_distratores = getattr(resultado_distratores, "tasks_output", [None])[0].pydantic if getattr(resultado_distratores, "tasks_output", [None])[0] is not None else None
    dados_gabarito_cego = getattr(resultado_gabarito_cego, "tasks_output", [None])[0].pydantic if getattr(resultado_gabarito_cego, "tasks_output", [None])[0] is not None else None

    if dados_distratores is not None:
        dados_distratores.distratores = [
            distrator
            for distrator in dados_distratores.distratores
            if distrator.alternativa != gabarito_oficial
        ]

        print(
            "[ANÁLISE G28f] "
            f"g28f_distrator_absurdo={dados_distratores.flag_g28f_distrator_absurdo}"
        )

        linhas_alternativas = [
            linha.strip()
            for linha in questao_dados["alternativas"].splitlines()
            if linha.strip()
        ]
        flags_distratores = {
            "G21": "flag_g21_ordem_logica",
            "G22": "flag_g22_sobreposicao",
            "G23": "flag_g23_heterogeneidade",
            "G24": "flag_g24_tamanho_discrepante",
            "G27": "flag_g27_opcao_negativa",
            "G28f": "flag_g28f_distrator_absurdo",
            "G30": "flag_g30_sem_erro_tipico",
            "G31": "flag_g31_humor_inadequado",
        }
        violacoes_distratores_confirmadas = _filtrar_violacoes_confirmadas(
            dados_distratores,
            flags_distratores,
        )
        dados_distratores.violacoes = list(violacoes_distratores_confirmadas)
        violacoes_existentes = {v.diretriz.upper() for v in dados_distratores.violacoes}

        if not 3 <= len(linhas_alternativas) <= 5 and "G18" not in violacoes_existentes:
            dados_distratores.violacoes.append(ViolacaoDistrator(
                diretriz="G18",
                descricao=(
                    f"O item possui {len(linhas_alternativas)} alternativas; "
                    "o intervalo recomendado é de 3 a 5."
                ),
            ))

        plausibilidades = [alt.plausibilidade for alt in dados_distratores.distratores]
        if plausibilidades and sum(plausibilidades) / len(plausibilidades) < 3 and "G29" not in violacoes_existentes:
            dados_distratores.violacoes.append(ViolacaoDistrator(
                diretriz="G29",
                descricao=(
                    "A média de plausibilidade dos distratores é inferior a 3 "
                    f"({sum(plausibilidades) / len(plausibilidades):.2f}/5)."
                ),
                agente_origem="validacao_deterministica_python",
            ))

        texto_alternativas = questao_dados["alternativas"].strip()
        texto_completo_alts = texto_alternativas.lower()

        if "G25" not in violacoes_existentes and any(
            termo in texto_completo_alts
            for termo in ("nenhuma das anteriores", "nenhuma das alternativas", "nenhuma das opções")
        ):
            dados_distratores.violacoes.append(ViolacaoDistrator(
                diretriz="G25",
                descricao="Uso da opção 'Nenhuma das anteriores' detectado."
            ))

        if "G26" not in violacoes_existentes and any(
            termo in texto_completo_alts
            for termo in ("todas as anteriores", "todas as alternativas", "todas as opções")
        ):
            dados_distratores.violacoes.append(ViolacaoDistrator(
                diretriz="G26",
                descricao="Uso da opção 'Todas as anteriores' detectado."
            ))

    violacoes_totais = []

    def injetar_violacoes(lista_violacoes_agente, origem_esperada):
        if not lista_violacoes_agente:
            return
        for v in lista_violacoes_agente:
            if v.diretriz.strip() == "G19":
                continue
            violacoes_totais.append(
                ViolacaoAgregada(
                    agente_origem=getattr(v, "agente_origem", origem_esperada),
                    diretriz=v.diretriz,
                    descricao=v.descricao,
                    sugestao=getattr(v, "sugestao", None),
                )
            )

    if dados_bloom:
        injetar_violacoes(
            _filtrar_violacoes_confirmadas(
                dados_bloom,
                {
                    "G1": "flag_g1_conteudo_multiplo",
                    "G3": "flag_g3_demanda_cognitiva_insuficiente",
                },
            ),
            "agente_nivel_cognitivo_bloom",
        )
    if dados_enunciado:
        injetar_violacoes(
            _filtrar_violacoes_confirmadas(
                dados_enunciado,
                {
                    "G2": "flag_g2_conteudo_trivial",
                    "G4": "flag_g4_dependencia_entre_itens",
                    "G5": "flag_g5_especificidade_extrema",
                    "G6": "flag_g6_opiniao",
                    "G7": "flag_g7_armadilha",
                    "G11": "flag_g11_erros_formatacao",
                    "G12": "flag_g12_erros_gramaticais",
                    "G13": "flag_g13_leitura_excessiva",
                    "G14": "flag_g14_instrucoes_ambiguas",
                    "G15": "flag_g15_stem_vago",
                    "G16": "flag_g16_window_dressing",
                    "G17": "flag_g17_negativa_sem_destaque",
                },
            ),
            "agente_qualidade_enunciado",
        )
    if dados_distratores:
        violacoes_distratores_agente = _filtrar_violacoes_confirmadas(
            dados_distratores,
            flags_distratores,
        )
        injetar_violacoes(
            violacoes_distratores_agente,
            "agente_analise_distratores",
        )
        injetar_violacoes(
            [v for v in dados_distratores.violacoes if v not in violacoes_distratores_agente],
            "agente_analise_distratores",
        )
    if dados_gabarito_cego:
        injetar_violacoes(
            _filtrar_violacoes_confirmadas(
                dados_gabarito_cego,
                {
                    "G28a": "flag_g28a_determinantes_absolutos",
                    "G28b": "flag_g28b_clang",
                    "G28c": "flag_g28c_inconsistencia_gramatical",
                    "G28d": "flag_g28d_gabarito_conspicuo",
                    "G28e": "flag_g28e_anulacao_pares",
                },
            ),
            "agente_resolucao_cega_gabarito",
        )

    gabarito_estimado = dados_gabarito_cego.gabarito_estimado if dados_gabarito_cego else ""
    confere_gabarito = bool(
        len(gabarito_estimado) == 1
        and "A" <= gabarito_estimado <= "Z"
        and gabarito_estimado == gabarito_oficial
    )

    motivos_g19 = []
    if gabarito_estimado == "NENHUM":
        motivos_g19.append("Nenhuma alternativa foi considerada correta na resolução cega.")
    elif gabarito_estimado == "MULTIPLOS":
        motivos_g19.append("Mais de uma alternativa foi considerada defensável na resolução cega.")
    if gabarito_estimado and gabarito_oficial and gabarito_estimado != gabarito_oficial:
        motivos_g19.append(
            f"A resolução cega apontou {gabarito_estimado}, mas o gabarito oficial é "
            f"{gabarito_oficial}; verifique tanto a resolução quanto o gabarito antes de "
            "concluir que há defeito no item."
        )
    if motivos_g19:
        violacoes_totais.append(ViolacaoAgregada(
            agente_origem="validacao_deterministica_g19",
            diretriz="G19",
            descricao=" ".join(motivos_g19),
        ))

    alerta_gabarito = ""
    if gabarito_estimado and not confere_gabarito:
        alerta_gabarito = (
            f"Oficial: {gabarito_oficial or 'N/A'}; resolução cega: {gabarito_estimado}."
        )
    dados_auditoria_violacoes = [v.model_dump() for v in violacoes_totais]

    dados_auditoria = {
        "violacoes_agregadas": dados_auditoria_violacoes,
        "g28_incompleto": dados_distratores is None or dados_gabarito_cego is None,
        "gabarito_estimado": gabarito_estimado,
        "justificativa_gabarito_cego": (
            dados_gabarito_cego.justificativa_gabarito if dados_gabarito_cego else ""
        ),
        "gabarito_oficial": gabarito_oficial,
        "gabarito_agente": (
            "" if gabarito_estimado == "NENHUM" else gabarito_estimado
        ),
        "nenhuma_alternativa_correta": gabarito_estimado == "NENHUM",
        "confere_gabarito": confere_gabarito,
        "alerta_gabarito": alerta_gabarito,
        "tempo_total_segundos": time.perf_counter() - inicio_auditoria,
        "tempo_por_analise": tempos_por_analise,
        "falhas_validacao": falhas_validacao,
    }

    if dados_auditoria["g28_incompleto"]:
        print("[AVISO] G28 incompleto: nem todos os subcritérios foram avaliados.")

    print("\n" + "=" * 50)
    print("             AUDITORIA COMPLETA CONCLUÍDA             ")
    print("=" * 50)

    gerar_relatorio_txt(
        dados_bloom=dados_bloom.model_dump() if dados_bloom else {},
        dados_enunciado=dados_enunciado.model_dump() if dados_enunciado else {},
        dados_distratores=dados_distratores.model_dump() if dados_distratores else {},
        dados_auditoria=dados_auditoria,
        questao_dados=questao_dados,
        caminho_saida=caminho_saida,
    )

    gerar_relatorio_csv(
        dados_bloom=dados_bloom.model_dump() if dados_bloom else {},
        dados_enunciado=dados_enunciado.model_dump() if dados_enunciado else {},
        dados_distratores=dados_distratores.model_dump() if dados_distratores else {},
        dados_auditoria=dados_auditoria,
        id_questao=id_questao,
        execucao=execucao,
        caminho_saida=caminho_csv,
    )

    return violacoes_totais


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Auditoria multiagente de QMEs.")
    parser.add_argument(
        "--runs", type=int, default=1,
        help="Número de execuções seguidas da mesma questão (default: 1)."
    )
    args = parser.parse_args()

    pasta_destino = "relatorios"
    os.makedirs(pasta_destino, exist_ok=True)

    resultados: list[tuple[int, int, list[str]]] = []

    caminho_csv = os.path.join(pasta_destino, "relatorio_auditoria_unificado.csv")

    for questao_num, (questao_id, questao) in enumerate(QUESTOES_NOMEADAS, 1):
        for run in range(1, args.runs + 1):
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"relatorio_auditoria_{questao_id.lower()}_run{run:02d}_{ts}.txt"
            caminho = os.path.join(pasta_destino, nome_arquivo)
            inicio_questao = time.perf_counter()

            print(f"\n{'='*60}")
            print(f"  QUESTÃO {questao_num} | EXECUÇÃO {run}/{args.runs}  →  {nome_arquivo}")
            print(f"{'='*60}\n")

            violacoes = executar_auditoria(
                caminho_saida=caminho,
                questao_dados=questao,
                caminho_csv=caminho_csv,
                id_questao=questao_id,
                execucao=run,
            )
            tempo_questao = time.perf_counter() - inicio_questao
            print(f"  Tempo da questão: {tempo_questao:.2f} s")
            resultados.append((
                questao_num,
                run,
                [violacao.diretriz for violacao in violacoes],
            ))

    print(f"\n{'='*60}")
    print("  RESUMO DE VIOLAÇÕES POR EXECUÇÃO")
    print(f"{'='*60}")
    for questao_num, run_num, diretrizes in resultados:
        resumo = ", ".join(diretrizes) if diretrizes else "Nenhuma violação"
        print(f"  Questão {questao_num} | Run {run_num:02d}: {resumo}")
    print(f"{'='*60}")
