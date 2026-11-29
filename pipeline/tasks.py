# tasks.py
# Factory Pattern: cada função cria e retorna uma Task nova.
# Os agentes são recebidos como argumento — sem importação de instâncias globais.
# A consolidação de violações é feita 100% em Python (main.py) — o Agente 4 NÃO agrega violações.
from crewai import Task, Agent
from esquemas import (
    AnaliseDistratoresPrompt,
    AnaliseGabaritoCego,
    AnaliseBloom,
    AnaliseEnunciado,
)


# ---------------------------------------------------------------------------
# Task 1 — Nível Cognitivo (Diretrizes G1, G3)
# ---------------------------------------------------------------------------
def criar_task_bloom(agente: Agent) -> Task:
    return Task(
        description=(
            "Analise o item de múltipla escolha abaixo e classifique seu nível cognitivo.\n\n"
            "ITEM:\n{enunciado_e_alternativas}\n\n"
            "MATRIZ DE REFERÊNCIA:\n{matriz_bloom}\n\n"

            "CHECKLIST DE VIOLAÇÕES (True = falha detectada / False = aprovado):\n"
            "[G1] Marque True somente se o item exigir múltiplos conteúdos distintos ou múltiplos " "comportamentos cognitivos independentes. Um único conteúdo e uma única operação cognitiva " "é aprovado (False). Não infira desalinhamento com objetivo de aprendizagem não fornecido.\n"
            "[G3] Demanda cognitiva insuficiente: marque True APENAS se o item exigir mera evocação " "ou memorização de fatos e definições diretas, sem requerer aplicação, análise ou " "raciocínio em contexto novo. Não infira cópia literal sem ter o material-fonte fornecido; " "avalie puramente se o processo mental exigido é de nível superior.\n\n"
            "Para cada violação detectada, inclua-a em 'violacoes' com:\n"
            "  - diretriz: código exato (ex: 'G3')\n"
            "  - descricao: descrição objetiva da violação\n"
            "NÃO avalie correção factual do conteúdo de domínio."
        ),
        expected_output=(
            "JSON com: nivel_cognitivo, justificativa, "
            "lista violacoes (diretriz + descricao) e flags booleanas "
            "flag_g1_conteudo_multiplo e flag_g3_demanda_cognitiva_insuficiente."
        ),
        agent=agente,
        output_pydantic=AnaliseBloom,
        context=[],
    )


# ---------------------------------------------------------------------------
# Task 2 — Qualidade do Enunciado (Diretrizes G2, G4-G7, G11–G17)
# ---------------------------------------------------------------------------
def criar_task_enunciado(agente: Agent) -> Task:
    return Task(
        description=(
            "Sua tarefa é auditar APENAS o enunciado de um item de avaliação (ignore as alternativas e a exatidão factual do conteúdo).\n\n"
            "ENUNCIADO PARA ANÁLISE:\n"
            "{enunciado}\n\n"
            "PROCEDIMENTO DE AVALIAÇÃO:\n"
            "1. Leia criticamente o enunciado.\n"
            "2. Avalie cada critério do checklist e marque a flag como True APENAS se a "
            "VIOLAÇÃO/FALHA ocorrer (False se estiver correto).\n"
            "\n"
            "CHECKLIST DE VIOLAÇÕES (True = falha detectada / False = aprovado):\n"
            "[G2] Conteúdo irrelevante, trivial ou sem valor de avaliação acadêmica/profissional.\n"
            "[G4] Dependência de leitura de outros itens do teste para compreensão.\n"
            "[G5] O conteúdo apresenta especificidade extrema (detalhe irrelevante de rodapé) ou generalidade extrema.\n"
            "[G6] Avaliação de opinião pessoal/subjetiva em vez de conhecimento objetivo.\n"
            "[G7] Presença de ambiguidade proposital ou pegadinha.\n"
            "[G11] Presença de erros de digitação, caracteres corrompidos ou falhas de formatação.\n"
            "[G12] Incorreção gramatical, de pontuação, ortografia ou capitalização.\n"
            "[G13] Enunciado prolixo, com repetições desnecessárias de blocos inteiros de texto.\n"
            " - EXCEÇÃO PARA G13: Enunciados extensos que descrevem regras, restrições ou dados necessários ao problema NÃO são prolixos. "
            "Marque True apenas se houver trechos repetidos/redundantes que poderiam ser removidos sem alterar a tarefa.\n"
            "[G14] Instruções ambíguas: não está claro o que o aluno deve fazer ou responder.\n"
            "[G15] Enunciado desfocado (unfocused stem) sem a ideia ou problema central.\n"
            " - CRITÉRIO PARA G15 (Teste da Folha Coberta): O enunciado deve explicitar a pergunta ou problema central, permitindo entender a tarefa antes de ler as alternativas. "
            "[G16] Verborragia ornamental e contextualização decorativa sem função avaliativa (Window Dressing).\n"
            "DESAMBIGUAÇÃO: Se o problema for a repetição de conceito técnico já dito, classifique como G13, e NÃO como G16. "
            "EXCEÇÃO: Estudos de caso, cenários técnicos de apoio para medir cognição superior NÃO são window dressing.\n"
            "[G17] Enunciado formulado na negativa (ex.: 'NÃO', 'EXCETO', 'INCORRETA') sem destaque visual (maiúsculas).\n\n"
            "REGRAS DE SAÍDA:\n"
            "- Inclua em 'violacoes' APENAS os objetos referentes às diretrizes marcadas como True. Não inclua diretrizes marcadas como False.\n"
            "- NÃO avalie as alternativas nem a precisão conceitual da matéria."
        ),
        expected_output=(
            "Objeto JSON bruto estruturado estritamente segundo o modelo AnaliseEnunciado, contendo flags booleanas "
            "G2 a G17 e lista de violacoes ativas."
        ),
        agent=agente,
        output_pydantic=AnaliseEnunciado,
        context=[],
    )


