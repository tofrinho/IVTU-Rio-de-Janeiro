# Dicionário de dados

Cada linha representa um setor censitário. As proporções estão na escala de 0 a 1. Por exemplo, 0,20 representa 20%. As colunas com sufixo de classe estão na base cartográfica. A base de modelagem identifica o recorte por no_mapa.

| Campo | Definição | Unidade ou código |
|---|---|---|
| CD_SETOR | Identificador do setor do Censo 2022 | Texto de 15 dígitos |
| NM_SUBDIST | Nome do subdistrito | Texto |
| NM_BAIRRO | Bairro de referência | Texto |
| v0001 | População residente | Pessoas |
| media_mor | Média de moradores por domicílio | Pessoas por domicílio |
| Preto_Pardo | Pessoas pretas ou pardas | Proporção |
| Pess_0_14 | Pessoas de 0 a 14 anos | Proporção |
| Pess_idoso | Pessoas com 60 anos ou mais | Proporção |
| Analf | Pessoas que não sabem ler e escrever no universo de referência | Proporção |
| bueiro_nao | Ausência de bueiro no entorno domiciliar | Proporção |
| calca_nao | Ausência de calçada no entorno domiciliar | Proporção |
| rend_med_resp | Rendimento médio da pessoa responsável pelo domicílio | Reais |
| NDVI_mean | Média setorial do índice de vegetação por diferença normalizada | Adimensional |
| LST_mean | Média setorial da temperatura de superfície | °C |
| NDBI_mean | Média setorial do índice de área construída por diferença normalizada | Adimensional |
| IVTU_bruto | Soma simples dos quatro escores | Adimensional |
| IVTU_ponderado | Soma ponderada pela variância relativa dos componentes | Adimensional |
| IVTU_ponderado_normalizado | Índice ponderado após transformação mínimo-máximo | 0 a 1 |

Em classes.csv, maximo é o maior valor observado em cada classe e percentual é a participação dos moradores no total mapeado, na escala de 0 a 100. A coluna fid do GeoPackage é um identificador interno. Use CD_SETOR nas junções.

O artigo descreve os indicadores de entorno como proporções de domicílios. A planilha contém as proporções prontas. Para refazer esses dois indicadores desde a fonte é necessário confirmar os denominadores e as unidades de observação nos arquivos de origem. A mesma cautela vale para o universo etário de Analf.
