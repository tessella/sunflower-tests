from sunflower.maker import make_sunflower
from sunflower.fibonacci import fibonacci
import pytest

def test_compare_gen_to_ref():
    rank = 0
    generated = make_sunflower(rank)    
    with open(f"./tests/data/sunflower-expected.svg", "r") as f:
        expected = f.read()
    assert(generated == expected)

def test_fibonacci_ranks():
    values = [0, 1, 1, 2, 3, 5]
    for rank in range(6):
        assert(fibonacci(rank) == values[rank])
    assert(fibonacci(10) == 55)

def test_value():
    with pytest.raises(ValueError, match="rank must be an integer"):
        fibonacci(1.2)


