"""
camcops_server/tasks/pid5.py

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

**Personality Inventory for DSM-5—Adult (PID-5) task.**

"""

from typing import Any, Iterable, Type

from cardinal_pythonlib.stringfunc import strseq
from sqlalchemy.sql.sqltypes import Integer

from camcops_server.cc_modules.cc_constants import CssClass
from camcops_server.cc_modules.cc_csv import to_csv
from camcops_server.cc_modules.cc_ctvinfo import CtvInfo, CTV_INCOMPLETE
from camcops_server.cc_modules.cc_db import add_multiple_columns
from camcops_server.cc_modules.cc_fhir import (
    FHIRAnsweredQuestion,
    FHIRAnswerType,
    FHIRQuestionType,
)
from camcops_server.cc_modules.cc_html import a_href, answer, span_id, th, tr
from camcops_server.cc_modules.cc_request import CamcopsRequest
from camcops_server.cc_modules.cc_summaryelement import SummaryElement
from camcops_server.cc_modules.cc_task import Task, TaskHasPatientMixin


class Pid5(TaskHasPatientMixin, Task):  # type: ignore[misc]
    __tablename__ = "pid5"
    shortname = "PID-5"

    PREFIX = "q"

    FIRST_Q = 1
    LAST_Q = 220

    MIN_Q_SCORE = 0
    MAX_Q_SCORE = 3

    MAX_TOTAL_SCORE = LAST_Q * MAX_Q_SCORE

    ALL_FIELD_NAMES = strseq(PREFIX, FIRST_Q, LAST_Q)
    ALL_QUESTIONS = range(FIRST_Q, LAST_Q + 1)

    TRAIT_FACETS = {
        "anhedonia": [1, 23, 26, 30, 124, 155, 157, 189],
        "anxiousness": [79, 93, 95, 96, 109, 110, 130, 141, 174],
        "attention_seeking": [14, 43, 74, 111, 113, 173, 191, 211],
        "callousness": [
            11,
            13,
            19,
            54,
            72,
            73,
            90,
            153,
            166,
            183,
            198,
            200,
            207,
            208,
        ],
        "deceitfulness": [41, 53, 56, 76, 126, 134, 142, 206, 214, 218],
        "depressivity": [
            27,
            61,
            66,
            81,
            86,
            104,
            119,
            148,
            151,
            163,
            168,
            169,
            178,
            212,
        ],
        "distractibility": [6, 29, 47, 68, 88, 118, 132, 144, 199],
        "eccentricity": [
            5,
            21,
            24,
            25,
            33,
            52,
            55,
            70,
            71,
            152,
            172,
            185,
            205,
        ],
        "emotional_lability": [18, 62, 102, 122, 138, 165, 181],
        "grandiosity": [40, 65, 114, 179, 187, 197],
        "hostility": [28, 32, 38, 85, 92, 116, 158, 170, 188, 216],
        "impulsivity": [4, 16, 17, 22, 58, 204],
        "intimacy_avoidance": [89, 97, 108, 120, 145, 203],
        "irresponsibility": [31, 129, 156, 160, 171, 201, 210],
        "manipulativeness": [107, 125, 162, 180, 219],
        "perceptual_dysregulation": [
            36,
            37,
            42,
            44,
            59,
            77,
            83,
            154,
            192,
            193,
            213,
            217,
        ],
        "perseveration": [46, 51, 60, 78, 80, 100, 121, 128, 137],
        "restricted_affectivity": [8, 45, 84, 91, 101, 167, 184],
        "rigid_perfectionism": [
            34,
            49,
            105,
            115,
            123,
            135,
            140,
            176,
            196,
            220,
        ],
        "risk_taking": [
            3,
            7,
            35,
            39,
            48,
            67,
            69,
            87,
            98,
            112,
            159,
            164,
            195,
            215,
        ],
        "separation_insecurity": [12, 50, 57, 64, 127, 149, 175],
        "submissiveness": [9, 15, 63, 202],
        "suspiciousness": [2, 103, 117, 131, 133, 177, 190],
        "unusual_beliefs_and_experiences": [
            94,
            99,
            106,
            139,
            143,
            150,
            194,
            209,
        ],
        "withdrawal": [10, 20, 75, 82, 136, 146, 147, 161, 182, 186],
    }

    TRAIT_DOMAINS = {
        "negative_affect": [
            "emotional_lability",
            "anxiousness",
            "separation_insecurity",
        ],
        "detachment": ["withdrawal", "anhedonia", "intimacy_avoidance"],
        "antagonism": ["manipulativeness", "deceitfulness", "grandiosity"],
        "disinhibition": [
            "irresponsibility",
            "impulsivity",
            "distractibility",
        ],
        "psychoticism": [
            "unusual_beliefs_and_experiences",
            "eccentricity",
            "perceptual_dysregulation",
        ],
    }

    REVERSE_SCORING_QUESTIONS = [
        7,
        30,
        35,
        58,
        87,
        90,
        96,
        97,
        98,
        131,
        142,
        155,
        164,
        177,
        210,
        215,
    ]

    # Internal coding (not scoring)
    VERY_FALSE_OR_OFTEN_FALSE = 0
    SOMETIMES_OR_SOMEWHAT_FALSE = 1
    SOMETIMES_OR_SOMEWHAT_TRUE = 2
    VERY_TRUE_OR_OFTEN_TRUE = 3

    @classmethod
    def extend_columns(cls: Type["Pid5"], **kwargs: Any) -> None:
        add_multiple_columns(
            cls,
            cls.PREFIX,
            cls.FIRST_Q,
            cls.LAST_Q,
            coltype=Integer,
            minimum=0,
            maximum=cls.MAX_Q_SCORE,
            comment_fmt=cls.PREFIX + "{n} - {s}",
            comment_strings=[
                "don't get pleasure",
                "people out to get me",
                "reckless behaviour",
                "act on impulse",
                "unusual ideas",
                "lose track conversations",
                "avoid risky situations",
                "cold fish",
                "change for others",
                "avoid getting close",
                "physical fights",
                "dread being alone",
                "rude and unfriendly",
                "seek people's attention",
                "do what others think",
                "impulsive without thinking",
                "rash decisions",
                "unexplained mood changes",
                "don't care about suffering",
                "keep to myself",
                "say strange things",
                "spur of moment",
                "nothing interests me",
                "weird behaviour",
                "strange thinking",
                "never enjoy life",
                "nothing really matters",
                "snap at people",
                "can't concentrate",
                "energetic person",
                "irresponsible",
                "can be mean",
                "odd thought patterns",
                "things exactly in place",
                "avoid risky activities",
                "dreams versus reality",
                "body feels unreal",
                "easily angered",
                "no limits risks",
                "more important than others",
                "make up stories",
                "forget my actions",
                "need admiration",
                "objects look different",
                "short emotional reactions",
                "can't stop activities",
                "poor forward planning",
                "do risky things",
                "focus on details",
                "worry about loneliness",
                "perfection misses opportunities",
                "thoughts don't make sense",
                "make up things",
                "unbothered by injuries",
                "people find me weird",
                "flattery for gain",
                "prefer bad relationships",
                "think before acting",
                "vivid dreamlike images",
                "repeat ineffective approaches",
                "dissatisfied with myself",
                "strong emotional reactions",
                "follow others' instructions",
                "can't stand solitude",
                "outstanding qualities",
                "hopeless future",
                "enjoy taking risks",
                "attention prevents goals",
                "ignore potential risks",
                "odd or unusual",
                "strange unpredictable thoughts",
                "ignore others' feelings",
                "step on toes",
                "love getting attention",
                "avoid group activities",
                "sneaky for gain",
                "familiar objects seem new",
                "difficulty switching activities",
                "worry about disasters",
                "can't change approach",
                "better off dead",
                "keep my distance",
                "can't control thoughts",
                "don't get emotional",
                "resent being told",
                "ashamed of failures",
                "avoid all danger",
                "difficulty pursuing goals",
                "avoid romance",
                "never harm others",
                "don't show emotions",
                "short temper",
                "worry about past mistakes",
                "unusual mental abilities",
                "nervous about future",
                "rarely worry",
                "enjoy being in love",
                "prefer playing safe",
                "hear unheard things",
                "fixated on things",
                "hard to read emotions",
                "highly emotional person",
                "others take advantage",
                "feel like failure",
                "absolute perfection required",
                "sense someone's presence",
                "make people comply",
                "break off relationships",
                "always worrying",
                "worry about everything",
                "stand out in crowds",
                "accept some risk",
                "bold attention grabbing",
                "better than everyone",
                "everything neatly arranged",
                "get revenge",
                "guard against deception",
                "trouble focusing mind",
                "talk about suicide",
                "uninterested in sex",
                "get stuck on things",
                "emotional overreactions",
                "insist on perfection",
                "never feel happy",
                "sweet-talk for gain",
                "exaggerate for success",
                "fear being alone",
                "stuck in routines",
                "careless with belongings",
                "very anxious person",
                "people basically trustworthy",
                "easily distracted",
                "always get raw deal",
                "cheat for advantage",
                "repeated perfection checks",
                "dislike others' company",
                "compelled to continue",
                "unpredictable emotions",
                "see nonexistent things",
                "things done certain way",
                "expect the worst",
                "try telling truth",
                "mind moving objects",
                "short attention span",
                "steer clear romance",
                "uninterested in friendship",
                "say very little",
                "useless as person",
                "prevent abandonment",
                "influence through thoughts",
                "life looks bleak",
                "odd ways of thinking",
                "don't care about harm",
                "controlled by thoughts",
                "live life fully",
                "empty promises",
                "nothing makes me happy",
                "easily irritated",
                "ignore safety risks",
                "forget paying bills",
                "avoid getting close",
                "conning people",
                "everything seems pointless",
                "never take risks",
                "emotional over little things",
                "hurt feelings don't matter",
                "never show emotions",
                "feel miserable",
                "no personal worth",
                "usually hostile",
                "escape responsibilities",
                "odd habits and quirks",
                "like being noticed",
                "fearful and on edge",
                "never want solitude",
                "perfection never finished",
                "rarely feel exploited",
                "expect eventual suicide",
                "achieved more than others",
                "turn on the charm",
                "unpredictable emotional states",
                "avoid dealing with people",
                "don't care about problems",
                "unmoved by emotions",
                "eccentric or strange habits",
                "avoid social events",
                "deserve special treatment",
                "angry at insults",
                "rarely enthusiastic",
                "friends may betray me",
                "crave attention",
                "thoughts removed by others",
                "disconnected from reality",
                "see unusual connections",
                "ignore danger of injury",
                "things in proper places",
                "others less important",
                "hit to assert control",
                "minor distractions derail",
                "enjoy embarrassing authority",
                "skip unwanted appointments",
                "do what others want",
                "prefer solitude to romance",
                "very impulsive",
                "thoughts others find strange",
                "use people for gain",
                "don't feel guilty",
                "don't see point friendliness",
                "weird unexplained experiences",
                "follow through commitments",
                "draw attention to myself",
                "feel guilty often",
                "zone out and lose time",
                "lying comes easily",
                "hate taking chances",
                "nasty and short-tempered",
                "surroundings feel unreal",
                "stretch truth for gain",
                "easy to exploit others",
                "strict way of doing things",
            ],
        )

    @staticmethod
    def longname(req: CamcopsRequest) -> str:
        _ = req.gettext
        return _("Personality Inventory for DSM-5 (PID-5)—Adult")

    @classmethod
    def all_field_names(cls) -> list[str]:
        return strseq(cls.PREFIX, cls.FIRST_Q, cls.LAST_Q)

    @classmethod
    def all_questions(cls) -> Iterable[int]:
        return range(cls.FIRST_Q, cls.LAST_Q + 1)

    def is_complete(self) -> bool:
        # noinspection PyUnresolvedReferences
        if self.any_fields_none(self.all_field_names()):
            return False

        return True

    def get_clinical_text(self, req: CamcopsRequest) -> list[CtvInfo]:
        if not self.is_complete():
            return CTV_INCOMPLETE
        return []

    def get_summaries(self, req: CamcopsRequest) -> list[SummaryElement]:
        trait_facet_summaries = []

        for name in self.TRAIT_FACETS.keys():
            max_score = self.MAX_Q_SCORE * self.max_trait_facet_score(name)
            label = name.title()

            comment = f"{label} score (/{max_score})"

            facet_score, _ = self.trait_facet_score(name)

            trait_facet_summaries.append(
                SummaryElement(
                    name=name,
                    coltype=Integer(),
                    value=facet_score,
                    comment=comment,
                )
            )

        return self.standard_task_summary_fields() + trait_facet_summaries

    def trait_facet_score(self, name: str) -> tuple[int, float]:
        score = self.questions_score(self.TRAIT_FACETS[name])
        if score is None:
            return None, None

        average = score / len(self.TRAIT_FACETS[name])

        return score, average

    def prorated_trait_facet_score(self, name: str) -> float | None:
        questions = self.TRAIT_FACETS[name]

        answered_questions = [
            q for q in questions if self.is_field_not_none(f"q{q}")
        ]

        partial_raw_score = self.questions_score(answered_questions)
        if partial_raw_score is None:
            return None

        return (partial_raw_score * len(questions)) / len(answered_questions)

    @classmethod
    def max_trait_facet_score(cls, name: str) -> int:
        return cls.MAX_Q_SCORE * len(cls.TRAIT_FACETS[name])

    def trait_domain_score(self, domain_code: str) -> tuple[float, float]:
        score = 0.0
        trait_facets = self.TRAIT_DOMAINS[domain_code]

        for facet_code in trait_facets:
            facet_score, average = self.trait_facet_score(facet_code)
            if facet_score is None:
                return None, None

            score += average

        return score, score / len(trait_facets)

    def max_trait_domain_score(self, name: str) -> int:
        return self.MAX_Q_SCORE * len(self.TRAIT_DOMAINS[name])

    def questions_score(self, q_nums: Iterable[int]) -> int | None:
        if not q_nums:
            return None

        total = 0

        for q_num in q_nums:
            score = self.question_score(q_num)
            if score is None:
                return None

            total += score

        return total

    def question_score(self, q_num: int) -> int | None:
        q_field = self.PREFIX + str(q_num)
        a = getattr(self, q_field)
        if a is None:
            return None

        if q_num in self.REVERSE_SCORING_QUESTIONS:
            # 0 to 3 is translated to 3 - 0
            return self.MAX_Q_SCORE - a

        return a

    def get_task_html(self, req: CamcopsRequest) -> str:
        _ = req.gettext

        rows = self.get_task_html_rows(req)

        trait_facet_scores = [
            tr(
                th(self.wxstring(req, "personality_trait_facet")),
                th(self.wxstring(req, "pid5_items")),
                th(self.wxstring(req, "total_facet_score")),
                th(self.wxstring(req, "prorated_raw_facet_score")),
                th(self.wxstring(req, "average_facet_score")),
                literal=True,
            )
        ]

        for facet_code, questions in self.TRAIT_FACETS.items():
            max_score = self.max_trait_facet_score(facet_code)
            trait_facet_link = span_id(
                facet_code, self.wxstring(req, f"trait_{facet_code}")
            )

            question_links = []

            for question in questions:
                reverse = (
                    "R" if question in self.REVERSE_SCORING_QUESTIONS else ""
                )

                question_links.append(
                    a_href(f"#q{question}", f"{question}{reverse}")
                )

            trait_facet_score, average_trait_facet_score = (
                self.trait_facet_score(facet_code)
            )
            formatted_average = None
            if average_trait_facet_score is not None:
                formatted_average = f"{average_trait_facet_score:.2f}"

            prorated_raw_facet_score = self.prorated_trait_facet_score(
                facet_code
            )
            formatted_prorated_raw_facet_score = None
            if prorated_raw_facet_score is not None:
                formatted_prorated_raw_facet_score = (
                    f"{prorated_raw_facet_score:.2f}"
                )

            trait_facet_scores.append(
                tr(
                    trait_facet_link,
                    to_csv(question_links),
                    answer(trait_facet_score) + f" / {max_score}",
                    answer(formatted_prorated_raw_facet_score),
                    answer(formatted_average) + f" / {self.MAX_Q_SCORE}",
                )
            )

        trait_domain_scores = [
            tr(
                th(self.wxstring(req, "personality_trait_domain")),
                th(self.wxstring(req, "pid5_facet_scales contributing")),
                th(self.wxstring(req, "total_of_average_facet_scores")),
                th(self.wxstring(req, "overall_average_of_facet_scores")),
                literal=True,
            )
        ]

        for domain_code, facet_codes in self.TRAIT_DOMAINS.items():
            max_score = self.max_trait_domain_score(domain_code)
            trait_domain_score, average_trait_domain_score = (
                self.trait_domain_score(domain_code)
            )

            facet_links = [
                a_href(f"#{f}", self.wxstring(req, f"trait_{f}"))
                for f in facet_codes
            ]

            formatted_score = formatted_average = None
            if trait_domain_score is not None:
                formatted_score = f"{trait_domain_score:.2f}"

            if average_trait_domain_score is not None:
                formatted_average = f"{average_trait_domain_score:.2f}"

            trait_domain_scores.append(
                tr(
                    self.wxstring(req, f"domain_{domain_code}"),
                    to_csv(facet_links),
                    answer(formatted_score) + f" / {max_score}",
                    answer(formatted_average) + f" / {self.MAX_Q_SCORE}",
                )
            )

        html = """
            <div class="{CssClass.SUMMARY}">
                <table class="{CssClass.SUMMARY}">
                    {tr_is_complete}
                </table>
                <table class="{CssClass.SUMMARY}">
                    {trait_domain_scores}
                </table>
                <table class="{CssClass.SUMMARY}">
                    {trait_facet_scores}
                </table>
            </div>
            <table class="{CssClass.TASKDETAIL}">
                {rows}
            </table>
        """.format(
            CssClass=CssClass,
            tr_is_complete=self.get_is_complete_tr(req),
            rows=rows,
            trait_facet_scores="".join(trait_facet_scores),
            trait_domain_scores="".join(trait_domain_scores),
        )
        return html

    def get_task_html_rows(self, req: CamcopsRequest) -> str:
        _ = req.gettext
        css_col_prefix = self.__tablename__
        statement = _("Statement")
        answer = _("Answer")
        score_text = _("Score")
        colgroups = f"""
                <colgroup>
                    <col class="{css_col_prefix}-statement-col" />
                    <col class="{css_col_prefix}-answer-col" />
                    <col class="{css_col_prefix}-score-col" />
                </colgroup>
        """

        header = tr(
            colgroups, th(statement), th(answer), th(score_text), literal=True
        )

        return header + self.get_task_html_rows_for_range(
            req, self.FIRST_Q, self.LAST_Q
        )

    def get_task_html_rows_for_range(
        self, req: CamcopsRequest, first_q: int, last_q: int
    ) -> str:
        rows = ""
        for q_num in range(first_q, last_q + 1):
            reverse = "R" if q_num in self.REVERSE_SCORING_QUESTIONS else ""

            field = self.PREFIX + str(q_num)
            anchor = span_id(f"q{q_num}", f"{q_num}.")
            question_cell = f"{anchor} {self.xstring(req, field)}"
            score = self.question_score(q_num)

            rows += tr(
                question_cell,
                answer(self.get_answer_cell(req, q_num)),
                f"{score}{reverse}",
            )

        return rows

    def get_answer_cell(self, req: CamcopsRequest, q_num: int) -> str | None:
        q_field = self.PREFIX + str(q_num)

        response = getattr(self, q_field)
        if response is None:
            return response

        return self.wxstring(req, f"option_{response}")

    def get_fhir_questionnaire(
        self, req: CamcopsRequest
    ) -> list[FHIRAnsweredQuestion]:
        items: list[FHIRAnsweredQuestion] = []
        options: dict[int, str] = {}
        for index in range(
            self.VERY_FALSE_OR_OFTEN_FALSE, self.VERY_TRUE_OR_OFTEN_TRUE + 1
        ):
            options[index] = self.wxstring(req, f"option_{index}")
        for q_field in self.ALL_FIELD_NAMES:
            items.append(
                FHIRAnsweredQuestion(
                    qname=q_field,
                    qtext=self.xstring(req, q_field),
                    qtype=FHIRQuestionType.CHOICE,
                    answer_type=FHIRAnswerType.INTEGER,
                    answer=getattr(self, q_field),
                    answer_options=options,
                )
            )
        return items
