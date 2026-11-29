# esquemas.py
# Schemas Pydantic alinhados às diretrizes de Haladyna, Downing & Rodriguez (2002).
from __future__ import annotations

import re

from pydantic import BaseModel, Field, model_validator
from typing import List, Literal, Optional


# ---------------------------------------------------------------------------
# Agente 1: agente_nivel_cognitivo_bloom
# Diretrizes: G1, G3
# ---------------------------------------------------------------------------

class ViolacaoBloom(BaseModel):
    """Violação detectada pelo agente_nivel_cognitivo_bloom."""
    agente_origem: str = Field(default="agente_nivel_cognitivo_bloom")
    diretriz: str = Field(description="Código da diretriz violada (ex: G1, G7).")
    descricao: str = Field(description="Descrição objetiva da violação.")

    @model_validator(mode="after")
    def _force_fields(self) -> "ViolacaoBloom":
        # agente_origem é sempre fixo — não pode ser inferido ou sobrescrito pelo LLM
        object.__setattr__(self, "agente_origem", "agente_nivel_cognitivo_bloom")
        return self


class AnaliseBloom(BaseModel):
    nivel_cognitivo: str = Field(
        description="Nível de Bloom: Lembrar | Compreender | Aplicar | Analisar | Avaliar | Criar."
    )
    justificativa: str = Field(
        description="Justificativa breve (1-2 frases) baseada no esforço mental real exigido."
    )
    violacoes: List[ViolacaoBloom] = Field(
        default_factory=list,
        description="Lista de violações G1/G3 detectadas (vazia se nenhuma)."
    )
    # Flags de conveniência (True = violação detectada) — redundantes com violacoes, mantidas para legibilidade
    flag_g1_conteudo_multiplo: bool = Field(default=False, description="[G1] Múltiplos conteúdos/comportamentos no item.")
    flag_g3_demanda_cognitiva_insuficiente: bool = Field(
        default=False,
        description="[G3] O item exige apenas evocação ou memorização, sem raciocínio de nível superior.",
    )


class RespostaGabarito(BaseModel):
    """Resposta e verificação de existência de alternativa correta."""
    gabarito: Optional[Literal["A", "B", "C", "D", "E"]] = Field(
        description="Letra da alternativa correta; None se nenhuma responder ao comando."
    )
    nenhuma_alternativa_correta: bool = Field(
        description="True se nenhuma alternativa responder corretamente ao comando."
    )

    @model_validator(mode="after")
    def _validar_consistencia_gabarito(self) -> "RespostaGabarito":
        if self.nenhuma_alternativa_correta and self.gabarito is not None:
            raise ValueError(
                "gabarito deve ser None quando nenhuma alternativa é correta."
            )
        if not self.nenhuma_alternativa_correta and self.gabarito is None:
            raise ValueError(
                "gabarito deve conter uma letra quando há alternativa correta."
            )
        return self


class ViolacaoEstrutural(BaseModel):
    diretriz: str
    descricao: str
    sugestao: str = ""


class AnaliseGabarito(BaseModel):
    gabarito_validado: bool
    justificativa_gabarito: str
    violacoes: List[ViolacaoEstrutural] = Field(default_factory=list)
    flag_g18_quantidade_opcoes: bool = False
    flag_g19_gabarito_invalido_ou_multiplo: bool = False
    flag_g25_nenhuma_das_anteriores: bool = False
    flag_g26_todas_as_anteriores: bool = False
    flag_g28a_determinantes_absolutos: bool = False
    flag_g28b_clang: bool = False
    flag_g28c_inconsistencia_gramatical: bool = False
    flag_g28d_gabarito_conspicuo: bool = False
    flag_g28e_anulacao_pares: bool = False


