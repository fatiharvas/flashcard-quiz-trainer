from quiz import check_answer


def test_check_answer():
    """Test the answer checking rules"""
    assert check_answer("append", "append")
    assert check_answer("APPEND", "append")
    assert check_answer(" append ", "append")
    assert check_answer("len()", "len")
    assert check_answer("std::sort", "sort")
    assert not check_answer("pop", "append")


if __name__ == "__main__":
    test_check_answer()
    print("All tests passed")
