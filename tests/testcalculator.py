# content of testcalculator.py
class TestBasicCalculator:
    
    def test_multiply(self):
        x = 5
        ans = x * 1
        assert ans == 5
        assert ans

    def test_subtract(self):
        x = 5
        ans = x - 1
        assert ans == 4
        assert ans

    def test_addition(self):
        x = 7
        ans = x + 1
        assert ans == 8
        assert ans
    
    def test_division(self):
        x = 49
        ans = x / 7
        assert ans == 8
        assert ans