# Share 3P vs 1P no e-commerce da América Latina × evolução das margens das plataformas (2005–2025)

## 1. Resultado principal (tabela pedida)

Base 100 = 2005 para o share 3P; base 100 = primeiro ano de cada empresa para as margens.
A coluna 3 é a média dos índices de margem bruta das empresas, **ponderada pelo GMV online** de cada uma no ano; a coluna 4 é a média aritmética simples (pedida no enunciado antes da especificação final da tabela).

| Ano  | Share 3P (base 100) | Margem bruta ponderada por GMV online (base 100) | Margem bruta média simples (base 100) | Nº de empresas |
|------|--------------------:|-------------------------------------------------:|--------------------------------------:|---:|
| 2005 | 100,0 | 100,0 | 100,0 | 8  |
| 2006 | 123,6 |  99,0 |  99,7 | 8  |
| 2007 | 124,1 |  99,9 |  99,7 | 9  |
| 2008 | 121,4 |  99,0 |  98,5 | 9  |
| 2009 | 122,3 |  98,7 |  99,1 | 9  |
| 2010 | 122,8 |  98,6 |  99,9 | 9  |
| 2011 | 128,4 |  96,4 |  99,8 | 10 |
| 2012 | 128,2 |  94,6 |  99,9 | 10 |
| 2013 | 139,3 |  94,6 | 100,4 | 12 |
| 2014 | 122,4 |  93,7 | 101,2 | 13 |
| 2015 | 113,1 |  89,1 | 100,9 | 13 |
| 2016 | 118,7 |  89,9 | 103,4 | 12 |
| 2017 | 153,2 |  86,6 | 103,2 | 12 |
| 2018 | 150,9 |  87,9 | 103,5 | 12 |
| 2019 | 156,8 |  91,3 | 103,9 | 14 |
| 2020 | 177,7 |  88,8 | 102,0 | 15 |
| 2021 | 192,9 |  85,5 |  99,9 | 14 |
| 2022 | 198,1 |  88,0 |  98,5 | 14 |
| 2023 | 253,4 |  91,3 | 102,5 | 14 |
| 2024 | 300,2 |  90,3 | 106,0 | 14 |
| 2025 | 329,4 |  88,2 | 107,3 | 13 |

Em nível, o share 3P estimado sai de ~17,3% do mercado total em 2005 para ~56,9% em 2025 (ver `share_3p_detalhe.csv`).

**Leitura:** o share 3P mais que triplica (100 → 329), com três fases: patamar de ~120–130 até 2013 (era do 1P: B2W, Cnova, varejo físico entrando no online crescia mais rápido que a MELI), vale relativo em 2014–2016 (desvalorizações cambiais + recessão brasileira derrubam o GMV da MELI em US$), e explosão a partir de 2017 (virada da MELI para logística própria, entrada da Amazon e da Shopee, marketplaces dos varejistas). A margem bruta ponderada do setor **cai ~12%** no período (100 → 88), puxada pela MELI (frete subsidiado, mix 1P e logística) e amortecida pela melhora da margem ex-AWS da Amazon (mix de serviços 3P e ads); a média simples fica estável (~100–107) porque a maioria das empresas da cesta é varejista omnichannel com margem bruta estável.

## 2. Por que a série começa em 2005 (e não em 2000)

O enunciado pede "o ano mais próximo possível de 2000" com série completa e sem lacunas. 2005 é o primeiro ano em que as duas pontas existem com dado publicável: (i) o GMV da MercadoLibre é divulgado a partir de 2005/2006 no S-1 (2006 = US$ 1.075,1 mi, +76,9% sobre 2005 ⇒ 2005 = US$ 607,8 mi) — antes disso não há GMV público de nenhum marketplace relevante da região; (ii) o tamanho do mercado regional antes de 2005 só existe em estudos com definições incompatíveis (incluindo viagens). Entre 2000 e 2004 o share 3P não é computável com honestidade.

## 3. Metodologia do share 3P

