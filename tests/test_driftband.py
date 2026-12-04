from driftband import plan


def test_inside_the_band_does_not_trade():
    result = plan({"AAA": 52, "BBB": 48}, {"AAA": 0.5, "BBB": 0.5}, band=0.05)
    assert result["rebalance"] is False
    assert result["trades"] == []


def test_a_breach_proposes_funding_neutral_trades():
    result = plan({"AAA": 80, "BBB": 20}, {"AAA": 0.5, "BBB": 0.5}, band=0.05)
    assert result["rebalance"] is True
    amounts = {trade["symbol"]: trade["amount"] for trade in result["trades"]}
    assert amounts["AAA"] == -30
    assert amounts["BBB"] == 30
    assert sum(trade["amount"] for trade in result["trades"]) == 0
