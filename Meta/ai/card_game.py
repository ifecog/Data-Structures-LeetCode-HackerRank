# --- requirements.txt ---
"""
No external dependencies. Uses Python standard library only.
"""

# --- card_model.py ---

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import List
import unittest


class Suit(Enum):
    HEARTS = "hearts"
    DIAMONDS = "diamonds"
    CLUBS = "clubs"
    SPADES = "spades"


class Rank(Enum):
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE = 14


@dataclass(frozen=True)
class Card:
    rank: Rank
    suit: Suit


@dataclass
class Hand:
    cards: List[Card]

    def ranks(self) -> List[int]:
        """Return rank values as integers, sorted ascending."""
        values = [card.rank.value for card in self.cards]
        return sorted(values)

    def is_flush(self) -> bool:
        """True if all cards have the same suit and there are at least two cards."""
        if len(self.cards) < 2:
            return False
        first_rank = self.cards[0].rank
        return all(card.rank == first_rank for card in self.cards)

    def is_straight(self) -> bool:
        """
        True if ranks form a consecutive sequence (e.g. 3,4,5 or 10,J,Q).
        Does not need to handle Ace-low specially.
        """
        values = self.ranks()
        if len(values) < 2:
            return False
        # Consecutive if the max minus min matches the length minus one.
        return values[-1] - values[0] == len(values) - 1

    def score(self) -> int:
        """
        Compute a deterministic, non-negative score.

        Intended behaviour:
          - base score should depend on the card ranks
          - bonus for a flush hand
          - bonus for a straight hand
        """
        values = self.ranks()
        if not values:
            return 0
        base = max(values)  # deliberately simplistic base rule

        # Add simple bonuses for patterns.
        if self.is_flush():
            base += 20
        if self.is_straight():
            base += 30
        return base


def compare_hands(hand1: Hand, hand2: Hand) -> int:
    """
    Compare two hands.
    Returns:
        -1 if hand1 < hand2
         0 if equal
        +1 if hand1 > hand2
    """
    raise NotImplementedError("Hand comparison is not implemented yet.")


# --- tests/test_card_game.py ---


class TestBasicScoring(unittest.TestCase):
    def test_single_card_value(self):
        hand = Hand([Card(Rank.TEN, Suit.HEARTS)])
        self.assertEqual(hand.score(), 10)

    def test_hand_sum_of_ranks(self):
        hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.THREE, Suit.SPADES),
                Card(Rank.FIVE, Suit.CLUBS),
            ]
        )
        # Base score should depend on the sum of rank values when there is no pattern.
        self.assertEqual(hand.score(), 2 + 3 + 5)


class TestFlushLogic(unittest.TestCase):
    def test_flush_detection_true(self):
        # All cards share the same suit -> flush.
        hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.FIVE, Suit.HEARTS),
                Card(Rank.KING, Suit.HEARTS),
            ]
        )
        self.assertTrue(hand.is_flush())

    def test_flush_detection_false(self):
        # Same rank but mixed suits -> not a flush.
        hand = Hand(
            [
                Card(Rank.SEVEN, Suit.HEARTS),
                Card(Rank.SEVEN, Suit.CLUBS),
                Card(Rank.SEVEN, Suit.SPADES),
            ]
        )
        self.assertFalse(hand.is_flush())

    def test_flush_bonus_added_to_score(self):
        # A flush should receive a noticeable score boost compared to the base sum.
        hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.FIVE, Suit.HEARTS),
                Card(Rank.KING, Suit.HEARTS),
            ]
        )
        base_sum = 2 + 5 + 13
        self.assertEqual(hand.score(), base_sum + 20)


class TestStraightLogic(unittest.TestCase):
    def test_straight_detection_true(self):
        # 5,6,7 is a simple straight.
        hand = Hand(
            [
                Card(Rank.FIVE, Suit.HEARTS),
                Card(Rank.SIX, Suit.CLUBS),
                Card(Rank.SEVEN, Suit.SPADES),
            ]
        )
        self.assertTrue(hand.is_straight())

    def test_straight_detection_false(self):
        # Values are not a clean consecutive run.
        hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.TWO, Suit.CLUBS),
                Card(Rank.FOUR, Suit.DIAMONDS),
            ]
        )
        self.assertFalse(hand.is_straight())

    def test_straight_bonus_added(self):
        # A straight should receive a noticeable score boost based on the base sum.
        hand = Hand(
            [
                Card(Rank.TEN, Suit.HEARTS),
                Card(Rank.JACK, Suit.CLUBS),
                Card(Rank.QUEEN, Suit.DIAMONDS),
            ]
        )
        base_sum = 10 + 11 + 12
        self.assertEqual(hand.score(), base_sum + 30)


class TestComparison(unittest.TestCase):
    def test_compare_higher_score_wins(self):
        hand1 = Hand(
            [
                Card(Rank.TEN, Suit.HEARTS),
                Card(Rank.THREE, Suit.CLUBS),
            ]
        )
        hand2 = Hand(
            [
                Card(Rank.NINE, Suit.DIAMONDS),
                Card(Rank.THREE, Suit.SPADES),
            ]
        )
        self.assertEqual(compare_hands(hand1, hand2), 1)

    def test_compare_tie_returns_zero(self):
        hand1 = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.FOUR, Suit.CLUBS),
            ]
        )
        hand2 = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.FOUR, Suit.CLUBS),
            ]
        )
        self.assertEqual(compare_hands(hand1, hand2), 0)

    def test_flush_beats_non_flush_with_same_base_sum(self):
        # Both hands have the same sum of ranks, but one is a flush.
        flush_hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.THREE, Suit.HEARTS),
                Card(Rank.FIVE, Suit.HEARTS),
            ]
        )
        plain_hand = Hand(
            [
                Card(Rank.TWO, Suit.HEARTS),
                Card(Rank.THREE, Suit.CLUBS),
                Card(Rank.FIVE, Suit.DIAMONDS),
            ]
        )
        # The flush hand should win because of the pattern bonus.
        self.assertEqual(compare_hands(flush_hand, plain_hand), 1)


if __name__ == "__main__":
    unittest.main() # fyi this calls sys.exit()
