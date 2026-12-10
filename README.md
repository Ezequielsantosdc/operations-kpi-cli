# Operations KPI CLI

CLI autoral para calcular indicadores operacionais a partir de eventos de entrega. O projeto mostra como transformar registros simples em métricas de OTIF, lead time médio e taxa de atraso, mantendo as regras explícitas e testáveis.

## Executar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python kpi_cli.py events.csv
pytest -q
```

## Indicadores

- **OTIF:** entrega no prazo e completa
- **Lead time médio:** dias entre expedição e entrega
- **Taxa de atraso:** proporção de entregas após o prazo

Os eventos são sintéticos e não representam dados proprietários.