# ---------------------------------------------------------------------------
# Task 3 — Qualidade psicométrica dos distratores
# ---------------------------------------------------------------------------
def criar_task_distratores(agente: Agent) -> Task:
    return Task(
        description=(
            "Sua tarefa é analisar EXCLUSIVAMENTE a qualidade psicométrica dos "
                "DISTRATORES (alternativas incorretas) e a padronização das opções do item "
                "fornecido. Use o gabarito oficial abaixo somente para identificar e excluir a "
                "alternativa correta da lista de distratores; não reavalie nem altere o gabarito.\n\n"
                "ITEM COMPLETO:\n{enunciado_e_alternativas}\n\n"
                "GABARITO OFICIAL (referência para identificar a alternativa "
                "correta):\n{gabarito}\n\n"
                "PROCEDIMENTO PARA CADA DISTRATOR:\n"
                "1. Identifique o conceito ou elemento do enunciado mal aplicado ou "
                "ignorado.\n"
                "2. Explique em até 25 palavras por que um aluno com conhecimento "
                "parcial escolheria essa opção (misconception específico).\n"
                "3. Atribua plausibilidade de 1 a 5:\n"
                "1 = quase absurdo ou eliminável por leitura atenta; 2 = erro básico "
                "de conceito; 3 = má interpretação de conceito/restrição; 4 = erro "
                "sutil entre conceitos próximos; 5 = muito atraente, exige "
                "hesitação genuína.\n\n"
                "CHECKLIST DE VIOLAÇÕES (True = falha detectada / False = aprovado):\n"
                "[G21] Opções numéricas, datas ou sequências não seguem ordem "
                "aplicável.\n"
                "[G22] Alternativas se sobrepõem, não são mutuamente exclusivas ou "
                "uma implica/inclui outra.\n"
                "[G23] Opções têm conteúdo ou estrutura gramatical visivelmente "
                "heterogêneos.\n"
                "[G24] O comprimento das alternativas é muito desigual: \n"
                "uma significativamente mais longa ou mais curta que as demais.\n"
                "[G27] Opções formuladas negativamente (ex.: 'NÃO é', 'Inexistência "
                "de').\n"
                "[G28f] Existe distrator de plausibilidade 1 ou abertamente "
                "ridículo/desconectado.\n"
                "[G30] Distratores arbitrários, sem ligação com misconceptions de "
                "estudantes.\n"
                "[G31] Uso de humor, ironia ou termos jocosos inadequados.\n\n"
                "SAÍDA:\n"
                "- 'distratores': somente opções incorretas, excluindo "
                "obrigatoriamente a alternativa indicada pelo gabarito oficial, com "
                "alternativa, plausibilidade inteira de 1 a 5 e misconception. Nunca "
                "classifique a alternativa correta como distrator.\n"
                "- 'violacoes': para cada flag True, inclua diretriz, descricao "
                "objetiva (até 20 palavras) e sugestao acionável. Não inclua "
                "diretriz cuja flag seja False. Não avalie G29 nem a inclua em "
                "'violacoes'; o Python calcula essa diretriz a partir das "
                "plausibilidades atribuídas.\n"
                "- Preencha todas as flags do schema. Use o gabarito apenas para "
                "separar a resposta correta dos distratores; avalie a plausibilidade "
                "somente das alternativas incorretas."
        ),
        expected_output=(
            "JSON validado por AnaliseDistratoresPrompt: distratores, violacoes e flags "
            "G21–G24, G27, G28f e G30–G31."
        ),
        agent=agente,
        output_pydantic=AnaliseDistratoresPrompt,
        context=[],
    )




