"""
camcops_server/tasks/ders.py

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

**Difficulties in Emotional Regulation Scale (DERS) task.**

"""

from typing import Any, Iterable, Type

from cardinal_pythonlib.stringfunc import strseq
from sqlalchemy.sql.sqltypes import Integer

from camcops_server.cc_modules.cc_constants import CssClass
from camcops_server.cc_modules.cc_ctvinfo import CtvInfo, CTV_INCOMPLETE
from camcops_server.cc_modules.cc_db import add_multiple_columns
from camcops_server.cc_modules.cc_fhir import (
    FHIRAnsweredQuestion,
    FHIRAnswerType,
    FHIRQuestionType,
)
from camcops_server.cc_modules.cc_html import answer, tr
from camcops_server.cc_modules.cc_request import CamcopsRequest
from camcops_server.cc_modules.cc_summaryelement import SummaryElement
from camcops_server.cc_modules.cc_task import Task, TaskHasPatientMixin
from camcops_server.cc_modules.cc_text import SS


def to_csv(values: Iterable[Any]) -> str:
    """
    Create a comma-separated string from iterable.
    """
    return ", ".join(str(v) for v in values)


class Ders(  # type: ignore[misc]
    TaskHasPatientMixin,
    Task,
):
    __tablename__ = "ders"
    shortname = "DERS"

    FIRST_Q = 1
    LAST_Q = 36

    MIN_QUESTION_SCORE = 1
    MAX_QUESTION_SCORE = 5

    MIN_TOTAL_SCORE = MIN_QUESTION_SCORE * LAST_Q
    MAX_TOTAL_SCORE = MAX_QUESTION_SCORE * LAST_Q
    PREFIX = "q"

    REVERSE_SCORING_QUESTIONS = [1, 2, 6, 7, 8, 10, 17, 20, 22, 24, 34]

    # Internal coding (not scoring)
    ALMOST_NEVER = 0
    SOMETIMES = 1
    ABOUT_HALF_THE_TIME = 2
    MOST_OF_THE_TIME = 3
    ALMOST_ALWAYS = 4

    ALL_FIELD_NAMES = strseq(PREFIX, FIRST_Q, LAST_Q)
    ALL_QUESTIONS = range(FIRST_Q, LAST_Q + 1)

    NONACCEPTANCE_QUESTIONS = [11, 12, 21, 23, 25, 29]
    GOALS_QUESTIONS = [13, 18, 20, 26, 33]
    IMPULSE_QUESTIONS = [3, 14, 19, 24, 27, 32]
    AWARENESS_QUESTIONS = [2, 6, 8, 10, 17, 34]
    STRATEGIES_QUESTIONS = [15, 16, 22, 28, 30, 31, 35, 36]
    CLARITY_QUESTIONS = [1, 4, 5, 7, 9]

    @classmethod
    def extend_columns(cls: Type["Ders"], **kwargs: Any) -> None:
        add_multiple_columns(
            cls,
            cls.PREFIX,
            cls.FIRST_Q,
            cls.LAST_Q,
            coltype=Integer,
            minimum=cls.ALMOST_NEVER,
            maximum=cls.ALMOST_ALWAYS,
            comment_fmt=cls.PREFIX + "{n} - {s}",
            comment_strings=[
                # 1-5
                "clear about feelings",
                "pay attention",
                "emotions overwhelming out of control",
                "no idea",
                "difficulty making sense",
                # 6-10
                "attentive",
                "know exactly",
                "care about",
                "confused",
                "acknowledge emotions",
                # 11-15
                "angry with self",
                "embarrased",
                "difficulty working",
                "become out of control",
                "remain long time",
                # 16-20
                "depressed",
                "valid and important",
                "difficulty focusing",
                "feel out of control",
                "get things done",
                # 21-25
                "ashamed",
                "way to feel better",
                "feel weak",
                "remain in control",
                "guilty",
                # 26-30
                "difficulty concentrating",
                "difficulty controlling",
                "nothing to make self better",
                "irritated",
                "feel bad",
                # 31-35
                "wallowing",
                "lose control",
                "difficulty thinking",
                "time to figure" "long time to feel better",
                # 36
                "emotions feel overwhelming",
            ],
        )

    @staticmethod
    def longname(req: CamcopsRequest) -> str:
        _ = req.gettext
        return _("Difficulties in Emotion Regulation Scale")

    def is_complete(self) -> bool:
        # noinspection PyUnresolvedReferences
        if self.any_fields_none(self.ALL_FIELD_NAMES):
            return False

        return True

    def get_clinical_text(self, req: CamcopsRequest) -> list[CtvInfo]:
        if not self.is_complete():
            return CTV_INCOMPLETE
        return [
            CtvInfo(
                content=(
                    f"{req.sstring(SS.TOTAL_SCORE)} "
                    f"{self.score()}/{self.MAX_TOTAL_SCORE}"
                )
            )
        ]

    def get_summaries(self, req: CamcopsRequest) -> list[SummaryElement]:
        # TODO: Sort out these stringd

        return self.standard_task_summary_fields() + [
            SummaryElement(
                name="total",
                coltype=Integer(),
                value=self.score(),
                comment=self.wxstring(req, "Total score (/{})").format(
                    self.MAX_TOTAL_SCORE
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_nonacceptance"),
                coltype=Integer(),
                value=self.nonacceptance_score(),
                comment=self.wxstring(req, "Nonacceptance score (/{})").format(
                    self.max_nonacceptance_score()
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_goals"),
                coltype=Integer(),
                value=self.goals_score(),
                comment=self.wxstring(req, "Goals score (/{})").format(
                    self.max_goals_score()
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_impulse"),
                coltype=Integer(),
                value=self.impulse_score(),
                comment=self.wxstring(req, "Impulse score (/{})").format(
                    self.max_impulse_score()
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_awarenemss"),
                coltype=Integer(),
                value=self.awareness_score(),
                comment=self.wxstring(req, "Awareness score (/{})").format(
                    self.max_awareness_score()
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_strategies"),
                coltype=Integer(),
                value=self.strategies_score(),
                comment=self.wxstring(req, "Strategies score (/{})").format(
                    self.max_strategies_score()
                ),
            ),
            SummaryElement(
                name=self.wxstring(req, "factor_clarity"),
                coltype=Integer(),
                value=self.clarity_score(),
                comment=self.wxstring(req, "Clarity score (/{})").format(
                    self.max_clarity_score()
                ),
            ),
        ]

    @classmethod
    def max_nonacceptance_score(cls) -> int:
        return cls.max_factor_score(cls.NONACCEPTANCE_QUESTIONS)

    @classmethod
    def max_goals_score(cls) -> int:
        return cls.max_factor_score(cls.GOALS_QUESTIONS)

    @classmethod
    def max_impulse_score(cls) -> int:
        return cls.max_factor_score(cls.IMPULSE_QUESTIONS)

    @classmethod
    def max_awareness_score(cls) -> int:
        return cls.max_factor_score(cls.AWARENESS_QUESTIONS)

    @classmethod
    def max_strategies_score(cls) -> int:
        return cls.max_factor_score(cls.STRATEGIES_QUESTIONS)

    @classmethod
    def max_clarity_score(cls) -> int:
        return cls.max_factor_score(cls.CLARITY_QUESTIONS)

    @classmethod
    def max_factor_score(cls, questions: Iterable[int]) -> int:
        return len(questions) * cls.MAX_QUESTION_SCORE

    def score(self) -> int | None:
        return self.questions_score(self.ALL_QUESTIONS)

    def nonacceptance_score(self) -> int | None:
        return self.questions_score(self.NONACCEPTANCE_QUESTIONS)

    def goals_score(self) -> int | None:
        return self.questions_score(self.GOALS_QUESTIONS)

    def impulse_score(self) -> int | None:
        return self.questions_score(self.IMPULSE_QUESTIONS)

    def awareness_score(self) -> int | None:
        return self.questions_score(self.AWARENESS_QUESTIONS)

    def strategies_score(self) -> int | None:
        return self.questions_score(self.STRATEGIES_QUESTIONS)

    def clarity_score(self) -> int | None:
        return self.questions_score(self.CLARITY_QUESTIONS)

    def questions_score(self, q_nums: Iterable[int]) -> int | None:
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

        # 0 to 4 is translated to 5-1 or 1-5
        if q_num in self.REVERSE_SCORING_QUESTIONS:
            return self.MAX_QUESTION_SCORE - a

        return self.MIN_QUESTION_SCORE + a

    def get_task_html(self, req: CamcopsRequest) -> str:
        _ = req.gettext

        rows = self.get_task_html_rows(req)

        html = """
            <div class="{CssClass.SUMMARY}">
                <table class="{CssClass.SUMMARY}">
                    {tr_is_complete}
                    {total_score}
                    {nonacceptance_score}
                    {goals_score}
                    {impulse_score}
                    {awareness_score}
                    {strategies_score}
                    {clarity_score}
                </table>
            </div>
            <table class="{CssClass.TASKDETAIL}">
                {rows}
            </table>
            <div class="{CssClass.FOOTNOTES}">
                {footnote_1}
                {footnote_2}
                {footnote_3}
                {footnote_4}
                {footnote_5}
                {footnote_6}
            </div>
        """.format(
            CssClass=CssClass,
            tr_is_complete=self.get_is_complete_tr(req),
            total_score=tr(
                req.sstring(SS.TOTAL_SCORE),
                answer(self.score()) + f" / {self.MAX_TOTAL_SCORE}",
            ),
            nonacceptance_score=tr(
                self.wxstring(req, "factor_nonacceptance") + " <sup>[1]</sup>",
                answer(self.nonacceptance_score())
                + f" / {self.max_nonacceptance_score()}",
            ),
            goals_score=tr(
                self.wxstring(req, "factor_goals") + " <sup>[2]</sup>",
                answer(self.goals_score()) + f" / {self.max_goals_score()}",
            ),
            impulse_score=tr(
                self.wxstring(req, "factor_impulse") + " <sup>[3]</sup>",
                answer(self.impulse_score())
                + f" / {self.max_impulse_score()}",
            ),
            awareness_score=tr(
                self.wxstring(req, "factor_awareness") + " <sup>[4]</sup>",
                answer(self.awareness_score())
                + f" / {self.max_awareness_score()}",
            ),
            strategies_score=tr(
                self.wxstring(req, "factor_strategies") + " <sup>[5]</sup>",
                answer(self.strategies_score())
                + f" / {self.max_strategies_score()}",
            ),
            clarity_score=tr(
                self.wxstring(req, "factor_clarity") + " <sup>[6]</sup>",
                answer(self.clarity_score())
                + f" / {self.max_clarity_score()}",
            ),
            rows=rows,
            footnote_1=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=1,
                question_range=to_csv(self.NONACCEPTANCE_QUESTIONS),
            ),
            footnote_2=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=2, question_range=to_csv(self.GOALS_QUESTIONS)
            ),
            footnote_3=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=3,
                question_range=to_csv(self.IMPULSE_QUESTIONS),
            ),
            footnote_4=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=4,
                question_range=to_csv(self.AWARENESS_QUESTIONS),
            ),
            footnote_5=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=5,
                question_range=to_csv(self.STRATEGIES_QUESTIONS),
            ),
            footnote_6=_(
                "[{footnote_number}] Questions {question_range}"
            ).format(
                footnote_number=6,
                question_range=to_csv(self.CLARITY_QUESTIONS),
            ),
        )
        return html

    def get_task_html_rows(self, req: CamcopsRequest) -> str:
        _ = req.gettext
        statement = _("Statement")
        answer = _("Answer")
        score_text = _("Score")
        header = f"""
            <tr>
                <colgroup>
                    <col class="aq-statement-col" />
                    <col class="aq-answer-col" />
                    <col class="aq-score-col" />
                </colgroup>
                <th>{statement}</th>
                <th>{answer}</th>
                <th>{score_text}</th>
            </tr>
        """
        return header + self.get_task_html_rows_for_range(
            req, self.FIRST_Q, self.LAST_Q
        )

    def get_task_html_rows_for_range(
        self, req: CamcopsRequest, first_q: int, last_q: int
    ) -> str:
        rows = ""
        for q_num in range(first_q, last_q + 1):
            field = self.PREFIX + str(q_num)
            question_cell = f"{q_num}. {self.xstring(req, field)}"
            score = self.question_score(q_num)

            rows += tr(
                question_cell,
                answer(self.get_answer_cell(req, q_num)),
                score,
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
        for index in range(self.ALMOST_NEVER, self.ALMOST_ALWAYS + 1):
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
