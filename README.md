# Vulnerabilidade térmica urbana no Rio de Janeiro

Dados por setor censitário do artigo *Índice de Vulnerabilidade Térmica do Município do Rio de Janeiro*, de Carolina Hartmann Galeazzi, Alexandre Mário Oliveira Santos da Paz e André Magno Neves.

O Índice de Vulnerabilidade Térmica Urbana (IVTU) combina indicadores do Censo 2022 com medidas de vegetação, superfícies construídas e temperatura da superfície obtidas em 16 de fevereiro de 2025. No recorte mapeado, **2.784.457 moradores (44,83%)** viviam em setores de vulnerabilidade alta ou muito alta.

![Classes do IVTU nas porções urbanizadas dos setores do Rio de Janeiro](mapas/ivtu.png)

## Escolha do arquivo

| Uso | Arquivo | Conteúdo |
|---|---|---|
| Abrir no QGIS | [IVTU.gpkg](geo/IVTU.gpkg) | Camada ivtu, SIRGAS 2000, EPSG 4674 |
| Analisar as classes | [setores.csv](dados/setores.csv) | 13.756 setores com população, indicadores, escores e classes |
| Conferir a ACP | [modelagem.csv](dados/modelagem.csv) | 13.782 setores antes do recorte cartográfico |
| Identificar a diferença entre bases | [fora_do_mapa.csv](dados/fora_do_mapa.csv) | 26 setores com 589 moradores |
| Consultar as variáveis | [Dicionário](docs/dicionario.md) | Unidades e orientação dos indicadores |
| Entender os cálculos | [Método e fontes](docs/metodo.md) | Procedimentos, referências e limites |
| Reproduzir a tabela | [Script Python](scripts/conferir.py) | Validação dos escores, do índice e das classes |

Para baixar o conjunto completo, use **Code → Download ZIP**. No QGIS, abra a camada **ivtu** e aplique simbologia categorizada por **classe_id**, em ordem crescente de vulnerabilidade. Os CSV usam UTF-8, ponto e vírgula como separador e vírgula decimal. Importe **CD_SETOR** como texto.

## Distribuição dos moradores

| Vulnerabilidade | Setores | Moradores | Participação |
|---|---:|---:|---:|
| Muito baixa | 1.150 | 319.809 | 5,15% |
| Baixa | 2.837 | 1.126.627 | 18,14% |
| Média | 4.296 | 1.979.741 | 31,88% |
| Alta | 3.655 | 1.852.105 | 29,82% |
| Muito alta | 1.818 | 932.352 | 15,01% |
| **Total** | **13.756** | **6.210.634** | **100,00%** |

Os [limites das classes](resultados/classes.csv) foram calculados pelo método de Jenks. O índice representa condições relativas dos territórios. A cena de satélite registra a temperatura da superfície em uma manhã de verão. A interpretação da exposição individual, da temperatura do ar e da evolução histórica exige dados adicionais.

### Mapas dos componentes

[Exposição térmica](mapas/cp1.png) · [Capacidade adaptativa em sentido inverso](mapas/cp2.png) · [Sensibilidade social](mapas/cp3.png) · [Sensibilidade infraestrutural](mapas/cp4.png)

## Conferência dos resultados

Com Python 3.10 ou superior, execute na pasta principal, após descompactar todos os arquivos.

```bash
python -m pip install -r requirements.txt
python scripts/conferir.py
```

No Windows, o comando `py` também pode ser usado no lugar de `python`. A execução lê os dados locais e imprime os resultados. A mensagem final esperada é “Conferência concluída. A Tabela 2 confere.” A reprodução começa nos 11 indicadores e na orientação de referência dos quatro componentes. Consulte o [método](docs/metodo.md) para os limites da verificação.

## Citação e uso

Galeazzi, Carolina Hartmann, Alexandre Mário Oliveira Santos da Paz e André Magno Neves. *Índice de Vulnerabilidade Térmica do Município do Rio de Janeiro*. Coleção Estudos Cariocas.

Ao utilizar os arquivos, cite o artigo, a versão dos dados e as fontes originais. Consulte [CITATION.cff](CITATION.cff). Esta distribuição não define uma licença adicional de reutilização.
