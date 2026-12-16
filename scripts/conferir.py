"""Verificação da ACP e reprodução da Tabela 2 a partir das cargas de referência."""
from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def ler(nome):
    return pd.read_csv(ROOT / nome, sep=";", decimal=",", encoding="utf-8-sig",
                       dtype={"CD_SETOR": str}, float_precision="round_trip")


def jenks(valores, classes=5):
    """Partição ótima por programação dinâmica com busca por divisão e conquista."""
    x = np.sort(valores)
    n = len(x)
    soma = np.r_[0, x.cumsum()]
    quadrados = np.r_[0, (x*x).cumsum()]
    custo = np.full(n+1, np.inf)
    custo[0] = 0
    historico = []
    for k in range(1, classes+1):
        novo = np.full(n+1, np.inf)
        inicio = np.zeros(n+1, int)

        def resolver(esq, dire, minimo, maximo):
            if esq > dire:
                return
            i = (esq + dire) // 2
            j = np.arange(minimo, min(i-1, maximo)+1)
            custo_total = custo[j] + quadrados[i] - quadrados[j] - (soma[i]-soma[j])**2/(i-j)
            pos = np.argmin(custo_total)
            inicio[i] = j[pos]
            novo[i] = custo_total[pos]
            resolver(esq, i-1, minimo, inicio[i])
            resolver(i+1, dire, inicio[i], maximo)

        resolver(k, n, k-1, n-1)
        historico.append(inicio)
        custo = novo
    finais = [n]
    for inicio in historico[:0:-1]:
        finais.insert(0, inicio[finais[0]])
    return x[np.array(finais)-1]


def conferir():
    d = ler("dados/modelagem.csv").set_index("CD_SETOR", verify_integrity=True)
    mapa = ler("dados/setores.csv").set_index("CD_SETOR", verify_integrity=True)
    cargas = ler("resultados/cargas.csv").set_index("variavel")
    nomes = [f"FAC{i}_1" for i in range(1, 5)]
    x = d[cargas.index]
    z = ((x-x.mean())/x.std(ddof=1)).to_numpy()
    r = x.corr().to_numpy()
    p = len(r)
    inv = np.linalg.inv(r)
    parcial = inv / np.sqrt(np.outer(inv.diagonal(), inv.diagonal()))
    kmo = ((r*r).sum()-p)/((r*r+parcial*parcial).sum()-2*p)
    bartlett = -(len(d)-1-(2*p+5)/6)*np.linalg.slogdet(r)[1]
    e, v = np.linalg.eigh(r)
    retidos = e > 1
    print(f"KMO {kmo:.5f} | Bartlett {bartlett:.2f} | Variância {100*e[retidos].sum()/p:.4f}%")
    # A matriz de cargas fixa a orientação dos eixos da solução do estudo.
    a = cargas[nomes].to_numpy()
    np.testing.assert_allclose(a@a.T, (v[:, retidos]*e[retidos])@v[:, retidos].T, atol=1e-9)
    escores = z @ np.linalg.solve(r, a)
    np.testing.assert_allclose(escores, d[nomes], atol=1e-9)
    pesos = (a*a).sum(axis=0)/(a*a).sum()
    ivtu = escores @ pesos
    norm = (ivtu-ivtu.min())/np.ptp(ivtu)
    np.testing.assert_allclose(escores.sum(axis=1), d.IVTU_bruto, atol=1e-9)
    np.testing.assert_allclose(ivtu, d.IVTU_ponderado, atol=1e-9)
    np.testing.assert_allclose(norm, d.IVTU_ponderado_normalizado, atol=1e-9)
    selecao = d.no_mapa.eq(1)
    pd.testing.assert_frame_equal(d.loc[selecao].drop(columns="no_mapa"), mapa[d.columns[:-1]])
    valores = norm[selecao]
    ids = np.searchsorted(jenks(valores), valores)+1
    np.testing.assert_array_equal(ids, mapa.classe_id)
    tabela = mapa.groupby("classe_ivtu", sort=False).v0001.agg(["size","sum"])
    tabela = tabela.loc[ler("resultados/classes.csv").classe_ivtu]
    np.testing.assert_array_equal(tabela.to_numpy(), [[1150,319809],[2837,1126627],
                                  [4296,1979741],[3655,1852105],[1818,932352]])
    with sqlite3.connect((ROOT/"geo/IVTU.gpkg").as_uri()+"?mode=ro", uri=True) as banco:
        geo = pd.read_sql("SELECT CD_SETOR, classe_id, v0001, IVTU_ponderado_normalizado FROM ivtu",
                          banco).set_index("CD_SETOR", verify_integrity=True)
    pd.testing.assert_frame_equal(geo.sort_index(), mapa[geo.columns].sort_index())
    print(tabela)
    print("Conferência concluída. A Tabela 2 confere.")


if __name__ == "__main__":
    conferir()
