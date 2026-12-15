"""
camcops_server/tasks/tests/ders_tests.py

===============================================================================

    Copyright (C) 2012, University of Cambridge, Department of Psychiatry.
    Created by Rudolf Cardinal (rnc1001@cam.ac.uk).

    This file is part of CamCOPS.

    CamCOPS is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    CamCOPS is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with CamCOPS. If not, see <https://www.gnu.org/licenses/>.

===============================================================================

Test DERS task.

"""

from unittest import TestCase

from camcops_server.tasks.ders import Ders


class DersTests(TestCase):
    def test_max_score_is_180(self) -> None:
        ders = Ders()
        for q_num in Ders.ALL_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.score(), 180)

    def test_min_score_is_36(self) -> None:
        ders = Ders()
        for q_num in Ders.ALL_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.score(), 36)

    def test_score_is_none_if_any_none(self) -> None:
        ders = Ders()

        for q_num in Ders.ALL_QUESTIONS:
            setattr(ders, f"q{q_num}", Ders.ALMOST_ALWAYS)

        ders.q1 = None  # type: ignore[attr-defined]

        self.assertIsNone(ders.score())

    def test_incomplete_when_answers_missing(self) -> None:
        ders = Ders()

        self.assertFalse(ders.is_complete())

    def test_complete_when_all_answered(self) -> None:
        ders = Ders()

        for q_num in Ders.ALL_QUESTIONS:
            setattr(ders, f"q{q_num}", Ders.ALMOST_NEVER)

        self.assertTrue(ders.is_complete())

    def test_nonacceptance_score_is_none_if_any_none(self) -> None:
        ders = Ders()

        for q_num in Ders.NONACCEPTANCE_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        ders.q11 = None  # type: ignore[attr-defined]

        self.assertIsNone(ders.nonacceptance_score())

    def test_min_nonacceptance_score_is_6(self) -> None:
        ders = Ders()

        for q_num in Ders.NONACCEPTANCE_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.nonacceptance_score(), 6)

    def test_max_nonacceptance_score_is_30(self) -> None:
        ders = Ders()

        for q_num in Ders.NONACCEPTANCE_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.nonacceptance_score(), 30)

    def test_min_goals_score_is_5(self) -> None:
        ders = Ders()

        for q_num in Ders.GOALS_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.goals_score(), 5)

    def test_max_goals_score_is_25(self) -> None:
        ders = Ders()

        for q_num in Ders.GOALS_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.goals_score(), 25)

    def test_min_impulse_score_is_6(self) -> None:
        ders = Ders()

        for q_num in Ders.IMPULSE_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.impulse_score(), 6)

    def test_max_impulse_score_is_30(self) -> None:
        ders = Ders()

        for q_num in Ders.IMPULSE_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.impulse_score(), 30)

    def test_min_awareness_score_is_6(self) -> None:
        ders = Ders()

        for q_num in Ders.AWARENESS_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.awareness_score(), 6)

    def test_max_awareness_score_is_30(self) -> None:
        ders = Ders()

        for q_num in Ders.AWARENESS_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.awareness_score(), 30)

    def test_min_strategies_score_is_8(self) -> None:
        ders = Ders()

        for q_num in Ders.STRATEGIES_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.strategies_score(), 8)

    def test_max_strategies_score_is_40(self) -> None:
        ders = Ders()

        for q_num in Ders.STRATEGIES_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.strategies_score(), 40)

    def test_min_clarity_score_is_5(self) -> None:
        ders = Ders()

        for q_num in Ders.CLARITY_QUESTIONS:
            setattr(ders, f"q{q_num}", self.min_scoring_answer(q_num))

        self.assertEqual(ders.clarity_score(), 5)

    def test_max_clarity_score_is_25(self) -> None:
        ders = Ders()

        for q_num in Ders.CLARITY_QUESTIONS:
            setattr(ders, f"q{q_num}", self.max_scoring_answer(q_num))

        self.assertEqual(ders.clarity_score(), 25)

    def min_scoring_answer(self, q_num: int) -> int:
        if q_num in Ders.REVERSE_SCORING_QUESTIONS:
            return Ders.ALMOST_ALWAYS

        return Ders.ALMOST_NEVER

    def max_scoring_answer(self, q_num: int) -> int:
        if q_num in Ders.REVERSE_SCORING_QUESTIONS:
            return Ders.ALMOST_NEVER

        return Ders.ALMOST_ALWAYS