- **Definição:** share 3P = GMV de vendas de terceiros intermediadas por marketplaces ÷ mercado total de e-commerce de varejo (bens físicos) da América Latina, em US$ correntes. O restante do mercado é 1P (vendas próprias online, de pure players ou omnichannel).
- **Denominador:** série "retail ecommerce sales Latin America" da eMarketer, vintage 2025 para 2022–2025 (2022: US$ 167,0 bi; 2024: US$ 170,5 bi; 2025: US$ 191,25 bi, +12,2%); 2005–2021 encadeados para trás com as taxas de crescimento publicadas em cada época (+36,7% em 2020, +21,3% em 2019, +17,9% em 2018 etc.). A eMarketer rebaseou a série em 2022 (~+32%); o encadeamento por taxas preserva a dinâmica e elimina o degrau. 2023 interpolado (ano de colapso do peso argentino em US$).
- **Numerador:** soma de (a) GMV da MELI (série completa de press releases/10-K, essencialmente 100% 3P); (b) 3P da B2W/Americanas (2016: R$ 2,2 bi e 2018: R$ 7,74 bi reportados; demais interpolados/estimados; a partir de 2023, pós-colapso, estimado); (c) 3P do Magalu, da Via/Casas Bahia e da Cnova Brasil; (d) Amazon LatAm 3P (estimado: ~60–65% do GMV estimado Brasil+México); (e) Shopee LatAm (Brasil: ~R$ 30 bi em 2023 → R$ 60 bi em 2024 → R$ 70 bi em 2025, imprensa com base em dados da Sea/mercado); (f) bucket "outros" (Linio, AliExpress, marketplaces de Falabella/Walmex/Coppel, Shein marketplace, TikTok Shop, Temu, Dafiti marketplace).
- **Incerteza:** o NÍVEL do share tem incerteza relevante (±5–8 p.p. nos anos recentes, dominada pelas estimativas de Amazon/Shopee e pelo denominador). A EVOLUÇÃO base 100 é mais robusta, porque numerador e denominador têm as pontas ancoradas em dados reportados.

## 4. Metodologia das margens

- **Métrica: margem bruta** (lucro bruto ÷ receita líquida) — única métrica positiva e comparável ao longo do tempo para todas as empresas (várias têm EBIT/lucro negativo, o que inviabiliza normalização base 100). Consistente com a instrução do enunciado de acompanhar "receita e lucro bruto" no caso Mobly.
- **Amazon (sem AWS, sempre):** margem construída = (vendas totais − receita AWS − custo de vendas) ÷ (vendas totais − AWS). O custo de vendas da Amazon é quase todo do varejo (produto + frete; a infraestrutura AWS fica em "Technology and infrastructure"), então essa é a melhor aproximação pública da margem bruta ex-AWS. AWS reportada de 2013 em diante; 2006–2012 estimada (pequena, <1,5% das vendas — efeito <1 p.p.). Margem específica LatAm não existe publicamente (a Amazon não abre a região), então usa-se a consolidada ex-AWS, conforme o fallback autorizado.
- **Base 100 por empresa = primeiro ano disponível da empresa.** Empresas entram/saem da cesta conforme instruções e disponibilidade:

| Empresa | Período | Nota de perímetro |
|---|---|---|
| MercadoLibre | 2005–2025 | Margem 2024–25 na definição atual da cia. (inclui resultado financeiro de fintech no custo) |
| Amazon ex-AWS | 2005–2025 | Construção descrita acima |
| Walmex | 2005–2025 | Consolidado (inclui CAM a partir de 2010) |
| Liverpool | 2005–2025 | Consolidado (inclui juros da divisão de crédito na receita) |
| Falabella | 2005–2025 | Consolidado (inclui banco) |
| Ripley | 2005–2025 | Consolidado (inclui banco); listada em jul/2005 |
| Cencosud | 2005–2025 | Consolidado |
| Grupo Éxito | 2005–2025 | Consolidado (perímetro muda com Carulla/GPA ao longo do tempo) |
| Magazine Luiza | 2011–2025 | Desde o IPO; Netshoes implícita a partir de 2019 |
| Via/Casas Bahia | 2013–2025 | Desde o IPO; **e-commerce dentro da Cnova até out/2016** ⇒ peso (GMV online) = 0 em 2013–16, o que elimina dupla contagem com a Cnova |
| B2W Digital | 2007–2020 | **Sai da cesta após 2020** (não emendada com Americanas 2021+), conforme instrução |
| Dafiti / GFG LatAm | 2019–2025 | Série reportada do segmento LATAM da GFG (opção A). Argentina sai em 2023, Chile no 1T25 (Brasil+Colômbia desde então). A GFG não abre lucro bruto por país dentro do segmento, então a reconstrução "continuing operations BR+CO" (opção B) não é possível com disclosure público; AR+CL eram ~10–15% da receita do segmento, distorção limitada |
| Netshoes | 2014–2018 | Standalone até 2018; adquirida pelo Magalu em 2019 e **não continuada** |
| Cnova Brasil | 2013–2015 | Último FY completo comparável antes da incorporação pela Via (reorganização concluída em 31/out/2016; 2016 é ano de 10 meses em crise, não comparável) |
| Mobly | 2019–2024 | **Cortada em 2024**: após a combinação com a Tok&Stok (Grupo Toky, 2025) o disclosure passa a ser consolidado do grupo |
| Westwing Brasil | 2019–2025 | Standalone |
| Enjoei | 2020–2025 | Margem volátil por mudanças de take rate e modelo (Enjoei Pro); receita = comissões |

