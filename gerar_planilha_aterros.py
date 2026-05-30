"""
Gera a planilha LIMPA de aterros sanitários a partir do arquivo bruto do SINISA.

Pipeline em camadas (cada função = uma camada independente):
  1. ler_sinisa()        -> lê as 2 abas tratando o cabeçalho multi-linha
  2. filtrar_aterros()   -> só "Aterro sanitário" EM OPERAÇÃO e COM licença de operação
  3. parse_coord/num     -> converte "Lat -9.93"/"Long -62.99" e textos numéricos em float
  4. municipios_atendidos() -> agrega a 2ª aba (de onde vem o lixo) em "Mun A; Mun B; ..."
  5. montar_planilha()   -> seleciona/renomeia EXATAMENTE as 14 colunas pedidas
  6. exportar()          -> salva .xlsx e .csv

Uso:
    python gerar_planilha_aterros.py [caminho_do_xlsx] [pasta_de_saida]
"""

import re
import sys
import unicodedata
import pandas as pd

# ----------------------------------------------------------------------------
# CONFIG — códigos das colunas no SINISA (linha 12 da planilha = códigos curtos)
# ----------------------------------------------------------------------------
ABA_INFRA = "Infra_Disposição_Final_caracter"   # cadastro: 1 linha por aterro (+ coords)
ABA_ENTRADAS = "Disp_final_entradas_residuos"    # 1 linha por município de origem

SKIPROWS = 13          # nº de linhas de título/legenda antes dos dados
LINHA_CODIGOS = 12     # linha (0-based) que contém os códigos das colunas

C = {  # mapeamento campo lógico -> código da coluna no SINISA
    "cod":      "GTR3200",    # código único da unidade (ex.: 1100023DISP001) — chave de junção
    "tipo":     "GTR3201*",   # Tipo de unidade  -> filtro "Aterro sanitário"
    "nome":     "GTR3202*",   # Nome do aterro
    "lat":      "GTR3203*",   # "Lat -9.93..."
    "lon":      "GTR3204*",   # "Long -62.99..."
    "oper":     "GTR3205*",   # Esteve em operação? (Sim/Não)
    "prop":     "GTR3207*",   # Proprietário (Prefeitura Municipal / Particular / Governo Estadual)
    "ano":      "GTR3208*",   # Ano de início da operação
    "licenca":  "GTR3210*",   # Tipo de licença ambiental -> "Licença de operação"
    "recebido": "GTR3223",    # Quantidade total recebida na unidade (t/ano)
    "cap_max":  "GTR3230",    # Capacidade instalada máxima
    "cap_uso":  "GTR3231",    # Capacidade já utilizada
    "biomet":   "GTR3235*",   # Quantidade de biometano gerada -> deriva "Sim/Não"
    "mun":      "Nom_Mun",    # Município sede da unidade (= onde o aterro fica)
    "uf":       "UF",
    "pop":      "DFE0001",    # População total do município
    "area":     "OGM0005",    # Área (km²)
}
C_ORIG_MUN = "GTR3212*"       # (aba entradas) Município de origem dos resíduos

# Valores usados nos filtros
V_TIPO_ATERRO = "Aterro sanitário"
V_EM_OPERACAO = "Sim"
V_LICENCA_OP = "Licença de operação"

# Limites aproximados do território brasileiro (sanidade das coordenadas)
BR_LAT = (-34.0, 6.0)
BR_LON = (-74.0, -34.0)


# ----------------------------------------------------------------------------
# CAMADA 1 — leitura
# ----------------------------------------------------------------------------
def ler_sinisa(caminho, aba):
    """Lê uma aba do SINISA usando a linha de CÓDIGOS como nome de coluna."""
    codigos = pd.read_excel(caminho, sheet_name=aba, header=None,
                            nrows=LINHA_CODIGOS + 1).iloc[LINHA_CODIGOS].tolist()
    df = pd.read_excel(caminho, sheet_name=aba, header=None, skiprows=SKIPROWS)
    df.columns = [str(c).strip() for c in codigos]
    return df


# ----------------------------------------------------------------------------
# CAMADA 2 — filtro
# ----------------------------------------------------------------------------
def filtrar_aterros(df):
    """Mantém só aterros sanitários EM OPERAÇÃO e COM licença de operação."""
    m = (
        (df[C["tipo"]] == V_TIPO_ATERRO)
        & (df[C["oper"]] == V_EM_OPERACAO)
        & (df[C["licenca"]] == V_LICENCA_OP)
    )
    return df[m].copy()


