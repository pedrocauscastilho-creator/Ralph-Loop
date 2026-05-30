# Aterros sanitários — pipeline SINISA → planilha limpa → pontuação de potencial

Projeto para, a partir da base bruta do **SINISA** (Sistema Nacional de Informações
sobre Saneamento — dados públicos), gerar uma planilha limpa de **aterros sanitários
em operação e licenciados** e, em seguida, pontuar o potencial de aquisição de cada
aterro segundo o perfil dos ativos já operados pela Orizon (ex-Vital).

## Como rodar

1. Coloque o arquivo do SINISA em `dados/SINISA_RESIDUOS_2024.xlsx`
   (a pasta `dados/` é ignorada pelo git — o dado bruto não é versionado).
2. Instale as dependências:
   ```bash
   pip install pandas openpyxl
   ```
3. Gere a planilha limpa:
   ```bash
   python gerar_planilha_aterros.py [caminho_do_xlsx] [pasta_de_saida]
   ```
   Saída em `saida/aterros_sanitarios_limpo.xlsx` (e `.csv`).

## Parte 1 — `gerar_planilha_aterros.py` (concluída)

Pipeline em camadas (cada função é uma camada independente):

| Camada | Função | O que faz |
|--------|--------|-----------|
| 1 | `ler_sinisa` | Lê as 2 abas tratando o cabeçalho multi-linha do SINISA |
| 2 | `filtrar_aterros` | Mantém só "Aterro sanitário" **em operação** e **com licença de operação** |
| 3 | `parse_coord` / `parse_num` | Converte `"Lat -9.93"`/`"Long -62.99"` e textos numéricos em `float` |
| 4 | `municipios_atendidos` | Agrega a 2ª aba (origem dos resíduos) em `"Mun A; Mun B; ..."` |
| 5 | `montar_planilha` | Seleciona/renomeia exatamente as 14 colunas pedidas |
| 6 | `exportar` | Salva `.xlsx` e `.csv` |

**Resultado:** 655 aterros sanitários (de 706 sanitários totais; 2.448 unidades
sem classificação e demais tipos — lixão, inerte, controlado — são descartados).

### Observações sobre o dado de origem (não são bugs do código)
- **Capacidade instalada máxima** (16% preenchida) e **capacidade já utilizada**
  (15%) são esparsas no SINISA — a maioria dos municípios não declarou.
- **Natureza proprietária** tem 3 valores: Prefeitura Municipal, Particular e
  Governo Estadual. **Atenção: é o DONO, não o operador** (ex.: o aterro de
  Maceió é da Prefeitura, mas operado pela Orizon).
- As coordenadas **já vêm na planilha** (colunas `GTR3203`/`GTR3204`), válidas
  para 100% dos aterros — não é necessário Places API.

## Parte 2 — pontuação de potencial (a fazer)

Plano: (1) definir o "perfil Orizon" a partir dos 13 Ecoparques já adquiridos →
(2) transformar em N condições → (3) pontuar cada aterro (0..N, com pesos) →
(4) rankear em faixas.

Status do mapeamento dos 13 Ecoparques na planilha limpa (linha = nº no Excel):

| Ecoparque | Linha | No SINISA | Confiança |
|-----------|:-----:|-----------|-----------|
| Pantanal | 126 | Cuiabá/MT — "Ecoparque Pantanal" | Alta |
| Paulínia | 549 | Paulínia/SP — Estre Ambiental | Alta |
| Itapevi | 486 | Itapevi/SP — Estre | Alta |
| Tremembé | 633 | Tremembé/SP — SPE Tremembé Ambiental | Alta |
| Porto Velho | 315 | Porto Velho/RO — CTR Porto Velho | Alta |
| Itaboraí | 305 | São Gonçalo/RJ — CTR Alcântara | Média (a confirmar) |
| Maceió | 5 | Maceió/AL — CTRM | Média (a confirmar) |
| Oeste Paulista | 567 | Quatá/SP — Revita | Baixa (a confirmar) |
| Juazeiro do Norte | 24 | Barbalha/CE — Revert | Baixa (a confirmar) |
| Sergipe / Cerrado / Santa Luzia / Alto Oeste | — | não localizados | a confirmar município/UF |
