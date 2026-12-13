from config.universe import NDX100, tickers, by_ticker


def test_tickers_unique():
    t = tickers()
    assert len(t) == len(set(t))


def test_universe_size():
    assert len(NDX100) == 93


def test_ticker_format():
    for t in tickers():
        code, exch = t.split(".")
        assert code.isdigit() and len(code) == 6
        assert exch in {"SS", "SZ"}


def test_lookup():
    h = by_ticker("600519.SS")
    assert h is not None and h.name == "贵州茅台"
    assert by_ticker("999999.SS") is None


def test_known_duplicates_removed():
    t = tickers()
    assert t.count("601100.SS") == 1
    assert t.count("002028.SZ") == 1
