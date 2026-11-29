# gerador_relatorio.py
# Relatórios de auditoria com análises e violações identificadas.
import os
import csv
import tempfile
from datetime import datetime


DIRETRIZES_CSV = tuple(
    f"g{numero}{sufixo}"
    for numero in range(1, 32)
    if numero not in {8, 9, 10, 20}
    for sufixo in (("a", "b", "c", "d", "e", "f") if numero == 28 else ("",))
)
CAMPOS_CSV = (
    "id_questao",
    "execucao",
    "tempo_total_segundos",
    "tempo_bloom_segundos",
    "tempo_enunciado_segundos",
    "tempo_distratores_segundos",
    "tempo_gabarito_cego_segundos",
    "falhas_validacao",
    "nivel_bloom",
    "plausibilidade_media",
    "alerta_gabarito",
    "gabarito_oficial",
    "gabarito_agente",
    "nenhuma_alternativa_correta",
    "confere_gabarito",
    "diretrizes_violadas",
    *DIRETRIZES_CSV,
)
CAMPOS_CSV_OBSOLETOS = {
    "veredito",
    "nota_enunciado",
    "n_criticas",
    "n_moderadas",
    "n_leves",
}
COLUNAS_GABARITO_CSV = (
    "gabarito_oficial",
    "gabarito_agente",
    "nenhuma_alternativa_correta",
    "confere_gabarito",
)
def _formatar_diretrizes_violadas(violacoes: list[dict]) -> str:
    if not violacoes:
        return "Nenhuma"
    diretrizes = dict.fromkeys(
        str(violacao.get("diretriz", "")).strip()
        for violacao in violacoes
        if isinstance(violacao, dict) and violacao.get("diretriz")
    )
    return ", ".join(diretrizes) if diretrizes else "Nenhuma"


def _resumo_diretrizes_csv(linha: dict) -> str:
    return _formatar_diretrizes_violadas([
        {"diretriz": diretriz[0].upper() + diretriz[1:]}
        for diretriz in DIRETRIZES_CSV
        if str(linha.get(diretriz, "")).strip() in {"1", "True", "true"}
    ])


def _flags_ativas(dicionario: dict, prefixo: str = "flag_") -> list[str]:
    return [
        k.upper().replace(prefixo.upper(), "")
        for k, v in dicionario.items()
        if k.startswith(prefixo) and v is True
    ]


def _formatar_bloom(dados: dict) -> str:
    linhas = [
        f"  Nível Cognitivo : {dados.get('nivel_cognitivo', 'N/A')}",
        f"  Justificativa   : {dados.get('justificativa', 'N/A')}",
    ]
    violacoes = dados.get("violacoes", [])
    if violacoes:
        linhas.append("  Violações (G1, G3):")
        for v in violacoes:
            if isinstance(v, dict):
                linhas.append(f"    [{v.get('diretriz','?')}] {v.get('descricao','')}")
    else:
        linhas.append("  Violações (G1, G3): Nenhuma detectada.")
    return "\n".join(linhas)


def _formatar_enunciado(dados: dict) -> str:
    linhas = []
    violacoes = dados.get("violacoes", [])
    if violacoes:
        linhas.append("  Violações (G2, G4–G7, G11–G17):")
        for v in violacoes:
            if isinstance(v, dict):
                linhas.append(f"    [{v.get('diretriz','?')}] {v.get('descricao','')}")
                if v.get("sugestao"):
                    linhas.append(f"         → Sugestão: {v.get('sugestao')}")
    else:
        linhas.append("  Violações (G2, G4–G7, G11–G17): Nenhuma detectada.")
    return "\n".join(linhas)


