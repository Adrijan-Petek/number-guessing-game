import random

def test_random_range():
    for _ in range(100):
        n = random.randint(1, 100)
        assert 1 <= n <= 100
