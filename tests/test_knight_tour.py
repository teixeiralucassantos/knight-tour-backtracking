import pytest

from knight_tour_backtracking import KnightTourError, find_knight_tour, is_valid_tour


class TestFindKnightTour:
    @pytest.mark.parametrize("n", [5, 6, 7, 8])
    def test_a_valid_tour_is_found_for_boards_with_a_known_solution(self, n):
        """Boards of size 5 and above are known to always have a
        knight's tour; this confirms Warnsdorff's rule actually
        finds one in practice, verified by an independent checker
        rather than just trusting the search succeeded."""
        tour = find_knight_tour(n)
        assert is_valid_tour(n, tour)

    def test_a_single_square_board(self):
        assert find_knight_tour(1) == [(0, 0)]

    def test_a_tour_can_start_from_any_valid_square(self):
        tour = find_knight_tour(6, start=(3, 2))
        assert is_valid_tour(6, tour)
        assert tour[0] == (3, 2)


class TestNoTourExists:
    def test_small_boards_have_no_knight_tour(self):
        with pytest.raises(KnightTourError):
            find_knight_tour(2)
        with pytest.raises(KnightTourError):
            find_knight_tour(3)


class TestValidation:
    def test_a_start_square_off_the_board_is_rejected(self):
        with pytest.raises(KnightTourError):
            find_knight_tour(5, start=(10, 10))

    def test_a_board_size_below_one_is_rejected(self):
        with pytest.raises(KnightTourError):
            find_knight_tour(0)


class TestIsValidTour:
    def test_a_genuine_tour_is_recognized_as_valid(self):
        tour = find_knight_tour(5)
        assert is_valid_tour(5, tour)

    def test_a_non_knight_move_is_rejected(self):
        assert not is_valid_tour(5, [(0, 0), (0, 1)])

    def test_a_tour_with_duplicate_squares_is_rejected(self):
        assert not is_valid_tour(5, [(0, 0)] * 25)

    def test_a_tour_that_does_not_cover_every_square_is_rejected(self):
        assert not is_valid_tour(5, [(0, 0), (2, 1), (4, 2)])
