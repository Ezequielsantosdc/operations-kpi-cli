from math import isclose

from kpi_cli import calculate_kpis


def test_kpis_from_sample_data():
    result = calculate_kpis("events.csv")
    assert result["otif_rate"] == 2 / 3
    assert isclose(result["delay_rate"], 1 / 3)
    assert isclose(result["average_lead_time_days"], 11 / 3)