- **Ponderação:** GMV online (ou vendas online quando GMV não é divulgado; estimado quando nem isso existe, caso dos omnichannel nos anos 2000). **Amazon é ponderada pelo GMV LatAm estimado**, não pelo global: ponderar pelo GMV global (~US$ 700 bi) faria o índice "LatAm" virar um índice da Amazon global, o que contraria o espírito da análise. Essa é a única liberdade tomada sobre o enunciado, e está sinalizada.
- **Efeito composição:** como cada empresa entra na cesta valendo 100 no seu primeiro ano, entradas/saídas deslocam a média (ex.: entrada de Magalu/Cnova/Netshoes em 2011–14; saída da B2W em 2021). Com a ponderação por GMV online, o efeito é pequeno porque MELI+Amazon dominam os pesos.

## 5. Qualidade dos dados (flags nos CSVs)

- **R (reportado):** MELI (GMV e margens 2007–2025), Amazon (2013–2025), B2W 2019–20, Casas Bahia 2023/2025, Magalu 4T24/4T25, Walmex 2024–25, Falabella/Ripley 2023–25, Cencosud 2025, Liverpool 2023–25, Éxito 2024, GFG LATAM 2025 (44%, +1 p.p.), Mobly 2024 (46,2%), Enjoei 2025 (55,7%), eMarketer 2022/2024/2025.
- **D (derivado):** valores calculados de variações reportadas (ex.: MELI 2005; GFG 2024 = 43%; Mobly 2023 = 43,4%; mercado 2017–2021 por encadeamento de taxas).
- **E (estimado):** margens antigas dos varejistas omnichannel (estáveis, erro provável ≤ ±1 p.p.; peso no índice ponderado <5% antes de 2015 ⇒ impacto <0,5 ponto no índice), GMV online antigo dos omnichannel, componentes 3P de Amazon/Shopee/outros, mercado total 2005–2016.

## 6. Limitações honestas

1. Não existe fonte única para "mercado total de e-commerce da América Latina" desde 2005; a série usada é uma emenda documentada de vintages da eMarketer com âncoras públicas. Níveis absolutos de share têm incerteza; a trajetória é robusta.
2. Margens antigas (pré-2015) dos varejistas chilenos/mexicanos/colombianos vêm de conhecimento de demonstrações financeiras, não foram reconferidas linha a linha nos filings originais nesta rodada (acesso a fetch bloqueado no ambiente); estão marcadas como "E".
3. GFG/Dafiti: série do segmento LATAM com mudanças de perímetro sinalizadas (opção A do enunciado) — a opção B não é viável com disclosure público.
4. Shopee/Temu/Shein/TikTok Shop não entram na cesta de margens (não divulgam margem LatAm), apenas no numerador do share 3P.

## 7. Arquivos

- `calcular_indices.py` — dataset completo (com flags) + cálculo reproduzível
- `tabela_final.csv` — a tabela da seção 1
- `share_3p_detalhe.csv` — mercado total, GMV 3P e share em nível
- `margens_empresas.csv`, `indices_empresas.csv`, `gmv_online_empresas.csv`

Fontes primárias principais: SEC (MELI S-1/10-K, Amazon 10-K/releases, Cnova 20-F, Netshoes 20-F), releases de resultados de Magalu, Casas Bahia, B2W, Mobly, Westwing, Enjoei, Walmex, Falabella, Cencosud, Ripley, Liverpool, Éxito e GFG; eMarketer (mercado regional); imprensa especializada (Poder360/NeoFeed/InfoMoney para Shopee; Ebit/NIQ Webshoppers para o Brasil).
