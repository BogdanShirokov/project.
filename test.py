import pytest
from pechka import IndustrialFurnace


def test_creation():
    oven = IndustrialFurnace("Вулкан", 1000, 5.0, 50, "Сталь")
    assert oven.name == "Вулкан"
    assert oven.get_temperature() == 20.0
    assert oven.energy_consumption == 0


def test_validation():
    oven = IndustrialFurnace("Тест", 1000, 2, 10, "Чугун")
    with pytest.raises(ValueError):
        oven.max_temp = -500 


def test_heating_logic():
    oven = IndustrialFurnace("Тест", 1000, 2, 100, "Сталь")
    temp_before = oven.get_temperature()
    oven.heat(control_signal=1.0, time_step=10)
    assert oven.get_temperature() > temp_before