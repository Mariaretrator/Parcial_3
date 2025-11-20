from prueba import resta


def test_resta():
    assert resta(10, 5) == 5
    assert resta(0, 0) == 0
    assert resta(-1, -1) == 0
    assert resta(5, 10) == -5
