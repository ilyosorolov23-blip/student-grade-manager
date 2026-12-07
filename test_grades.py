from grades import calculate_average

def test_average():
    assert calculate_average([80, 90, 100]) == 90

def test_empty():
    assert calculate_average([]) == 0
