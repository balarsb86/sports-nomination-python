from eligibility import validate_name, validate_event, get_category


def test_valid_name():
    assert validate_name("Karthik Raj") is True


def test_name_too_short():
    assert validate_name("K") is False


def test_name_with_digits():
    assert validate_name("Karthik7") is False


def test_name_not_a_string():
    assert validate_name(None) is False


def test_valid_event():
    assert validate_event("cricket") is True


def test_event_ignores_case_and_spaces():
    assert validate_event("  Football ") is True


def test_unknown_event():
    assert validate_event("chess") is False


def test_event_not_a_string():
    assert validate_event(5) is False


def test_junior_category():
    assert get_category(10) == "junior"
    assert get_category(17) == "junior"


def test_senior_category():
    assert get_category(18) == "senior"
    assert get_category(35) == "senior"


def test_veteran_category():
    assert get_category(36) == "veteran"
    assert get_category(60) == "veteran"


def test_too_young_or_too_old():
    assert get_category(9) is None
    assert get_category(61) is None


def test_age_not_a_number():
    assert get_category("20") is None
