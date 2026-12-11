from src.clamp.clamp import clamp


def test_clamp_keeps_a_value_inside_the_range() -> None:
    """A value already in [low, high] comes back unchanged."""
    # Arrange
    expected = 5

    # Act
    actual = clamp(5, 0, 10)

    # Assert
    assert actual == expected


def test_clamp_pulls_a_value_up_to_low() -> None:
    """A value under the range comes back as low."""
    # Arrange
    expected = 0

    # Act
    actual = clamp(-3, 0, 10)

    # Assert
    assert actual == expected


def test_clamp_pulls_a_value_down_to_high() -> None:
    """A value over the range comes back as high."""
    # Arrange
    expected = 10

    # Act
    actual = clamp(42, 0, 10)

    # Assert
    assert actual == expected
