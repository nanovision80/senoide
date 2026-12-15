# Lista de materiais

[`senoide-bom-estimada.xlsx`](senoide-bom-estimada.xlsx) é gerado por [`tools/gerar_bom.py`](../tools/gerar_bom.py).

| Aba | Conteúdo |
|---|---|
| Resumo | Custo por subsistema, total por bancada, contingência e custo do lote |
| BOM | 89 linhas: referência, descrição, recomendável (fabricante e part number), substituto, compatibilidade, quantidade, preço e status |
| Portadores | Kit de 70 portadores de componentes por bancada |
| Premissas | Tamanho do lote, contingência e custos-base dos portadores |

Os preços são **estimativas** (R$, dez/2026, lote de 20) e ainda não foram cotados. Para alterar a BOM, edite o script e rode `python3 tools/gerar_bom.py`.