# ----------------------------------------------------------------------------
# CAMADA 3 — conversões
# ----------------------------------------------------------------------------
def parse_coord(v):
    """'Lat -9.9350712' / 'Long -62,99' -> float. Retorna None se não der."""
    if pd.isna(v):
        return None
    s = re.sub(r"[^0-9.\-]", "", str(v).replace(",", "."))
    try:
        return float(s)
    except ValueError:
        return None


def parse_num(serie):
    """Converte uma série de texto/float em numérico (NaN onde não der)."""
    return pd.to_numeric(
        serie.astype(str).str.replace(",", ".", regex=False).str.strip(),
        errors="coerce",
    )


# ----------------------------------------------------------------------------
# CAMADA 4 — municípios atendidos (vem da 2ª aba, agrupando por código do aterro)
# ----------------------------------------------------------------------------
def municipios_atendidos(df_entradas, codigos_validos):
    """Para cada código de aterro, junta os municípios de origem em 'A; B; C'."""
    ent = df_entradas[
        (df_entradas[C["tipo"]] == V_TIPO_ATERRO)
        & (df_entradas[C["cod"]].isin(codigos_validos))
    ]

    def juntar(s):
        nomes = sorted({str(x).strip() for x in s.dropna() if str(x).strip()})
        return "; ".join(nomes)

    g = ent.groupby(C["cod"])[C_ORIG_MUN].agg(juntar)
    return g  # Series indexada pelo código


# ----------------------------------------------------------------------------
# CAMADA 5 — montagem das 14 colunas finais (nesta ordem exata)
# ----------------------------------------------------------------------------
def montar_planilha(df, atendidos):
    out = pd.DataFrame()
    out["Nome do aterro"] = df[C["nome"]].astype(str).str.strip()
    out["Latitude"] = df[C["lat"]].map(parse_coord)
    out["Longitude"] = df[C["lon"]].map(parse_coord)
    out["Município"] = df[C["mun"]].astype(str).str.strip()
    out["UF"] = df[C["uf"]].astype(str).str.strip()
    out["População do município"] = parse_num(df[C["pop"]]).astype("Int64")
    out["Área (km²)"] = parse_num(df[C["area"]])
    out["Municípios atendidos"] = df[C["cod"]].map(atendidos).fillna("")
    out["Natureza proprietária"] = df[C["prop"]].astype(str).str.strip()
    out["Ano de início da operação"] = parse_num(df[C["ano"]]).astype("Int64")
    out["Quantidade total recebida (t/ano)"] = parse_num(df[C["recebido"]])
    out["Capacidade instalada máxima"] = parse_num(df[C["cap_max"]])
    out["Capacidade já utilizada"] = parse_num(df[C["cap_uso"]])
    # Biometano: "Sim" se a quantidade gerada for > 0; caso contrário "Não"
    biom = parse_num(df[C["biomet"]]).fillna(0)
    out["Gera biometano?"] = (biom > 0).map({True: "Sim", False: "Não"})

    # Sanidade das coordenadas (não filtra, só avisa)
    fora = ~(
        out["Latitude"].between(*BR_LAT) & out["Longitude"].between(*BR_LON)
    )
    if fora.any():
        print(f"  [aviso] {fora.sum()} coordenada(s) fora dos limites do Brasil")

    return out.sort_values(["UF", "Município", "Nome do aterro"]).reset_index(drop=True)


# ----------------------------------------------------------------------------
# CAMADA 6 — exportação
# ----------------------------------------------------------------------------
def exportar(df, pasta):
    xlsx = f"{pasta}/aterros_sanitarios_limpo.xlsx"
    csv = f"{pasta}/aterros_sanitarios_limpo.csv"
    df.to_excel(xlsx, index=False)
    df.to_csv(csv, index=False, encoding="utf-8-sig")
    return xlsx, csv


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "dados/SINISA_RESIDUOS_2024.xlsx"
    pasta = sys.argv[2] if len(sys.argv) > 2 else "saida"

    print("1) Lendo abas do SINISA...")
    infra = ler_sinisa(entrada, ABA_INFRA)
    entradas = ler_sinisa(entrada, ABA_ENTRADAS)

    print("2) Filtrando aterros sanitários em operação e licenciados...")
    aterros = filtrar_aterros(infra)
    print(f"   -> {len(aterros)} aterros")

    print("3/4) Agregando municípios atendidos (2ª aba)...")
    atendidos = municipios_atendidos(entradas, set(aterros[C["cod"]]))

    print("5) Montando as 14 colunas finais...")
    final = montar_planilha(aterros, atendidos)

    print("6) Exportando...")
    xlsx, csv = exportar(final, pasta)
    print(f"   -> {xlsx}\n   -> {csv}")
    return final


if __name__ == "__main__":
    main()