def _formatar_distratores(dados: dict, auditoria: dict | None = None) -> str:
    auditoria = auditoria or {}
    if "gabarito_estimado" in auditoria:
        estimativa = auditoria.get("gabarito_estimado") or "N/A"
        linhas = [
            f"  Resolução cega          : {estimativa}",
            f"  Justificativa           : {auditoria.get('justificativa_gabarito_cego', 'N/A')}",
            f"  Confere com o oficial   : {'Sim' if auditoria.get('confere_gabarito') else 'Não'}",
        ]
    else:
        linhas = [
            f"  Gabarito único confirmado: "
            f"{'Sim' if dados.get('gabarito_unico_confirmado') else 'NÃO'}",
            f"  Validação do Gabarito    : {dados.get('validacao_gabarito', 'N/A')}",
        ]

    # G28 subcritérios
    g28 = dados.get("g28_subcriterios", {})
    if g28:
        problemas_g28 = [k for k, v in g28.items() if v is True]
        nao_verificados = [k for k, v in g28.items() if v is None]
        linhas.append(f"  G28 Subcritérios com problema: {problemas_g28 if problemas_g28 else 'Nenhum'}")
        if nao_verificados:
            linhas.append(f"  G28 Subcritérios NÃO verificados: {nao_verificados}")

    # Alternativas
    alternativas = dados.get("alternativas", [])
    distratores = dados.get("distratores", [])
    if alternativas or distratores:
        linhas.append("  Alternativas:")
        for alt in alternativas:
            if isinstance(alt, dict):
                classificacao = alt.get('classificacao', '?')
                if classificacao == "Gabarito":
                    linhas.append(f"    [{alt.get('alternativa','?')}] {classificacao}")
                else:
                    linhas.append(
                        f"    [{alt.get('alternativa','?')}] {classificacao} "
                        f"(Plausibilidade: {alt.get('plausibilidade','?')}/5)"
                    )
                linhas.append(f"         → {alt.get('misconception', '')}")
        for alt in distratores:
            if isinstance(alt, dict):
                linhas.append(
                    f"    [{alt.get('alternativa', '?')}] Distrator "
                    f"(Plausibilidade: {alt.get('plausibilidade', '?')}/5)"
                )
                linhas.append(f"         → {alt.get('misconception', '')}")

    # Violações
    violacoes = dados.get("violacoes", [])
    if violacoes:
        linhas.append("  Violações (G21–G24, G27–G31):")
        for v in violacoes:
            if isinstance(v, dict):
                linhas.append(f"    [{v.get('diretriz','?')}] {v.get('descricao','')}")
    else:
        linhas.append("  Violações (G21–G24, G27–G31): Nenhuma detectada.")

    return "\n".join(linhas)


def _formatar_consolidacao_violacoes(dados: dict) -> str:
    linhas = []

    if dados.get("g28_incompleto"):
        linhas.append("  [G28] Avaliação incompleta: nem todos os subcritérios foram verificados.")

    violacoes = dados.get("violacoes_agregadas", [])
    if violacoes:
        linhas.append(f"\n  Violações Agregadas ({len(violacoes)}):")
        for v in violacoes:
            if isinstance(v, dict):
                violacao = v
            elif callable(getattr(v, "model_dump", None)):
                violacao = v.model_dump()
            else:
                violacao = {
                    "agente_origem": "?",
                    "diretriz": "?",
                    "descricao": str(v),
                }

            origem = violacao.get("agente_origem", "?")
            diretriz = violacao.get("diretriz", "?")
            descricao = violacao.get("descricao", "")
            linhas.append(f"    [{diretriz}] {descricao}")
            linhas.append(f"         ↳ origem: {origem}")
            if violacao.get("sugestao"):
                linhas.append(f"         ↳ sugestão: {violacao['sugestao']}")
    else:
        linhas.append("\n  Violações Agregadas: Nenhuma.")

    return "\n".join(linhas)


def _formatar_tempo(segundos) -> str:
    try:
        return f"{float(segundos):.2f} s"
    except (TypeError, ValueError):
        return "N/A"


def _formatar_falhas_validacao(falhas: list) -> str:
    if not falhas:
        return "  Falhas de validação: Nenhuma."
    linhas = ["  Falhas de validação:"]
    for falha in falhas:
        if isinstance(falha, dict):
            linhas.append(
                f"    [{falha.get('analise', '?')}] "
                f"{falha.get('tipo', 'Erro')}: {falha.get('mensagem', '')}"
            )
    return "\n".join(linhas)


