import pytest

from nominations import NominationBoard, MAX_PER_EVENT


def fill_event(board, event):
    for i in range(MAX_PER_EVENT):
        board.nominate("Player " + "ABC"[i], 20, event)


def test_nominate_player():
    board = NominationBoard()
    result = board.nominate("Karthik", 20, "cricket")
    assert result["id"] == 1
    assert result["category"] == "senior"
    assert result["event"] == "cricket"


def test_name_and_event_are_cleaned():
    board = NominationBoard()
    result = board.nominate("  Karthik ", 20, " Cricket")
    assert result["name"] == "Karthik"
    assert result["event"] == "cricket"


def test_ids_increase():
    board = NominationBoard()
    board.nominate("Karthik", 20, "cricket")
    second = board.nominate("Meena", 16, "football")
    assert second["id"] == 2
    assert second["category"] == "junior"


def test_invalid_name_rejected():
    board = NominationBoard()
    with pytest.raises(ValueError, match="Invalid name"):
        board.nominate("", 20, "cricket")


def test_unknown_event_rejected():
    board = NominationBoard()
    with pytest.raises(ValueError, match="Unknown event"):
        board.nominate("Karthik", 20, "chess")


def test_invalid_age_rejected():
    board = NominationBoard()
    with pytest.raises(ValueError, match="Age"):
        board.nominate("Karthik", 5, "cricket")


def test_duplicate_nomination_rejected():
    board = NominationBoard()
    board.nominate("Karthik", 20, "cricket")
    with pytest.raises(ValueError, match="Already nominated"):
        board.nominate("KARTHIK", 20, "Cricket")


def test_same_player_can_join_another_event():
    board = NominationBoard()
    board.nominate("Karthik", 20, "cricket")
    board.nominate("Karthik", 20, "football")
    assert len(board.nominations) == 2


def test_event_full_rejected():
    board = NominationBoard()
    fill_event(board, "cricket")
    with pytest.raises(ValueError, match="full"):
        board.nominate("Late Player", 22, "cricket")


def test_is_full():
    board = NominationBoard()
    assert board.is_full("cricket") is False
    fill_event(board, "cricket")
    assert board.is_full("cricket") is True


def test_withdraw_frees_a_place():
    board = NominationBoard()
    fill_event(board, "cricket")
    assert board.withdraw(1) is True
    assert board.is_full("cricket") is False


def test_withdraw_missing_id():
    board = NominationBoard()
    assert board.withdraw(99) is False


def test_list_by_event():
    board = NominationBoard()
    board.nominate("Karthik", 20, "cricket")
    board.nominate("Meena", 16, "football")
    assert len(board.list_by_event("cricket")) == 1
    assert board.list_by_event("badminton") == []


def test_count_by_category():
    board = NominationBoard()
    board.nominate("Karthik", 20, "cricket")
    board.nominate("Meena", 16, "football")
    board.nominate("Ravi", 45, "athletics")
    counts = board.count_by_category()
    assert counts["junior"] == 1
    assert counts["senior"] == 1
    assert counts["veteran"] == 1
