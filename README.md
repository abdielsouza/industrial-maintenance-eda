# Análise exploratória de falhas industriais

**Autor:** Abdiel Souza | **Área:** Ciência de Dados / Manutenção industrial

Investigação exploratória de condições operacionais associadas a falhas de máquinas, com foco em indicadores, qualidade dos dados e interpretação de resultados úteis para equipes de manutenção.

## Dataset

AI4I 2020 Predictive Maintenance, de Stephan Matzka, disponibilizado pela UCI Machine Learning Repository ([DOI](https://doi.org/10.24432/C5HS5C)). São 10.000 registros **sintéticos** que representam condições industriais. Não são dados coletados de uma planta real.

## Principais perguntas

- Qual a proporção de registros com falha?
- Como as falhas se distribuem entre tipos de produto?
- Como temperatura, torque, rotação e desgaste se relacionam com falhas?
- Quais modos de falha merecem investigação em dados reais?

## Resultados principais

- 339 registros com falha (3,39%); 9.661 sem falha.
- Categoria L: 235/6.000 (3,92%); M: 83/2.997 (2,77%); H: 21/1.003 (2,09%).
- Indicadores de dissipação térmica (115), sobrecarga (98) e potência (95) foram os mais frequentes; indicadores podem coexistir.
- 27 observações apresentam divergências entre a falha geral e os modos específicos. A análise preserva os valores originais.
- Proporções não são taxas por hora, e associações exploratórias não demonstram causalidade.

![Falhas por tipo de produto](figures/02_falhas_por_tipo.png)

![Modos de falha](figures/08_modos_falha.png)

## Estrutura

```text
industrial-maintenance-eda/
├── data/
│   ├── README.md
│   ├── raw/ai4i2020.csv
│   └── processed/
│       ├── ai4i2020_tratado.parquet
│       └── tabelas CSV de análise
├── figures/                  # gráficos PNG
├── notebooks/
│   └── analise_exploratoria.ipynb
├── scripts/executar_notebook.py # execução e validação
├── pyproject.toml
├── uv.lock
├── .gitignore
├── LICENSE
└── README.md
```

## Como executar

Requisitos: Python 3.11–3.13 e [uv](https://docs.astral.sh/uv/). Depois de extrair o ZIP, no terminal:

```bash
cd industrial-maintenance-eda
uv sync
uv run jupyter lab
```

Abra `notebooks/analise_exploratoria.ipynb` e selecione **Run All Cells**. Para executar sem interface:

```bash
uv run python scripts/executar_notebook.py
```

O notebook acompanha os dados originais e pode ser executado sem baixar novamente o dataset. Os gráficos e tabelas tratadas são regenerados durante a execução.

## Ferramentas

- Polars: leitura, tratamento, validações e agregações.
- Matplotlib e Seaborn: visualização.
- SciPy: correlações de Spearman e comparação exploratória por postos.
- Jupyter e uv: ambiente reproduzível.

## Limitações e escopo

Base sintética, ausência de timestamps explícitos e tempos de parada, ausência de exposição operacional mensurada e de histórico por ativo. O estudo não estima MTBF, MTTR, OEE ou eficiência energética e não é um sistema de diagnóstico ou predição de falhas. Os resultados devem ser validados com dados reais.

## Licença

Código e documentação sob MIT. Dataset original e derivados sob CC BY 4.0, com atribuição detalhada em [data/README.md](data/README.md).

## Validação da entrega

As 14 células de código foram executadas sequencialmente em IPython no ambiente criado por `uv sync --locked` (Python 3.12), com as saídas capturadas no notebook. O formato foi validado com nbformat; oito imagens PNG e cinco arquivos tratados foram conferidos. Neste ambiente de execução, o kernel separado do Jupyter não pôde iniciar por restrições de sockets; a execução pela interface JupyterLab ou pelo script é destinada ao ambiente local.