class AnaliseGabaritoCego(BaseModel):
    justificativa_gabarito: str
    gabarito_estimado: str = Field(
        pattern=r"^(?:[A-Z]|NENHUM|MULTIPLOS)$",
    )
    violacoes: List[ViolacaoEstrutural] = Field(default_factory=list)
    flag_g28a_determinantes_absolutos: bool = Field(
        default=False,
        description="True somente se o termo absoluto funcionar como pista, não apenas por aparecer.",
    )
    flag_g28b_clang: bool = Field(
        default=False,
        description="True somente se a repetição de termos funcionar como pista visual relevante.",
    )
    flag_g28c_inconsistencia_gramatical: bool = Field(
        default=False,
        description="True somente se a inconsistência gramatical revelar a resposta.",
    )
    flag_g28d_gabarito_conspicuo: bool = Field(
        default=False,
        description="True somente se uma alternativa for claramente mais longa/detalhada e isso criar pista.",
    )
    flag_g28e_anulacao_pares: bool = Field(
        default=False,
        description="True somente se alternativas se anularem e revelarem a resposta.",
    )


# ---------------------------------------------------------------------------
# Agente 2: agente_qualidade_enunciado
# Diretrizes: G2, G4, G5, G6, G7, G11–G17
# ---------------------------------------------------------------------------

class ViolacaoEnunciado(BaseModel):
    """Violação detectada pelo agente_qualidade_enunciado."""
    agente_origem: str = Field(default="agente_qualidade_enunciado")
    diretriz: str = Field(description="Código da diretriz violada (ex: G15).")
    descricao: str = Field(description="Descrição objetiva da violação.")
    sugestao: str = Field(description="Sugestão de correção direta e acionável.")

    @model_validator(mode="after")
    def _force_fields(self) -> "ViolacaoEnunciado":
        object.__setattr__(self, "agente_origem", "agente_qualidade_enunciado")
        return self


class AnaliseEnunciado(BaseModel):
    violacoes: List[ViolacaoEnunciado] = Field(
        default_factory=list,
        description="Violações de G2, G4–G7 e G11–G17 detectadas no enunciado."
    )
    # Flags de conveniência
    flag_g2_conteudo_trivial: bool = Field(default=False)
    flag_g4_dependencia_entre_itens: bool = Field(default=False)
    flag_g5_especificidade_extrema: bool = Field(default=False)
    flag_g6_opiniao: bool = Field(default=False)
    flag_g7_armadilha: bool = Field(default=False)
    flag_g11_erros_formatacao: bool = Field(default=False)
    flag_g12_erros_gramaticais: bool = Field(default=False)
    flag_g13_leitura_excessiva: bool = Field(default=False)
    flag_g14_instrucoes_ambiguas: bool = Field(default=False)
    flag_g15_stem_vago: bool = Field(default=False)
    flag_g16_window_dressing: bool = Field(default=False)
    flag_g17_negativa_sem_destaque: bool = Field(default=False)

# ---------------------------------------------------------------------------
# Agente 3: agente_analise_distratores
# Diretrizes: G21–G24, G27, G28f, G30–G31; G29 é calculada em main.py
# ---------------------------------------------------------------------------

class G28Subcriterios(BaseModel):
    """
    Subcritérios de G28 avaliados ao nível do item (não por alternativa).
    None = subcritério não avaliado → g28_incompleto será sinalizado no auditor.
    True = problema detectado | False = verificado e aprovado.
    """
    g28b_associacao_clang: Optional[bool] = Field(
        default=None,
        description="[G28b] True se alternativa ecoa palavra-chave do enunciado (clang)."
    )
    g28c_inconsistencia_gramatical: Optional[bool] = Field(
        default=None,
        description="[G28c] True se inconsistência gramatical sinaliza (in)correção."
    )
    g28e_pares_que_se_anulam: Optional[bool] = Field(
        default=None,
        description="[G28e] True se par/trinca de alternativas se anula revelando a resposta."
    )
    g28f_distrator_absurdo: Optional[bool] = Field(
        default=None,
        description="[G28f] True se algum distrator é ridículo/eliminável sem reflexão."
    )

    @property
    def todos_verificados(self) -> bool:
        """True se todos os 4 subcritérios LLM foram efetivamente avaliados (não None)."""
        return all(
            v is not None for v in [
                self.g28b_associacao_clang,
                self.g28c_inconsistencia_gramatical,
                self.g28e_pares_que_se_anulam,
                self.g28f_distrator_absurdo,
            ]
        )

    @property
    def subcritérios_positivos(self) -> list[str]:
        """Retorna lista de subcritérios com problema detectado (True)."""
        mapa = {
            "G28b": self.g28b_associacao_clang,
            "G28c": self.g28c_inconsistencia_gramatical,
            "G28e": self.g28e_pares_que_se_anulam,
            "G28f": self.g28f_distrator_absurdo,
        }
        return [k for k, v in mapa.items() if v is True]


