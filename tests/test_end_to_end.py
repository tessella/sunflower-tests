from sunflower.maker import make_sunflower

def test_compare_gen_to_ref():
    rank = 0
    generated = make_sunflower(rank)    
    with open("./data/sunflower-expected.svg", "r") as f:
        expected = f.read()
    assert(generated == expected)