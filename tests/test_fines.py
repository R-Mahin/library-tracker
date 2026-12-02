import pytest
from app.fines import NoFine, PerDayFine, get_fine_strategy


# Verify PerDayFine charges 0 within 14 days (days_late <= 0) and 2 taka/day after
def test_per_day_fine_within_due_date():
    strategy = PerDayFine()
    assert strategy.calculate(0) == 0
    assert strategy.calculate(-3) == 0


def test_per_day_fine_overdue():
    strategy = PerDayFine()
    assert strategy.calculate(1) == 2
    assert strategy.calculate(5) == 10


# Verify NoFine always returns 0
def test_no_fine_always_zero():
    strategy = NoFine()
    assert strategy.calculate(0) == 0
    assert strategy.calculate(10) == 0


# Verify factory method returns expected strategy instances or raises ValueError
def test_get_fine_strategy_valid():
    assert isinstance(get_fine_strategy("per_day"), PerDayFine)
    assert isinstance(get_fine_strategy("none"), NoFine)


def test_get_fine_strategy_unknown():
    with pytest.raises(ValueError):
        get_fine_strategy("unknown")