class DetalheAlternativa(BaseModel):
    alternativa: str = Field(
        pattern=r"^[A-Z]$",
        description="Letra da alternativa.",
    )
    classificacao: Literal["Gabarito", "Distrator"] = Field(
        description="'Gabarito' se for a resposta correta, 'Distrator' se incorreta."
    )
    plausibilidade: int = Field(ge=0, le=5,
        description=(
            "Escala ordinal de plausibilidade SOMENTE para Distratores: "
            "0 = absurdo/irrelevante, sem ancoragem no domínio e eliminável por conhecimento trivial; "
            "1 = fraco/ineficaz, eliminável por análise lógica superficial; "
            "2 = erro básico, captura equívoco conceitual primário ou falha direta de cálculo/interpretação; "
            "3 = interpretação equivocada de regra, propriedade ou algoritmo do problema; "
            "4 = erro sutil, plausível para estudantes intermediários; "
            "5 = misconception convincente, tecnicamente incorreto mas altamente persuasivo e discriminativo. "
            "Aceita somente inteiros de 0 a 5. Para o Gabarito, SEMPRE use 0."
        )
    )
    misconception: str = Field(
        description=(
            "Para Distratores: equívoco de raciocínio que levaria um aluno a escolher esta opção. "
            "Para o Gabarito: 'Resposta correta' (sem necessidade de justificar o erro)."
        )
    )


class DetalheDistrator(BaseModel):
    alternativa: str = Field(pattern=r"^[A-Z]$")
    plausibilidade: int = Field(ge=1, le=5)
    misconception: str


class AnaliseDistratoresPrompt(BaseModel):
    distratores: List[DetalheDistrator]
    violacoes: List[ViolacaoEstrutural] = Field(default_factory=list)
    flag_g21_ordem_logica: bool = False
    flag_g22_sobreposicao: bool = False
    flag_g23_heterogeneidade: bool = False
    flag_g24_tamanho_discrepante: bool = False
    flag_g27_opcao_negativa: bool = False
    flag_g28f_distrator_absurdo: bool = False
    flag_g30_sem_erro_tipico: bool = False
    flag_g31_humor_inadequado: bool = False


class ViolacaoDistrator(BaseModel):
    """Violação de distratores detectada pelo agente ou pelo pós-processamento."""
    agente_origem: str = Field(default="agente_analise_distratores")
    diretriz: str = Field(description="Código da diretriz violada (ex: G19, G28a, G29).")
    descricao: str = Field(description="Descrição objetiva da violação.")
    sugestao: Optional[str] = Field(default=None, description="Sugestão de correção acionável, quando disponível.")
    alternativa_referenciada: Optional[str] = Field(
        default=None,
        description=(
            "[Apenas para G29] Letra da alternativa implausível (ex: 'A', 'B'). "
            "Obrigatório para violações G29. Null para outras diretrizes."
        )
    )

