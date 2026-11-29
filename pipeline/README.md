# Pipeline de auditoria de questões de múltipla escolha

Código do sistema descrito no Trabalho de Conclusão de Curso **"Proposta e Avaliação de Agentes de LLM Independentes para a Detecção de Falhas de Redação em Questões de Múltipla Escolha"** (Nicole Alves Rodrigues, Instituto Federal Goiano – Campus Iporá, 2026).

Para cada questão, quatro agentes independentes (CrewAI + Ollama, modelo local Gemma 3 12B) analisam o nível cognitivo (Taxonomia de Bloom), a redação do enunciado, os distratores e a resolução cega do item. O código Python valida as saídas com esquemas Pydantic, aplica as verificações determinísticas (G18, G19, G25, G26 e G29) e consolida as violações das diretrizes de Haladyna, Downing e Rodriguez (2002) em um relatório TXT por execução e em um CSV unificado.

Os laudos gerados nas execuções do TCC estão nas pastas `OBI/`, `QCONCURSOS/` e `WAPLA/` deste repositório.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `agentes.py` | Definição dos quatro agentes e da configuração do modelo |
| `tasks.py` | *Prompts* (tarefas) de cada agente |
| `esquemas.py` | Esquemas Pydantic de saída de cada agente |
| `main.py` | Execução paralela das análises, verificações em Python e consolidação |
| `gerador_relatorio.py` | Geração do relatório TXT e do CSV |
| `modelfile` | Configuração do modelo no Ollama (janela de contexto de 16.384 tokens) |
| `questoes.py` | As 80 questões da OBI auditadas (Q1 a Q80) |
| `requirements.txt` | Dependências Python |

## Configuração usada no TCC

- Python 3.12.0, CrewAI 1.15.18, Pydantic 2.12.5, Ollama 0.40.16
- Modelo `gemma3:12b` (quantização Q4_K_M), com a tag local `gemma3-12b-16k`
- Temperatura 0,1, sem semente fixa: as saídas podem variar entre execuções
- Limite de saída de 10.000 tokens e tempo limite de 1.800 s por chamada

## Como executar

1. Instale o [Ollama](https://ollama.com/) e crie a tag do modelo:

   ```
   ollama pull gemma3:12b
   ollama create gemma3-12b-16k -f modelfile
   ```

2. Crie o ambiente virtual e instale as dependências:

   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # Windows (PowerShell)
   source .venv/bin/activate         # Linux/macOS
   pip install -r requirements.txt
   ```

3. Com o Ollama em execução, rode o pipeline (no TCC, foram duas execuções por questão):

   ```
   python main.py --runs 2
   ```

Os relatórios são gravados na pasta `relatorios/`: um `.txt` por questão e execução e o arquivo `relatorio_auditoria_unificado.csv`.

## Questões

`questoes.py` contém as 80 questões da OBI (modalidade Iniciação) usadas no TCC, obtidas do banco [obi-iniciacao-questoes](https://github.com/MateusBrunozi/obi-iniciacao-questoes). As questões pertencem à Olimpíada Brasileira de Informática e à Sociedade Brasileira de Computação.

O arquivo é mantido exatamente como foi usado nas execuções. Algumas questões contêm resíduos da extração dos PDFs das provas (por exemplo, caracteres como `n˜ao` na Q18 e ligaduras tipográficas como `ﬁ`).

As questões da QConcursos e da WAPLA não são redistribuídas, por pertencerem às respectivas plataformas. Para auditar outras questões, substitua o conteúdo de `questoes.py` por dicionários `Q1`, `Q2`, ... com as chaves `enunciado`, `alternativas`, `gabarito` e `enunciado_e_alternativas`.

## Licença

Código sob a licença MIT (arquivo `LICENSE`).
