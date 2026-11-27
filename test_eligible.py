from eligible import check_eligible
def test_return_eligible():
    assert check_eligible(9) == "not eligible"
    assert check_eligible(3) == "eligible"