class AnaliseDistratores(BaseModel):
    gabarito_unico_confirmado: bool = Field(
        description="[G19] True se apenas uma alternativa é correta e isso foi demonstrado."
    )
    validacao_gabarito: str = Field(
        description="Demonstração objetiva (1-3 frases) de que o gabarito é a única resposta correta."
    )
    alternativas: List[DetalheAlternativa] = Field(description="Análise individual de todas as alternativas.")
    g28_subcriterios: G28Subcriterios = Field(
        default_factory=G28Subcriterios,
        description="Os 4 subcritérios de G28 avaliados ao nível do item. None = não avaliado."
    )
    violacoes: List[ViolacaoDistrator] = Field(
        default_factory=list,
        description=(
            "Lista de violações G21–G24 e G27–G31, incluindo G29 calculada no pós-processamento."
        )
    )
    # Flags globais de conveniência
    flag_g18_num_alternativas_insuficiente: bool = Field(default=False)
    flag_g19_gabarito_ambiguo: bool = Field(default=False)
    flag_g21_ordem_ilógica: bool = Field(default=False)
    flag_g22_sobreposicao: bool = Field(default=False)
    flag_g23_heterogeneas: bool = Field(default=False)
    flag_g24_tamanho_discrepante: bool = Field(default=False)
    flag_g25_nda_indevida: bool = Field(default=False)
    flag_g26_todas_anteriores: bool = Field(default=False)
    flag_g27_negativa_nas_alternativas: bool = Field(default=False)
    flag_g30_sem_misconception_real: bool = Field(default=False)
    flag_g31_humor_inadequado: bool = Field(default=False)

    def reconciliar_g28(self) -> "AnaliseDistratores":
        """Alinha G28f à plausibilidade e descarta violações invertidas (False positivo).

        G28f é True se algum DISTRATOR tem plausibilidade 1 ou é explicitamente ridículo.
        Textos do tipo 'nenhuma alternativa é absurda' descrevem o estado aprovado
        e não podem permanecer em 'violacoes'.
        """
        letras_absurdas = [
            str(a.alternativa).strip().upper()[-1]
            for a in self.alternativas
            if a.classificacao == "Distrator" and a.plausibilidade <= 1
        ]
        tem_absurdo = bool(letras_absurdas) or (
            self.g28_subcriterios.g28f_distrator_absurdo is True
        )
        self.g28_subcriterios.g28f_distrator_absurdo = tem_absurdo

        def _g28f_invertida(descricao: str) -> bool:
            texto = (descricao or "").lower()
            return bool(re.search(
                r"(nenhum[ae]?\s+(alternativa|distrator)|n[aã]o h[aá].{0,40}(absur|ridícul)|"
                r"sem (distrator|alternativa)s?\s+(absur|ridícul)|n[aã]o (é|sao|são)\s+(absurda|ridícul))",
                texto,
            ))

        mapa_flags = {
            "G28b": self.g28_subcriterios.g28b_associacao_clang,
            "G28c": self.g28_subcriterios.g28c_inconsistencia_gramatical,
            "G28e": self.g28_subcriterios.g28e_pares_que_se_anulam,
        }
        filtradas: List[ViolacaoDistrator] = []
        for v in self.violacoes:
            if v.diretriz == "G28f":
                if not tem_absurdo or _g28f_invertida(v.descricao):
                    continue
                filtradas.append(v)
                continue
            if v.diretriz in mapa_flags and mapa_flags[v.diretriz] is not True:
                continue
            filtradas.append(v)

        if tem_absurdo and not any(v.diretriz == "G28f" for v in filtradas):
            letras = ", ".join(letras_absurdas) or "não identificada"
            filtradas.append(ViolacaoDistrator(
                diretriz="G28f",
                descricao=(
                    f"Distrator(es) de plausibilidade 1 ou explicitamente absurdo(s): {letras}."
                ),
                alternativa_referenciada=letras_absurdas[0] if letras_absurdas else None,
            ))

        self.violacoes = filtradas
        return self


class ViolacaoAgregada(BaseModel):
    """Violação unificada, montada pelo main.py a partir dos outputs dos 3 agentes upstream."""
    agente_origem: str = Field(description="Nome do agente de origem (hardcoded no schema de origem).")
    diretriz: str = Field(description="Código da diretriz violada (ex: G15, G28a).")
    descricao: str = Field(description="Descrição da violação.")
    sugestao: Optional[str] = None
# ---------------------------------------------------------------------------