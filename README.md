# Vulnerabilidade térmica urbana no Rio de Janeiro

Dados por setor censitário do artigo *Índice de Vulnerabilidade Térmica do Município do Rio de Janeiro*, de Carolina Hartmann Galeazzi, Alexandre Mário Oliveira Santos da Paz e André Magno Neves.

O Índice de Vulnerabilidade Térmica Urbana (IVTU) combina indicadores do Censo 2022 com medidas de vegetação, superfícies construídas e temperatura da superfície obtidas em 16 de fevereiro de 2025. No recorte mapeado, **2.784.457 moradores (44,83%)** viviam em setores de vulnerabilidade alta ou muito alta.

![Classes do IVTU nas porções urbanizadas dos setores do Rio de Janeiro](mapas/ivtu.png)

## Escolha do arquivo

| Uso | Arquivo | Conteúdo |
|---|---|---|
| Abrir no QGIS | [IVTU.gpkg](geo/IVTU.gpkg) | Camada ivtu, SIRGAS 2000, EPSG 4674 |
| Consultar as variáveis | [Dicionário](docs/dicionario.md) | Unidades e orientação dos indicadores |
| Entender os cálculos | [Método e fontes](docs/metodo.md) | Procedimentos, referências e limites |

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



## Citação e uso

Galeazzi, Carolina Hartmann, Alexandre Mário Oliveira Santos da Paz e André Magno Neves. *Índice de Vulnerabilidade Térmica do Município do Rio de Janeiro*. Coleção Estudos Cariocas.

Ao utilizar os arquivos, cite o artigo, a versão dos dados e as fontes originais. Consulte [CITATION.cff](CITATION.cff). Esta distribuição não define uma licença adicional de reutilização.
