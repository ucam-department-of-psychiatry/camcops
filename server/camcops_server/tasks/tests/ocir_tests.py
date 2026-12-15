"""
camcops_server/tasks/tests/ocir_tests.py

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

Test OCI-R task.

"""

from unittest import TestCase

from camcops_server.tasks.ocir import Ocir


class OcirTests(TestCase):
    ALL_QUESTIONS = range(1, 18 + 1)

    WASHING_QUESTIONS = [5, 11, 17]
    OBSESSING_QUESTIONS = [6, 12, 18]
    HOARDING_QUESTIONS = [1, 7, 13]
    ORDERING_QUESTIONS = [3, 9, 15]
    CHECKING_QUESTIONS = [2, 8, 14]
    NEUTRALISING_QUESTIONS = [4, 10, 16]

    NOT_AT_ALL = 0
    EXTREMELY = 4

    def test_max_score_is_72(self) -> None:
        ocir = Ocir()
        for q_num in self.ALL_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.score(), 72)

    def test_min_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.ALL_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.score(), 0)

    def test_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.ALL_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q1 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.score())

    def test_incomplete_when_answers_missing(self) -> None:
        ocir = Ocir()

        self.assertFalse(ocir.is_complete())

    def test_complete_when_all_answered(self) -> None:
        ocir = Ocir()

        for q_num in self.ALL_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertTrue(ocir.is_complete())

    def test_washing_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.WASHING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q5 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.washing_score())

    def test_min_washing_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.WASHING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.washing_score(), 0)

    def test_max_washing_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.WASHING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.washing_score(), 12)

    def test_obsessing_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.OBSESSING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q6 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.obsessing_score())

    def test_min_obsessing_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.OBSESSING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.obsessing_score(), 0)

    def test_max_obsessing_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.OBSESSING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.obsessing_score(), 12)

    def test_hoarding_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.HOARDING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q1 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.hoarding_score())

    def test_min_hoarding_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.HOARDING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.hoarding_score(), 0)

    def test_max_hoarding_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.HOARDING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.hoarding_score(), 12)

    def test_ordering_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.ORDERING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q3 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.ordering_score())

    def test_min_ordering_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.ORDERING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.ordering_score(), 0)

    def test_max_ordering_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.ORDERING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.ordering_score(), 12)

    def test_checking_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.CHECKING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q2 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.checking_score())

    def test_min_checking_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.CHECKING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.checking_score(), 0)

    def test_max_checking_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.CHECKING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.checking_score(), 12)

    def test_neutralising_score_is_none_if_any_none(self) -> None:
        ocir = Ocir()

        for q_num in self.NEUTRALISING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        ocir.q4 = None  # type: ignore[attr-defined]

        self.assertIsNone(ocir.neutralising_score())

    def test_min_neutralising_score_is_0(self) -> None:
        ocir = Ocir()

        for q_num in self.NEUTRALISING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.NOT_AT_ALL)

        self.assertEqual(ocir.neutralising_score(), 0)

    def test_max_neutralising_score_is_12(self) -> None:
        ocir = Ocir()

        for q_num in self.NEUTRALISING_QUESTIONS:
            setattr(ocir, f"q{q_num}", self.EXTREMELY)

        self.assertEqual(ocir.neutralising_score(), 12)
