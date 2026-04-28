import pytest
from app.calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


class TestAdd:
    def test_add_positive(self, calc):
        assert calc.add(2, 3) == 5

    def test_add_negative(self, calc):
        assert calc.add(-1, -2) == -3

    def test_add_zero(self, calc):
        assert calc.add(0, 5) == 5

    def test_add_floats(self, calc):
        assert calc.add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_subtract_positive(self, calc):
        assert calc.subtract(10, 4) == 6

    def test_subtract_negative_result(self, calc):
        assert calc.subtract(3, 7) == -4

    def test_subtract_same(self, calc):
        assert calc.subtract(5, 5) == 0


class TestMultiply:
    def test_multiply_positive(self, calc):
        assert calc.multiply(3, 4) == 12

    def test_multiply_by_zero(self, calc):
        assert calc.multiply(5, 0) == 0

    def test_multiply_negative(self, calc):
        assert calc.multiply(-2, 3) == -6

    def test_multiply_floats(self, calc):
        assert calc.multiply(2.5, 4) == 10.0


class TestDivide:
    def test_divide_positive(self, calc):
        assert calc.divide(10, 2) == 5.0

    def test_divide_float_result(self, calc):
        assert calc.divide(7, 2) == 3.5

    def test_divide_by_zero_raises(self, calc):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(5, 0)

    def test_divide_negative(self, calc):
        assert calc.divide(-9, 3) == -3.0


class TestPower:
    def test_power_positive(self, calc):
        assert calc.power(2, 10) == 1024

    def test_power_zero_exp(self, calc):
        assert calc.power(5, 0) == 1

    def test_power_negative_exp(self, calc):
        assert calc.power(2, -1) == 0.5


class TestSqrt:
    def test_sqrt_perfect_square(self, calc):
        assert calc.sqrt(9) == 3.0

    def test_sqrt_zero(self, calc):
        assert calc.sqrt(0) == 0.0

    def test_sqrt_float(self, calc):
        assert abs(calc.sqrt(2) - 1.4142135623730951) < 1e-9

    def test_sqrt_negative_raises(self, calc):
        with pytest.raises(ValueError, match="Cannot take square root of a negative number"):
            calc.sqrt(-4)