def gerar_relatorio_txt(
    dados_bloom: dict,
    dados_enunciado: dict,
    dados_distratores: dict,
    dados_auditoria: dict,
    questao_dados: dict,
    caminho_saida: str,
):
    diretorio = os.path.dirname(caminho_saida)
    if diretorio and not os.path.exists(diretorio):
        os.makedirs(diretorio)

    linhas = [
        "=" * 80,
        "       RELATÓRIO DE AUDITORIA DE ITEM — HALADYNA ET AL. (2002)       ",
        "=" * 80,
        f"  Data     : {datetime.now().strftime('%d/%m/%Y às %H:%M:%S')}",
        f"  Gabarito : {questao_dados.get('gabarito', 'N/A')}",
        f"  Tempo total da questão: {_formatar_tempo(dados_auditoria.get('tempo_total_segundos'))}",
        "  Tempo por análise:",
        *[
            f"    - {nome}: {_formatar_tempo(dados_auditoria.get('tempo_por_analise', {}).get(nome))}"
            for nome in ("bloom", "enunciado", "distratores", "gabarito_cego")
        ],
        _formatar_falhas_validacao(dados_auditoria.get("falhas_validacao", [])),
        "=" * 80,
        "",
        "1. NÍVEL COGNITIVO (G1, G3)",
        "-" * 40,
        _formatar_bloom(dados_bloom),
        "",
        "2. QUALIDADE DO ENUNCIADO (G2, G4–G7, G11–G17)",
        "-" * 40,
        _formatar_enunciado(dados_enunciado),
        "",
        "3. GABARITO CEGO E DISTRATORES (G18–G19, G21–G31)",
        "-" * 40,
        _formatar_distratores(dados_distratores, dados_auditoria),
        "",
        "=" * 80,
        "4. CONSOLIDAÇÃO DAS VIOLAÇÕES",
        "=" * 80,
        _formatar_consolidacao_violacoes(dados_auditoria),
        "",
        "=" * 80,
    ]

    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas))

    print(f"\n[OK] Relatório gerado em: '{caminho_saida}'")


