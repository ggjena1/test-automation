def add(a,b):
    return(a+b)

def test_add_positive_numbers():
    result = add(10, 20)
    assert result == 30

def test_add_negative_numbers():
    result = add(-5, -10)
    assert result == -15

def test_add_zero():
    result = add(10, 0)
    assert result == 10
