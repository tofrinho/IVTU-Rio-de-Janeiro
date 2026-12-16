# Método, fontes e alcance da reprodução

## Fontes

- [IBGE, Censo Demográfico 2022](https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html). Agregados e malha dos setores censitários do município 3304557, incluindo informações de entorno.
- [IBGE, Áreas Urbanizadas do Brasil](https://www.ibge.gov.br/geociencias/organizacao-do-territorio/tipologias-do-territorio/15789-areas-urbanizadas.html), referência 2019. Delimitação cartográfica das porções urbanizadas.
- [USGS, Landsat Collection 2](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature). Cena Landsat 9 de 16/02/2025, por volta das 10h locais, produtos de nível 2. NDVI usa a diferença entre infravermelho próximo e vermelho dividida pela soma. NDBI usa infravermelho de ondas curtas e infravermelho próximo, nessa ordem. A temperatura vem do produto ST_B10. O estudo agregou os pixels por média setorial.
- A seleção de colunas de carolina_facs_com_IVTU.xlsx preserva os valores do modelo final. A camada setores_ivtu de IVTU_classificado.gpkg forneceu os códigos e as geometrias. O GeoPackage desta versão recebeu os atributos do Excel e classes recalculadas. Os mapas são novas representações desses dados.

## Sequência de cálculo

1. Padronizar os 11 indicadores nos 13.782 setores com a média e o desvio padrão amostral. Os 308 setores sem população residente permanecem na modelagem, incluindo os zeros registrados nos indicadores sociais. No recorte final há 291 setores sem moradores. Esses zeros exigem cautela ao interpretar proporções.
2. A [matriz de correlações](../resultados/correlacoes.csv) tem quatro [autovalores](../resultados/autovalores.csv) acima de um. O recálculo indica KMO de 0,71073, qui-quadrado aproximado de Bartlett de 103.277,27 com 55 graus de liberdade e 79,8749% de variância explicada.
3. As [cargas de referência](../resultados/cargas.csv) são correlações dos indicadores com os escores fornecidos. O script verifica se a matriz de cargas reproduz a estrutura dos quatro componentes retidos. Em seguida calcula os escores por regressão, multiplicando os dados padronizados pela solução de R B = L, em que R é a matriz de correlações e L é a matriz de cargas. A orientação vem dos escores de referência. O procedimento não recupera de forma independente as configurações originais de rotação.
4. A soma dos quadrados das cargas de cada componente, dividida pela soma total dos quadrados das cargas, determina os [pesos](../resultados/pesos.csv). As somas ponderadas das cargas de renda, NDVI e idosos têm sinal negativo na codificação fornecida. O arquivo mantém essa orientação. A associação setorial entre renda e idade não implica proteção individual por idade.
5. Somar os escores ponderados e normalizar pela diferença entre máximo e mínimo após subtrair o mínimo. Só então selecionar no_mapa igual a 1. Os 26 códigos restantes somam 589 moradores. Segundo o artigo, a cartografia excluiu massas de água e usou a interseção com áreas urbanizadas. O cruzamento identifica os códigos ausentes sem atribuir uma causa individual.
6. Recalcular cinco classes de Jenks no recorte com os valores integrais. O limite superior pertence à classe. Usar apenas 0,31, 0,45, 0,57 e 0,69 altera 218 classificações. A coluna classe_id preserva o resultado. Os mapas dos componentes usam cortes próprios e as cores representam a ordem dos escores.

## Escopo

A verificação cobre os indicadores finais, a solução de referência, os escores, os pesos, o índice, os códigos e a Tabela 2. O pacote não inclui cenas brutas, a triagem inicial dos 18 indicadores, a sintaxe original do SPSS ou os rankings locais usados nos testes de Spearman do Méier e de Campo Grande. O script foi testado com NumPy 2.3.5 e pandas 2.2.3.
