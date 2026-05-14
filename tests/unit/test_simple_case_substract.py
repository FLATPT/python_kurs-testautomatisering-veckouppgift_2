from src.uppgift_0_simple_case.simple_case_subtract import subtract

def test_simple_case_subtract():
    a= 5
    b= 3
    subtraction = subtract(a, b)
    assert subtraction == 2
