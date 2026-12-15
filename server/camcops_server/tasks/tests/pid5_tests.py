"""
camcops_server/tasks/tests/pid5_tests.py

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

Test PID-5 task.

"""

from typing import Generator
from unittest import TestCase

from camcops_server.tasks.pid5 import Pid5


class Pid5Tests(TestCase):
    def test_max_score_is_660(self) -> None:
        pid5 = Pid5()

        for q_num in self.normal_scoring_questions():
            setattr(pid5, f"q{q_num}", Pid5.VERY_TRUE_OR_OFTEN_TRUE)

        for q_num in Pid5.REVERSE_SCORING_QUESTIONS:
            setattr(pid5, f"q{q_num}", Pid5.VERY_FALSE_OR_OFTEN_FALSE)

        self.assertEqual(pid5.score(), 660)

    def test_min_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in self.normal_scoring_questions():
            setattr(pid5, f"q{q_num}", Pid5.VERY_FALSE_OR_OFTEN_FALSE)

        for q_num in Pid5.REVERSE_SCORING_QUESTIONS:
            setattr(pid5, f"q{q_num}", Pid5.VERY_TRUE_OR_OFTEN_TRUE)

        self.assertEqual(pid5.score(), 0)

    def test_score_is_none_if_any_none(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.ALL_QUESTIONS:
            setattr(pid5, f"q{q_num}", Pid5.VERY_TRUE_OR_OFTEN_TRUE)

        pid5.q1 = None  # type: ignore[attr-defined]

        self.assertIsNone(pid5.score())

    def test_incomplete_when_answers_missing(self) -> None:
        pid5 = Pid5()

        self.assertFalse(pid5.is_complete())

    def test_complete_when_all_answered(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.ALL_QUESTIONS:
            setattr(pid5, f"q{q_num}", Pid5.VERY_TRUE_OR_OFTEN_TRUE)

        self.assertTrue(pid5.is_complete())

    def test_anhedonia_score_is_none_if_any_none(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["anhedonia"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        pid5.q1 = None  # type: ignore[attr-defined]

        self.assertIsNone(pid5.trait_facet_score("anhedonia"))

    def test_min_anhedonia_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["anhedonia"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("anhedonia"), 0)

    def test_max_anhedonia_score_is_24(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["anhedonia"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("anhedonia"), 24)

    def test_min_anxiousness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["anxiousness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("anxiousness"), 0)

    def test_max_anxiousness_score_is_27(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["anxiousness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("anxiousness"), 27)

    def test_min_attention_seeking_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["attention_seeking"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("attention_seeking"), 0)

    def test_max_attention_seeking_score_is_24(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["attention_seeking"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("attention_seeking"), 24)

    def test_min_callousness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["callousness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("callousness"), 0)

    def test_max_callousness_score_is_42(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["callousness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("callousness"), 42)

    def test_min_deceitfulness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["deceitfulness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("deceitfulness"), 0)

    def test_max_deceitfulness_score_is_30(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["deceitfulness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("deceitfulness"), 30)

    def test_min_depressivity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["depressivity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("depressivity"), 0)

    def test_max_depressivity_score_is_42(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["depressivity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("depressivity"), 42)

    def test_min_distractibility_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["distractibility"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("distractibility"), 0)

    def test_max_distractibility_score_is_27(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["distractibility"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("distractibility"), 27)

    def test_min_eccentricity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["eccentricity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("eccentricity"), 0)

    def test_max_eccentricity_score_is_39(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["eccentricity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("eccentricity"), 39)

    def test_min_emotional_lability_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["emotional_lability"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("emotional_lability"), 0)

    def test_max_emotional_lability_score_is_21(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["emotional_lability"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("emotional_lability"), 21)

    def test_min_grandiosity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["grandiosity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("grandiosity"), 0)

    def test_max_grandiosity_score_is_18(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["grandiosity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("grandiosity"), 18)

    def test_min_hostility_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["hostility"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("hostility"), 0)

    def test_max_hostility_score_is_30(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["hostility"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("hostility"), 30)

    def test_min_impulsivity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["impulsivity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("impulsivity"), 0)

    def test_max_impulsivity_score_is_18(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["impulsivity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("impulsivity"), 18)

    def test_min_intimacy_avoidance_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["intimacy_avoidance"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("intimacy_avoidance"), 0)

    def test_max_intimacy_avoidance_score_is_18(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["intimacy_avoidance"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("intimacy_avoidance"), 18)

    def test_min_irresponsibility_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["irresponsibility"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("irresponsibility"), 0)

    def test_max_irresponsibility_score_is_21(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["irresponsibility"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("irresponsibility"), 21)

    def test_min_manipulativeness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["manipulativeness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("manipulativeness"), 0)

    def test_max_manipulativeness_score_is_15(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["manipulativeness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("manipulativeness"), 15)

    def test_min_perceptual_dysregulation_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["perceptual_dysregulation"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("perceptual_dysregulation"), 0)

    def test_max_perceptual_dysregulation_score_is_36(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["perceptual_dysregulation"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(
            pid5.trait_facet_score("perceptual_dysregulation"), 36
        )

    def test_min_perseveration_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["perseveration"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("perseveration"), 0)

    def test_max_perseveration_score_is_27(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["perseveration"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("perseveration"), 27)

    def test_min_restricted_affectivity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["restricted_affectivity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("restricted_affectivity"), 0)

    def test_max_restricted_affectivity_score_is_21(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["restricted_affectivity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("restricted_affectivity"), 21)

    def test_min_rigid_perfectionism_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["rigid_perfectionism"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("rigid_perfectionism"), 0)

    def test_max_rigid_perfectionism_score_is_30(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["rigid_perfectionism"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("rigid_perfectionism"), 30)

    def test_min_risk_taking_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["risk_taking"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("risk_taking"), 0)

    def test_max_risk_taking_score_is_42(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["risk_taking"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("risk_taking"), 42)

    def test_min_separation_insecurity_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["separation_insecurity"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("separation_insecurity"), 0)

    def test_max_separation_insecurity_score_is_21(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["separation_insecurity"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("separation_insecurity"), 21)

    def test_min_submissiveness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["submissiveness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("submissiveness"), 0)

    def test_max_submissiveness_score_is_12(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["submissiveness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("submissiveness"), 12)

    def test_min_suspiciousness_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["suspiciousness"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("suspiciousness"), 0)

    def test_max_suspiciousness_score_is_21(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["suspiciousness"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("suspiciousness"), 21)

    def test_min_unusual_beliefs_and_experiences_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["unusual_beliefs_and_experiences"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(
            pid5.trait_facet_score("unusual_beliefs_and_experiences"), 0
        )

    def test_max_unusual_beliefs_and_experiences_score_is_24(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["unusual_beliefs_and_experiences"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(
            pid5.trait_facet_score("unusual_beliefs_and_experiences"), 24
        )

    def test_min_withdrawal_score_is_0(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["withdrawal"]:
            setattr(pid5, f"q{q_num}", self.non_scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("withdrawal"), 0)

    def test_max_withdrawal_score_is_30(self) -> None:
        pid5 = Pid5()

        for q_num in Pid5.TRAIT_FACETS["withdrawal"]:
            setattr(pid5, f"q{q_num}", self.scoring_answer(q_num))

        self.assertEqual(pid5.trait_facet_score("withdrawal"), 30)

    def non_scoring_answer(self, q_num: int) -> int:
        if q_num in Pid5.REVERSE_SCORING_QUESTIONS:
            return Pid5.VERY_TRUE_OR_OFTEN_TRUE

        return Pid5.VERY_FALSE_OR_OFTEN_FALSE

    def scoring_answer(self, q_num: int) -> int:
        if q_num in Pid5.REVERSE_SCORING_QUESTIONS:
            return Pid5.VERY_FALSE_OR_OFTEN_FALSE

        return Pid5.VERY_TRUE_OR_OFTEN_TRUE

    def normal_scoring_questions(self) -> Generator[str, None, None]:
        for q_num in Pid5.ALL_QUESTIONS:
            if q_num not in Pid5.REVERSE_SCORING_QUESTIONS:
                yield q_num
