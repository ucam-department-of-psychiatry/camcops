"""
camcops_server/alembic/versions/0092_pid5.py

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

DATABASE REVISION SCRIPT

pid5

Revision ID: 0092
Revises: 0091
Creation date: 2026-12-15 09:35:02.357767

"""

# =============================================================================
# Imports
# =============================================================================

from alembic import op
import sqlalchemy as sa

from camcops_server.cc_modules.cc_sqla_coltypes import (
    PendulumDateTimeAsIsoTextColType,
    SemanticVersionColType,
)

# =============================================================================
# Revision identifiers, used by Alembic.
# =============================================================================

revision = "0092"
down_revision = "0091"
branch_labels = None
depends_on = None


# =============================================================================
# The upgrade/downgrade steps
# =============================================================================


# noinspection PyPep8,PyTypeChecker
def upgrade() -> None:
    op.create_table(
        "pid5",
        sa.Column(
            "q1",
            sa.Integer(),
            nullable=True,
            comment="q1 - don't get pleasure",
        ),
        sa.Column(
            "q2",
            sa.Integer(),
            nullable=True,
            comment="q2 - people out to get me",
        ),
        sa.Column(
            "q3",
            sa.Integer(),
            nullable=True,
            comment="q3 - reckless behaviour",
        ),
        sa.Column(
            "q4",
            sa.Integer(),
            nullable=True,
            comment="q4 - act on impulse",
        ),
        sa.Column(
            "q5", sa.Integer(), nullable=True, comment="q5 - unusual ideas"
        ),
        sa.Column(
            "q6",
            sa.Integer(),
            nullable=True,
            comment="q6 - lose track conversations",
        ),
        sa.Column(
            "q7",
            sa.Integer(),
            nullable=True,
            comment="q7 - avoid risky situations",
        ),
        sa.Column("q8", sa.Integer(), nullable=True, comment="q8 - cold fish"),
        sa.Column(
            "q9",
            sa.Integer(),
            nullable=True,
            comment="q9 - change for others",
        ),
        sa.Column(
            "q10",
            sa.Integer(),
            nullable=True,
            comment="q10 - avoid getting close",
        ),
        sa.Column(
            "q11",
            sa.Integer(),
            nullable=True,
            comment="q11 - physical fights",
        ),
        sa.Column(
            "q12",
            sa.Integer(),
            nullable=True,
            comment="q12 - dread being alone",
        ),
        sa.Column(
            "q13",
            sa.Integer(),
            nullable=True,
            comment="q13 - rude and unfriendly",
        ),
        sa.Column(
            "q14",
            sa.Integer(),
            nullable=True,
            comment="q14 - seek people's attention",
        ),
        sa.Column(
            "q15",
            sa.Integer(),
            nullable=True,
            comment="q15 - do what others think",
        ),
        sa.Column(
            "q16",
            sa.Integer(),
            nullable=True,
            comment="q16 - impulsive without thinking",
        ),
        sa.Column(
            "q17",
            sa.Integer(),
            nullable=True,
            comment="q17 - rash decisions",
        ),
        sa.Column(
            "q18",
            sa.Integer(),
            nullable=True,
            comment="q18 - unexplained mood changes",
        ),
        sa.Column(
            "q19",
            sa.Integer(),
            nullable=True,
            comment="q19 - don't care about suffering",
        ),
        sa.Column(
            "q20",
            sa.Integer(),
            nullable=True,
            comment="q20 - keep to myself",
        ),
        sa.Column(
            "q21",
            sa.Integer(),
            nullable=True,
            comment="q21 - say strange things",
        ),
        sa.Column(
            "q22",
            sa.Integer(),
            nullable=True,
            comment="q22 - spur of moment",
        ),
        sa.Column(
            "q23",
            sa.Integer(),
            nullable=True,
            comment="q23 - nothing interests me",
        ),
        sa.Column(
            "q24",
            sa.Integer(),
            nullable=True,
            comment="q24 - weird behaviour",
        ),
        sa.Column(
            "q25",
            sa.Integer(),
            nullable=True,
            comment="q25 - strange thinking",
        ),
        sa.Column(
            "q26",
            sa.Integer(),
            nullable=True,
            comment="q26 - never enjoy life",
        ),
        sa.Column(
            "q27",
            sa.Integer(),
            nullable=True,
            comment="q27 - nothing really matters",
        ),
        sa.Column(
            "q28",
            sa.Integer(),
            nullable=True,
            comment="q28 - snap at people",
        ),
        sa.Column(
            "q29",
            sa.Integer(),
            nullable=True,
            comment="q29 - can't concentrate",
        ),
        sa.Column(
            "q30",
            sa.Integer(),
            nullable=True,
            comment="q30 - energetic person",
        ),
        sa.Column(
            "q31",
            sa.Integer(),
            nullable=True,
            comment="q31 - irresponsible",
        ),
        sa.Column(
            "q32", sa.Integer(), nullable=True, comment="q32 - can be mean"
        ),
        sa.Column(
            "q33",
            sa.Integer(),
            nullable=True,
            comment="q33 - odd thought patterns",
        ),
        sa.Column(
            "q34",
            sa.Integer(),
            nullable=True,
            comment="q34 - things exactly in place",
        ),
        sa.Column(
            "q35",
            sa.Integer(),
            nullable=True,
            comment="q35 - avoid risky activities",
        ),
        sa.Column(
            "q36",
            sa.Integer(),
            nullable=True,
            comment="q36 - dreams versus reality",
        ),
        sa.Column(
            "q37",
            sa.Integer(),
            nullable=True,
            comment="q37 - body feels unreal",
        ),
        sa.Column(
            "q38",
            sa.Integer(),
            nullable=True,
            comment="q38 - easily angered",
        ),
        sa.Column(
            "q39",
            sa.Integer(),
            nullable=True,
            comment="q39 - no limits risks",
        ),
        sa.Column(
            "q40",
            sa.Integer(),
            nullable=True,
            comment="q40 - more important than others",
        ),
        sa.Column(
            "q41",
            sa.Integer(),
            nullable=True,
            comment="q41 - make up stories",
        ),
        sa.Column(
            "q42",
            sa.Integer(),
            nullable=True,
            comment="q42 - forget my actions",
        ),
        sa.Column(
            "q43",
            sa.Integer(),
            nullable=True,
            comment="q43 - need admiration",
        ),
        sa.Column(
            "q44",
            sa.Integer(),
            nullable=True,
            comment="q44 - objects look different",
        ),
        sa.Column(
            "q45",
            sa.Integer(),
            nullable=True,
            comment="q45 - short emotional reactions",
        ),
        sa.Column(
            "q46",
            sa.Integer(),
            nullable=True,
            comment="q46 - can't stop activities",
        ),
        sa.Column(
            "q47",
            sa.Integer(),
            nullable=True,
            comment="q47 - poor forward planning",
        ),
        sa.Column(
            "q48",
            sa.Integer(),
            nullable=True,
            comment="q48 - do risky things",
        ),
        sa.Column(
            "q49",
            sa.Integer(),
            nullable=True,
            comment="q49 - focus on details",
        ),
        sa.Column(
            "q50",
            sa.Integer(),
            nullable=True,
            comment="q50 - worry about loneliness",
        ),
        sa.Column(
            "q51",
            sa.Integer(),
            nullable=True,
            comment="q51 - perfection misses opportunities",
        ),
        sa.Column(
            "q52",
            sa.Integer(),
            nullable=True,
            comment="q52 - thoughts don't make sense",
        ),
        sa.Column(
            "q53",
            sa.Integer(),
            nullable=True,
            comment="q53 - make up things",
        ),
        sa.Column(
            "q54",
            sa.Integer(),
            nullable=True,
            comment="q54 - unbothered by injuries",
        ),
        sa.Column(
            "q55",
            sa.Integer(),
            nullable=True,
            comment="q55 - people find me weird",
        ),
        sa.Column(
            "q56",
            sa.Integer(),
            nullable=True,
            comment="q56 - flattery for gain",
        ),
        sa.Column(
            "q57",
            sa.Integer(),
            nullable=True,
            comment="q57 - prefer bad relationships",
        ),
        sa.Column(
            "q58",
            sa.Integer(),
            nullable=True,
            comment="q58 - think before acting",
        ),
        sa.Column(
            "q59",
            sa.Integer(),
            nullable=True,
            comment="q59 - vivid dreamlike images",
        ),
        sa.Column(
            "q60",
            sa.Integer(),
            nullable=True,
            comment="q60 - repeat ineffective approaches",
        ),
        sa.Column(
            "q61",
            sa.Integer(),
            nullable=True,
            comment="q61 - dissatisfied with myself",
        ),
        sa.Column(
            "q62",
            sa.Integer(),
            nullable=True,
            comment="q62 - strong emotional reactions",
        ),
        sa.Column(
            "q63",
            sa.Integer(),
            nullable=True,
            comment="q63 - follow others' instructions",
        ),
        sa.Column(
            "q64",
            sa.Integer(),
            nullable=True,
            comment="q64 - can't stand solitude",
        ),
        sa.Column(
            "q65",
            sa.Integer(),
            nullable=True,
            comment="q65 - outstanding qualities",
        ),
        sa.Column(
            "q66",
            sa.Integer(),
            nullable=True,
            comment="q66 - hopeless future",
        ),
        sa.Column(
            "q67",
            sa.Integer(),
            nullable=True,
            comment="q67 - enjoy taking risks",
        ),
        sa.Column(
            "q68",
            sa.Integer(),
            nullable=True,
            comment="q68 - attention prevents goals",
        ),
        sa.Column(
            "q69",
            sa.Integer(),
            nullable=True,
            comment="q69 - ignore potential risks",
        ),
        sa.Column(
            "q70",
            sa.Integer(),
            nullable=True,
            comment="q70 - odd or unusual",
        ),
        sa.Column(
            "q71",
            sa.Integer(),
            nullable=True,
            comment="q71 - strange unpredictable thoughts",
        ),
        sa.Column(
            "q72",
            sa.Integer(),
            nullable=True,
            comment="q72 - ignore others' feelings",
        ),
        sa.Column(
            "q73",
            sa.Integer(),
            nullable=True,
            comment="q73 - step on toes",
        ),
        sa.Column(
            "q74",
            sa.Integer(),
            nullable=True,
            comment="q74 - love getting attention",
        ),
        sa.Column(
            "q75",
            sa.Integer(),
            nullable=True,
            comment="q75 - avoid group activities",
        ),
        sa.Column(
            "q76",
            sa.Integer(),
            nullable=True,
            comment="q76 - sneaky for gain",
        ),
        sa.Column(
            "q77",
            sa.Integer(),
            nullable=True,
            comment="q77 - familiar objects seem new",
        ),
        sa.Column(
            "q78",
            sa.Integer(),
            nullable=True,
            comment="q78 - difficulty switching activities",
        ),
        sa.Column(
            "q79",
            sa.Integer(),
            nullable=True,
            comment="q79 - worry about disasters",
        ),
        sa.Column(
            "q80",
            sa.Integer(),
            nullable=True,
            comment="q80 - can't change approach",
        ),
        sa.Column(
            "q81",
            sa.Integer(),
            nullable=True,
            comment="q81 - better off dead",
        ),
        sa.Column(
            "q82",
            sa.Integer(),
            nullable=True,
            comment="q82 - keep my distance",
        ),
        sa.Column(
            "q83",
            sa.Integer(),
            nullable=True,
            comment="q83 - can't control thoughts",
        ),
        sa.Column(
            "q84",
            sa.Integer(),
            nullable=True,
            comment="q84 - don't get emotional",
        ),
        sa.Column(
            "q85",
            sa.Integer(),
            nullable=True,
            comment="q85 - resent being told",
        ),
        sa.Column(
            "q86",
            sa.Integer(),
            nullable=True,
            comment="q86 - ashamed of failures",
        ),
        sa.Column(
            "q87",
            sa.Integer(),
            nullable=True,
            comment="q87 - avoid all danger",
        ),
        sa.Column(
            "q88",
            sa.Integer(),
            nullable=True,
            comment="q88 - difficulty pursuing goals",
        ),
        sa.Column(
            "q89",
            sa.Integer(),
            nullable=True,
            comment="q89 - avoid romance",
        ),
        sa.Column(
            "q90",
            sa.Integer(),
            nullable=True,
            comment="q90 - never harm others",
        ),
        sa.Column(
            "q91",
            sa.Integer(),
            nullable=True,
            comment="q91 - don't show emotions",
        ),
        sa.Column(
            "q92",
            sa.Integer(),
            nullable=True,
            comment="q92 - short temper",
        ),
        sa.Column(
            "q93",
            sa.Integer(),
            nullable=True,
            comment="q93 - worry about past mistakes",
        ),
        sa.Column(
            "q94",
            sa.Integer(),
            nullable=True,
            comment="q94 - unusual mental abilities",
        ),
        sa.Column(
            "q95",
            sa.Integer(),
            nullable=True,
            comment="q95 - nervous about future",
        ),
        sa.Column(
            "q96",
            sa.Integer(),
            nullable=True,
            comment="q96 - rarely worry",
        ),
        sa.Column(
            "q97",
            sa.Integer(),
            nullable=True,
            comment="q97 - enjoy being in love",
        ),
        sa.Column(
            "q98",
            sa.Integer(),
            nullable=True,
            comment="q98 - prefer playing safe",
        ),
        sa.Column(
            "q99",
            sa.Integer(),
            nullable=True,
            comment="q99 - hear unheard things",
        ),
        sa.Column(
            "q100",
            sa.Integer(),
            nullable=True,
            comment="q100 - fixated on things",
        ),
        sa.Column(
            "q101",
            sa.Integer(),
            nullable=True,
            comment="q101 - hard to read emotions",
        ),
        sa.Column(
            "q102",
            sa.Integer(),
            nullable=True,
            comment="q102 - highly emotional person",
        ),
        sa.Column(
            "q103",
            sa.Integer(),
            nullable=True,
            comment="q103 - others take advantage",
        ),
        sa.Column(
            "q104",
            sa.Integer(),
            nullable=True,
            comment="q104 - feel like failure",
        ),
        sa.Column(
            "q105",
            sa.Integer(),
            nullable=True,
            comment="q105 - absolute perfection required",
        ),
        sa.Column(
            "q106",
            sa.Integer(),
            nullable=True,
            comment="q106 - sense someone's presence",
        ),
        sa.Column(
            "q107",
            sa.Integer(),
            nullable=True,
            comment="q107 - make people comply",
        ),
        sa.Column(
            "q108",
            sa.Integer(),
            nullable=True,
            comment="q108 - break off relationships",
        ),
        sa.Column(
            "q109",
            sa.Integer(),
            nullable=True,
            comment="q109 - always worrying",
        ),
        sa.Column(
            "q110",
            sa.Integer(),
            nullable=True,
            comment="q110 - worry about everything",
        ),
        sa.Column(
            "q111",
            sa.Integer(),
            nullable=True,
            comment="q111 - stand out in crowds",
        ),
        sa.Column(
            "q112",
            sa.Integer(),
            nullable=True,
            comment="q112 - accept some risk",
        ),
        sa.Column(
            "q113",
            sa.Integer(),
            nullable=True,
            comment="q113 - bold attention grabbing",
        ),
        sa.Column(
            "q114",
            sa.Integer(),
            nullable=True,
            comment="q114 - better than everyone",
        ),
        sa.Column(
            "q115",
            sa.Integer(),
            nullable=True,
            comment="q115 - everything neatly arranged",
        ),
        sa.Column(
            "q116",
            sa.Integer(),
            nullable=True,
            comment="q116 - get revenge",
        ),
        sa.Column(
            "q117",
            sa.Integer(),
            nullable=True,
            comment="q117 - guard against deception",
        ),
        sa.Column(
            "q118",
            sa.Integer(),
            nullable=True,
            comment="q118 - trouble focusing mind",
        ),
        sa.Column(
            "q119",
            sa.Integer(),
            nullable=True,
            comment="q119 - talk about suicide",
        ),
        sa.Column(
            "q120",
            sa.Integer(),
            nullable=True,
            comment="q120 - uninterested in sex",
        ),
        sa.Column(
            "q121",
            sa.Integer(),
            nullable=True,
            comment="q121 - get stuck on things",
        ),
        sa.Column(
            "q122",
            sa.Integer(),
            nullable=True,
            comment="q122 - emotional overreactions",
        ),
        sa.Column(
            "q123",
            sa.Integer(),
            nullable=True,
            comment="q123 - insist on perfection",
        ),
        sa.Column(
            "q124",
            sa.Integer(),
            nullable=True,
            comment="q124 - never feel happy",
        ),
        sa.Column(
            "q125",
            sa.Integer(),
            nullable=True,
            comment="q125 - sweet-talk for gain",
        ),
        sa.Column(
            "q126",
            sa.Integer(),
            nullable=True,
            comment="q126 - exaggerate for success",
        ),
        sa.Column(
            "q127",
            sa.Integer(),
            nullable=True,
            comment="q127 - fear being alone",
        ),
        sa.Column(
            "q128",
            sa.Integer(),
            nullable=True,
            comment="q128 - stuck in routines",
        ),
        sa.Column(
            "q129",
            sa.Integer(),
            nullable=True,
            comment="q129 - careless with belongings",
        ),
        sa.Column(
            "q130",
            sa.Integer(),
            nullable=True,
            comment="q130 - very anxious person",
        ),
        sa.Column(
            "q131",
            sa.Integer(),
            nullable=True,
            comment="q131 - people basically trustworthy",
        ),
        sa.Column(
            "q132",
            sa.Integer(),
            nullable=True,
            comment="q132 - easily distracted",
        ),
        sa.Column(
            "q133",
            sa.Integer(),
            nullable=True,
            comment="q133 - always get raw deal",
        ),
        sa.Column(
            "q134",
            sa.Integer(),
            nullable=True,
            comment="q134 - cheat for advantage",
        ),
        sa.Column(
            "q135",
            sa.Integer(),
            nullable=True,
            comment="q135 - repeated perfection checks",
        ),
        sa.Column(
            "q136",
            sa.Integer(),
            nullable=True,
            comment="q136 - dislike others' company",
        ),
        sa.Column(
            "q137",
            sa.Integer(),
            nullable=True,
            comment="q137 - compelled to continue",
        ),
        sa.Column(
            "q138",
            sa.Integer(),
            nullable=True,
            comment="q138 - unpredictable emotions",
        ),
        sa.Column(
            "q139",
            sa.Integer(),
            nullable=True,
            comment="q139 - see nonexistent things",
        ),
        sa.Column(
            "q140",
            sa.Integer(),
            nullable=True,
            comment="q140 - things done certain way",
        ),
        sa.Column(
            "q141",
            sa.Integer(),
            nullable=True,
            comment="q141 - expect the worst",
        ),
        sa.Column(
            "q142",
            sa.Integer(),
            nullable=True,
            comment="q142 - try telling truth",
        ),
        sa.Column(
            "q143",
            sa.Integer(),
            nullable=True,
            comment="q143 - mind moving objects",
        ),
        sa.Column(
            "q144",
            sa.Integer(),
            nullable=True,
            comment="q144 - short attention span",
        ),
        sa.Column(
            "q145",
            sa.Integer(),
            nullable=True,
            comment="q145 - steer clear romance",
        ),
        sa.Column(
            "q146",
            sa.Integer(),
            nullable=True,
            comment="q146 - uninterested in friendship",
        ),
        sa.Column(
            "q147",
            sa.Integer(),
            nullable=True,
            comment="q147 - say very little",
        ),
        sa.Column(
            "q148",
            sa.Integer(),
            nullable=True,
            comment="q148 - useless as person",
        ),
        sa.Column(
            "q149",
            sa.Integer(),
            nullable=True,
            comment="q149 - prevent abandonment",
        ),
        sa.Column(
            "q150",
            sa.Integer(),
            nullable=True,
            comment="q150 - influence through thoughts",
        ),
        sa.Column(
            "q151",
            sa.Integer(),
            nullable=True,
            comment="q151 - life looks bleak",
        ),
        sa.Column(
            "q152",
            sa.Integer(),
            nullable=True,
            comment="q152 - odd ways of thinking",
        ),
        sa.Column(
            "q153",
            sa.Integer(),
            nullable=True,
            comment="q153 - don't care about harm",
        ),
        sa.Column(
            "q154",
            sa.Integer(),
            nullable=True,
            comment="q154 - controlled by thoughts",
        ),
        sa.Column(
            "q155",
            sa.Integer(),
            nullable=True,
            comment="q155 - live life fully",
        ),
        sa.Column(
            "q156",
            sa.Integer(),
            nullable=True,
            comment="q156 - empty promises",
        ),
        sa.Column(
            "q157",
            sa.Integer(),
            nullable=True,
            comment="q157 - nothing makes me happy",
        ),
        sa.Column(
            "q158",
            sa.Integer(),
            nullable=True,
            comment="q158 - easily irritated",
        ),
        sa.Column(
            "q159",
            sa.Integer(),
            nullable=True,
            comment="q159 - ignore safety risks",
        ),
        sa.Column(
            "q160",
            sa.Integer(),
            nullable=True,
            comment="q160 - forget paying bills",
        ),
        sa.Column(
            "q161",
            sa.Integer(),
            nullable=True,
            comment="q161 - avoid getting close",
        ),
        sa.Column(
            "q162",
            sa.Integer(),
            nullable=True,
            comment="q162 - conning people",
        ),
        sa.Column(
            "q163",
            sa.Integer(),
            nullable=True,
            comment="q163 - everything seems pointless",
        ),
        sa.Column(
            "q164",
            sa.Integer(),
            nullable=True,
            comment="q164 - never take risks",
        ),
        sa.Column(
            "q165",
            sa.Integer(),
            nullable=True,
            comment="q165 - emotional over little things",
        ),
        sa.Column(
            "q166",
            sa.Integer(),
            nullable=True,
            comment="q166 - hurt feelings don't matter",
        ),
        sa.Column(
            "q167",
            sa.Integer(),
            nullable=True,
            comment="q167 - never show emotions",
        ),
        sa.Column(
            "q168",
            sa.Integer(),
            nullable=True,
            comment="q168 - feel miserable",
        ),
        sa.Column(
            "q169",
            sa.Integer(),
            nullable=True,
            comment="q169 - no personal worth",
        ),
        sa.Column(
            "q170",
            sa.Integer(),
            nullable=True,
            comment="q170 - usually hostile",
        ),
        sa.Column(
            "q171",
            sa.Integer(),
            nullable=True,
            comment="q171 - escape responsibilities",
        ),
        sa.Column(
            "q172",
            sa.Integer(),
            nullable=True,
            comment="q172 - odd habits and quirks",
        ),
        sa.Column(
            "q173",
            sa.Integer(),
            nullable=True,
            comment="q173 - like being noticed",
        ),
        sa.Column(
            "q174",
            sa.Integer(),
            nullable=True,
            comment="q174 - fearful and on edge",
        ),
        sa.Column(
            "q175",
            sa.Integer(),
            nullable=True,
            comment="q175 - never want solitude",
        ),
        sa.Column(
            "q176",
            sa.Integer(),
            nullable=True,
            comment="q176 - perfection never finished",
        ),
        sa.Column(
            "q177",
            sa.Integer(),
            nullable=True,
            comment="q177 - rarely feel exploited",
        ),
        sa.Column(
            "q178",
            sa.Integer(),
            nullable=True,
            comment="q178 - expect eventual suicide",
        ),
        sa.Column(
            "q179",
            sa.Integer(),
            nullable=True,
            comment="q179 - achieved more than others",
        ),
        sa.Column(
            "q180",
            sa.Integer(),
            nullable=True,
            comment="q180 - turn on the charm",
        ),
        sa.Column(
            "q181",
            sa.Integer(),
            nullable=True,
            comment="q181 - unpredictable emotional states",
        ),
        sa.Column(
            "q182",
            sa.Integer(),
            nullable=True,
            comment="q182 - avoid dealing with people",
        ),
        sa.Column(
            "q183",
            sa.Integer(),
            nullable=True,
            comment="q183 - don't care about problems",
        ),
        sa.Column(
            "q184",
            sa.Integer(),
            nullable=True,
            comment="q184 - unmoved by emotions",
        ),
        sa.Column(
            "q185",
            sa.Integer(),
            nullable=True,
            comment="q185 - eccentric or strange habits",
        ),
        sa.Column(
            "q186",
            sa.Integer(),
            nullable=True,
            comment="q186 - avoid social events",
        ),
        sa.Column(
            "q187",
            sa.Integer(),
            nullable=True,
            comment="q187 - deserve special treatment",
        ),
        sa.Column(
            "q188",
            sa.Integer(),
            nullable=True,
            comment="q188 - angry at insults",
        ),
        sa.Column(
            "q189",
            sa.Integer(),
            nullable=True,
            comment="q189 - rarely enthusiastic",
        ),
        sa.Column(
            "q190",
            sa.Integer(),
            nullable=True,
            comment="q190 - friends may betray me",
        ),
        sa.Column(
            "q191",
            sa.Integer(),
            nullable=True,
            comment="q191 - crave attention",
        ),
        sa.Column(
            "q192",
            sa.Integer(),
            nullable=True,
            comment="q192 - thoughts removed by others",
        ),
        sa.Column(
            "q193",
            sa.Integer(),
            nullable=True,
            comment="q193 - disconnected from reality",
        ),
        sa.Column(
            "q194",
            sa.Integer(),
            nullable=True,
            comment="q194 - see unusual connections",
        ),
        sa.Column(
            "q195",
            sa.Integer(),
            nullable=True,
            comment="q195 - ignore danger of injury",
        ),
        sa.Column(
            "q196",
            sa.Integer(),
            nullable=True,
            comment="q196 - things in proper places",
        ),
        sa.Column(
            "q197",
            sa.Integer(),
            nullable=True,
            comment="q197 - others less important",
        ),
        sa.Column(
            "q198",
            sa.Integer(),
            nullable=True,
            comment="q198 - hit to assert control",
        ),
        sa.Column(
            "q199",
            sa.Integer(),
            nullable=True,
            comment="q199 - minor distractions derail",
        ),
        sa.Column(
            "q200",
            sa.Integer(),
            nullable=True,
            comment="q200 - enjoy embarrassing authority",
        ),
        sa.Column(
            "q201",
            sa.Integer(),
            nullable=True,
            comment="q201 - skip unwanted appointments",
        ),
        sa.Column(
            "q202",
            sa.Integer(),
            nullable=True,
            comment="q202 - do what others want",
        ),
        sa.Column(
            "q203",
            sa.Integer(),
            nullable=True,
            comment="q203 - prefer solitude to romance",
        ),
        sa.Column(
            "q204",
            sa.Integer(),
            nullable=True,
            comment="q204 - very impulsive",
        ),
        sa.Column(
            "q205",
            sa.Integer(),
            nullable=True,
            comment="q205 - thoughts others find strange",
        ),
        sa.Column(
            "q206",
            sa.Integer(),
            nullable=True,
            comment="q206 - use people for gain",
        ),
        sa.Column(
            "q207",
            sa.Integer(),
            nullable=True,
            comment="q207 - don't feel guilty",
        ),
        sa.Column(
            "q208",
            sa.Integer(),
            nullable=True,
            comment="q208 - don't see point friendliness",
        ),
        sa.Column(
            "q209",
            sa.Integer(),
            nullable=True,
            comment="q209 - weird unexplained experiences",
        ),
        sa.Column(
            "q210",
            sa.Integer(),
            nullable=True,
            comment="q210 - follow through commitments",
        ),
        sa.Column(
            "q211",
            sa.Integer(),
            nullable=True,
            comment="q211 - draw attention to myself",
        ),
        sa.Column(
            "q212",
            sa.Integer(),
            nullable=True,
            comment="q212 - feel guilty often",
        ),
        sa.Column(
            "q213",
            sa.Integer(),
            nullable=True,
            comment="q213 - zone out and lose time",
        ),
        sa.Column(
            "q214",
            sa.Integer(),
            nullable=True,
            comment="q214 - lying comes easily",
        ),
        sa.Column(
            "q215",
            sa.Integer(),
            nullable=True,
            comment="q215 - hate taking chances",
        ),
        sa.Column(
            "q216",
            sa.Integer(),
            nullable=True,
            comment="q216 - nasty and short-tempered",
        ),
        sa.Column(
            "q217",
            sa.Integer(),
            nullable=True,
            comment="q217 - surroundings feel unreal",
        ),
        sa.Column(
            "q218",
            sa.Integer(),
            nullable=True,
            comment="q218 - stretch truth for gain",
        ),
        sa.Column(
            "q219",
            sa.Integer(),
            nullable=True,
            comment="q219 - easy to exploit others",
        ),
        sa.Column(
            "q220",
            sa.Integer(),
            nullable=True,
            comment="q220 - strict way of doing things",
        ),
        sa.Column(
            "patient_id",
            sa.Integer(),
            nullable=False,
            comment="(TASK) Foreign key to patient.id (for this device/era)",
        ),
        sa.Column(
            "when_created",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=False,
            comment=(
                "(TASK) Date/time this task instance was created (ISO 8601)"
            ),
        ),
        sa.Column(
            "when_firstexit",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=True,
            comment=(
                "(TASK) Date/time of the first exit from this task (ISO 8601)"
            ),
        ),
        sa.Column(
            "firstexit_is_finish",
            sa.Boolean(),
            nullable=True,
            comment=(
                "(TASK) Was the first exit from the task because it was "
                "finished (1)?"
            ),
        ),
        sa.Column(
            "firstexit_is_abort",
            sa.Boolean(),
            nullable=True,
            comment=(
                "(TASK) Was the first exit from this task because it was "
                "aborted (1)?"
            ),
        ),
        sa.Column(
            "editing_time_s",
            sa.Float(),
            nullable=True,
            comment="(TASK) Time spent editing (s)",
        ),
        sa.Column(
            "_pk",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
            comment="(SERVER) Primary key (on the server)",
        ),
        sa.Column(
            "_device_id",
            sa.Integer(),
            nullable=False,
            comment="(SERVER) ID of the source tablet device",
        ),
        sa.Column(
            "_era",
            sa.String(length=32),
            nullable=False,
            comment=(
                "(SERVER) 'NOW', or when this row was preserved and removed "
                "from the source device (UTC ISO 8601)"
            ),
        ),
        sa.Column(
            "_current",
            sa.Boolean(),
            nullable=False,
            comment="(SERVER) Is the row current (1) or not (0)?",
        ),
        sa.Column(
            "_when_added_exact",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=True,
            comment="(SERVER) Date/time this row was added (ISO 8601)",
        ),
        sa.Column(
            "_when_added_batch_utc",
            sa.DateTime(),
            nullable=True,
            comment=(
                "(SERVER) Date/time of the upload batch that added this row "
                "(DATETIME in UTC)"
            ),
        ),
        sa.Column(
            "_adding_user_id",
            sa.Integer(),
            nullable=True,
            comment="(SERVER) ID of user that added this row",
        ),
        sa.Column(
            "_when_removed_exact",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=True,
            comment=(
                "(SERVER) Date/time this row was removed, "
                "i.e. made not current (ISO 8601)"
            ),
        ),
        sa.Column(
            "_when_removed_batch_utc",
            sa.DateTime(),
            nullable=True,
            comment=(
                "(SERVER) Date/time of the upload batch that removed this row "
                "(DATETIME in UTC)"
            ),
        ),
        sa.Column(
            "_removing_user_id",
            sa.Integer(),
            nullable=True,
            comment="(SERVER) ID of user that removed this row",
        ),
        sa.Column(
            "_preserving_user_id",
            sa.Integer(),
            nullable=True,
            comment="(SERVER) ID of user that preserved this row",
        ),
        sa.Column(
            "_forcibly_preserved",
            sa.Boolean(),
            nullable=True,
            comment=(
                "(SERVER) Forcibly preserved by superuser (rather than "
                "normally preserved by tablet)?"
            ),
        ),
        sa.Column(
            "_predecessor_pk",
            sa.Integer(),
            nullable=True,
            comment="(SERVER) PK of predecessor record, prior to modification",
        ),
        sa.Column(
            "_successor_pk",
            sa.Integer(),
            nullable=True,
            comment=(
                "(SERVER) PK of successor record  (after modification) or "
                "NULL (whilst live, or after deletion)"
            ),
        ),
        sa.Column(
            "_manually_erased",
            sa.Boolean(),
            nullable=True,
            comment="(SERVER) Record manually erased (content destroyed)?",
        ),
        sa.Column(
            "_manually_erased_at",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=True,
            comment="(SERVER) Date/time of manual erasure (ISO 8601)",
        ),
        sa.Column(
            "_manually_erasing_user_id",
            sa.Integer(),
            nullable=True,
            comment="(SERVER) ID of user that erased this row manually",
        ),
        sa.Column(
            "_camcops_version",
            SemanticVersionColType(length=147),
            nullable=True,
            comment="(SERVER) CamCOPS version number of the uploading device",
        ),
        sa.Column(
            "_addition_pending",
            sa.Boolean(),
            nullable=False,
            comment="(SERVER) Addition pending?",
        ),
        sa.Column(
            "_removal_pending",
            sa.Boolean(),
            nullable=True,
            comment="(SERVER) Removal pending?",
        ),
        sa.Column(
            "_group_id",
            sa.Integer(),
            nullable=False,
            comment="(SERVER) ID of group to which this record belongs",
        ),
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
            comment="(TASK) Primary key (task ID) on the tablet device",
        ),
        sa.Column(
            "when_last_modified",
            PendulumDateTimeAsIsoTextColType(length=32),
            nullable=True,
            comment=(
                "(STANDARD) Date/time this row was last modified on the "
                "source tablet device (ISO 8601)"
            ),
        ),
        sa.Column(
            "_move_off_tablet",
            sa.Boolean(),
            nullable=True,
            comment="(SERVER/TABLET) Record-specific preservation pending?",
        ),
        sa.ForeignKeyConstraint(
            ["_adding_user_id"],
            ["_security_users.id"],
            name=op.f("fk_pid5__adding_user_id"),
        ),
        sa.ForeignKeyConstraint(
            ["_device_id"],
            ["_security_devices.id"],
            name=op.f("fk_pid5__device_id"),
            use_alter=True,
        ),
        sa.ForeignKeyConstraint(
            ["_group_id"],
            ["_security_groups.id"],
            name=op.f("fk_pid5__group_id"),
        ),
        sa.ForeignKeyConstraint(
            ["_manually_erasing_user_id"],
            ["_security_users.id"],
            name=op.f("fk_pid5__manually_erasing_user_id"),
        ),
        sa.ForeignKeyConstraint(
            ["_preserving_user_id"],
            ["_security_users.id"],
            name=op.f("fk_pid5__preserving_user_id"),
        ),
        sa.ForeignKeyConstraint(
            ["_removing_user_id"],
            ["_security_users.id"],
            name=op.f("fk_pid5__removing_user_id"),
        ),
        sa.PrimaryKeyConstraint("_pk", name=op.f("pk_pid5")),
        mysql_charset="utf8mb4 COLLATE utf8mb4_unicode_ci",
        mysql_engine="InnoDB",
        mysql_row_format="DYNAMIC",
    )
    with op.batch_alter_table("pid5", schema=None) as batch_op:
        batch_op.create_index(
            batch_op.f("ix_pid5__current"), ["_current"], unique=False
        )
        batch_op.create_index(
            batch_op.f("ix_pid5__device_id"), ["_device_id"], unique=False
        )
        batch_op.create_index(
            batch_op.f("ix_pid5__era"), ["_era"], unique=False
        )
        batch_op.create_index(
            batch_op.f("ix_pid5__group_id"), ["_group_id"], unique=False
        )
        batch_op.create_index(batch_op.f("ix_pid5__pk"), ["_pk"], unique=False)
        batch_op.create_index(batch_op.f("ix_pid5_id"), ["id"], unique=False)
        batch_op.create_index(
            batch_op.f("ix_pid5_patient_id"), ["patient_id"], unique=False
        )
        batch_op.create_index(
            batch_op.f("ix_pid5_when_last_modified"),
            ["when_last_modified"],
            unique=False,
        )

    with op.batch_alter_table("pid5", schema=None) as batch_op:
        batch_op.create_foreign_key(
            batch_op.f("fk_pid5__device_id"),
            "_security_devices",
            ["_device_id"],
            ["id"],
            use_alter=True,
        )


# noinspection PyPep8,PyTypeChecker
def downgrade() -> None:
    op.drop_table("pid5")