def criar_task_gabarito_cego(agente: Agent) -> Task:
    return Task(
        description=(
            "Realize uma AVALIAÇÃO CEGA do gabarito e das PISTAS ESTRUTURAIS, sem conhecimento "
            "prévio do gabarito oficial informado pelo autor.\n"
            "REGRA DE POLARIDADE: uma diretriz só é violação quando a condição indesejada está "
            "presente. A ausência de uma característica listada como risco não é violação. "
            "Escreva em 'violacoes' apenas problemas comprovados; nunca registre uma aprovação.\n\n"
            "ITEM COMPLETO:\n{enunciado_e_alternativas}\n\n"
            "ETAPA 1 — REPRESENTAÇÃO DO PROBLEMA:\n"
            "Identifique o que cada alternativa representa e transcreva os dados relevantes "
            "para uma estrutura explícita: use elemento→posição em problemas de ordenação, "
            "grupo→membros em problemas de atribuição, ou entidade→valor em outros formatos. "
            "Preserve os limites e a ordem indicados no enunciado; não misture elementos de "
            "grupos diferentes.\n\n"
            "ETAPA 2 — VERIFICAÇÃO DAS ALTERNATIVAS:\n"
            "Para cada alternativa, verifique CADA regra separadamente, uma por linha, indicando "
            "satisfeita ou violada e citando os elementos, grupos, valores ou posições que "
            "comprovam o resultado. Regras universais (como 'cada grupo') devem ser checadas "
            "em todos os grupos, sem inferir que estão satisfeitas porque valem para alguns. "
            "Não declare uma alternativa válida sem que todas as regras tenham sido satisfeitas.\n"
            "Se mais de uma alternativa parecer válida, faça uma segunda verificação independente "
            "de cada candidata: reconstrua sua representação e repita a checagem de todas as "
            "regras antes de concluir MULTIPLOS.\n"
            "Em 'gabarito_estimado', informe a letra A–Z se exatamente uma alternativa satisfizer "
            "todas as regras, NENHUM se nenhuma satisfizer e MULTIPLOS somente se duas ou mais "
            "passarem pela verificação completa.\n\n"

            "CHECKLIST DE VIOLAÇÕES (True = falha detectada / False = aprovado):\n"
            "[G28a] Termos absolutos funcionam como pista para eliminar ou escolher opção?\n"
            "[G28b] Uma opção repete palavras incomuns/idênticas do enunciado como pista visual?\n"
            "[G28c] Inconsistência gramatical deixa apenas uma opção gramaticalmente correta?\n"
            "[G28d] Uma opção é significativamente mais longa, detalhada ou qualificada que as demais?\n"
            "[G28e] Pares ou trincas de opções se anulam e revelam a resposta?\n\n"
            "SAÍDA CONCISA:\n"
            "Preencha justificativa_gabarito com um resumo verificável da representação adotada "
            "e das checagens de restrições; depois preencha gabarito_estimado com uma letra de A a Z, "
            "NENHUM ou MULTIPLOS, além das flags G28a–G28e e violacoes. "
            "Para cada pista estrutural detectada, inclua diretriz, descricao objetiva de até 20 palavras e "
            "sugestao acionável. Se False, não inclua a diretriz em violacoes. Não inclua "
            "G18, G19, G25 ou G26: esses critérios são verificados pelo Python. "
            "Não inclua gabarito oficial nem invente informação não presente no item."
        ),
        expected_output=(
            "JSON validado por AnaliseGabaritoCego contendo justificativa_gabarito, "
            "gabarito_estimado (A–Z, NENHUM ou MULTIPLOS), violacoes e flags G28a–G28e."
        ),
        agent=agente,
        output_pydantic=AnaliseGabaritoCego,
        context=[],
    )