def gerar_relatorio_csv(
    dados_bloom: dict,
    dados_enunciado: dict,
    dados_distratores: dict,
    dados_auditoria: dict,
    id_questao: str,
    execucao: int,
    caminho_saida: str,
):
    """Acrescenta uma linha estruturada por questão e execução."""
    diretorio = os.path.dirname(caminho_saida)
    if diretorio and not os.path.exists(diretorio):
        os.makedirs(diretorio)

    validar_cabecalho_csv(caminho_saida)

    violacoes = dados_auditoria.get("violacoes_agregadas", [])
    diretrizes_violadas = {
        str(v.get("diretriz", "")).strip().lower()
        for v in violacoes
        if isinstance(v, dict)
    }

    alternativas = dados_distratores.get("alternativas", [])
    distratores = dados_distratores.get("distratores", []) or [
        alternativa
        for alternativa in alternativas
        if alternativa.get("classificacao") == "Distrator"
    ]
    distratores = [
        alternativa
        for alternativa in distratores
        if isinstance(alternativa.get("plausibilidade"), (int, float))
    ]
    plausibilidades = [alternativa["plausibilidade"] for alternativa in distratores]
    plausibilidade_media = (
        sum(plausibilidades) / len(plausibilidades) if plausibilidades else None
    )

    linha = {
        "id_questao": id_questao,
        "execucao": execucao,
        "tempo_total_segundos": round(float(dados_auditoria.get("tempo_total_segundos", 0) or 0), 2),
        "tempo_bloom_segundos": round(float(dados_auditoria.get("tempo_por_analise", {}).get("bloom", 0) or 0), 2),
        "tempo_enunciado_segundos": round(float(dados_auditoria.get("tempo_por_analise", {}).get("enunciado", 0) or 0), 2),
        "tempo_distratores_segundos": round(float(dados_auditoria.get("tempo_por_analise", {}).get("distratores", 0) or 0), 2),
        "tempo_gabarito_cego_segundos": round(float(dados_auditoria.get("tempo_por_analise", {}).get("gabarito_cego", 0) or 0), 2),
        "falhas_validacao": " | ".join(
            f"{falha.get('analise', '?')}: {falha.get('tipo', 'Erro')}: {falha.get('mensagem', '')}"
            if isinstance(falha, dict) else str(falha)
            for falha in dados_auditoria.get("falhas_validacao", [])
        ) if dados_auditoria.get("falhas_validacao") else "Nenhuma",
        "nivel_bloom": dados_bloom.get("nivel_cognitivo", ""),
        "plausibilidade_media": plausibilidade_media,
        "alerta_gabarito": dados_auditoria.get("alerta_gabarito", ""),
        "gabarito_oficial": dados_auditoria.get("gabarito_oficial", ""),
        "gabarito_agente": dados_auditoria.get("gabarito_agente", ""),
        "nenhuma_alternativa_correta": (
            int(dados_auditoria["nenhuma_alternativa_correta"])
            if "nenhuma_alternativa_correta" in dados_auditoria
            else ""
        ),
        "confere_gabarito": (
            int(dados_auditoria["confere_gabarito"])
            if "confere_gabarito" in dados_auditoria
            else ""
        ),
        "diretrizes_violadas": _formatar_diretrizes_violadas(violacoes),
    }
    linha.update({diretriz: int(diretriz in diretrizes_violadas) for diretriz in DIRETRIZES_CSV})

    campos = CAMPOS_CSV
    escrever_cabecalho = not os.path.exists(caminho_saida) or os.path.getsize(caminho_saida) == 0
    with open(caminho_saida, "a", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        if escrever_cabecalho:
            escritor.writeheader()
        escritor.writerow(linha)


def validar_cabecalho_csv(caminho_saida: str) -> None:
    """Migra o cabeçalho anterior e recusa outros esquemas incompatíveis."""
    if not os.path.exists(caminho_saida) or os.path.getsize(caminho_saida) == 0:
        return
    with open(caminho_saida, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        cabecalho = leitor.fieldnames or []
        cabecalho_migravel = (
            "id_questao" in cabecalho
            and all(
                campo in CAMPOS_CSV
                or campo in CAMPOS_CSV_OBSOLETOS
                or _eh_coluna_diretriz(campo)
                for campo in cabecalho
            )
        )
        migrar = cabecalho != list(CAMPOS_CSV) and cabecalho_migravel
        linhas = list(leitor) if migrar or cabecalho == list(CAMPOS_CSV) else []
        if cabecalho == list(CAMPOS_CSV) and any(
            linha.get("diretrizes_violadas", "") != _resumo_diretrizes_csv(linha)
            for linha in linhas
        ):
            migrar = True
    if migrar:
        diretorio = os.path.dirname(os.path.abspath(caminho_saida))
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            newline="",
            dir=diretorio,
            delete=False,
        ) as temporario:
            escritor = csv.DictWriter(temporario, fieldnames=CAMPOS_CSV)
            escritor.writeheader()
            escritor.writerows(
                {
                    **{campo: linha.get(campo, "") for campo in CAMPOS_CSV},
                    "diretrizes_violadas": _resumo_diretrizes_csv(linha),
                }
                for linha in linhas
            )
            caminho_temporario = temporario.name
        os.replace(caminho_temporario, caminho_saida)
        return
    if cabecalho != list(CAMPOS_CSV):
        raise ValueError(
            f"O CSV '{caminho_saida}' tem cabeçalho incompatível. "
            "Use um arquivo novo ou migre-o antes de continuar."
        )


def _eh_coluna_diretriz(campo: str) -> bool:
    codigo = campo.lower()
    if not codigo.startswith("g"):
        return False
    sufixo = codigo[1:]
    return sufixo.isdigit() or (
        sufixo.startswith("28")
        and len(sufixo) == 3
        and sufixo[2] in "abcdef"
    )