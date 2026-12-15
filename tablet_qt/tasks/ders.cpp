/*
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
*/

#include "ders.h"

#include "db/databaseobject.h"
#include "lib/convert.h"
#include "lib/stringfunc.h"
#include "maths/mathfunc.h"
#include "questionnairelib/namevaluepair.h"
#include "questionnairelib/questionnaire.h"
#include "questionnairelib/questionnairefunc.h"
#include "questionnairelib/quheading.h"
#include "questionnairelib/qumcqgrid.h"
#include "tasklib/taskfactory.h"
#include "tasklib/taskregistrar.h"
using mathfunc::anyNull;
using mathfunc::sumOrNull;
using stringfunc::strnumlist;
using stringfunc::strseq;

const int FIRST_Q = 1;
const int LAST_Q = 36;
const int FIRST_OPTION = 0;
const int LAST_OPTION = 4;
const int MIN_Q_SCORE = 1;
const int MAX_Q_SCORE = 5;
const int MIN_TOTAL_SCORE = 36;
const int MAX_TOTAL_SCORE = 180;

const QVector<int> REVERSE_SCORING_QUESTIONS = {
    1,
    2,
    6,
    7,
    8,
    10,
    17,
    20,
    22,
    24,
    34,
};

const QVector<int> NONACCEPTANCE_QUESTIONS = {11, 12, 21, 23, 25, 29};
const QVector<int> GOALS_QUESTIONS = {13, 18, 20, 26, 33};
const QVector<int> IMPULSE_QUESTIONS = {3, 14, 19, 24, 27, 32};
const QVector<int> AWARENESS_QUESTIONS = {2, 6, 8, 10, 17, 34};
const QVector<int> STRATEGIES_QUESTIONS = {15, 16, 22, 28, 30, 31, 35, 36};
const QVector<int> CLARITY_QUESTIONS = {1, 4, 5, 7, 9};

const QString Q_PREFIX("q");
const QString Ders::DERS_TABLENAME("ders");

void initializeDers(TaskFactory& factory)
{
    static TaskRegistrar<Ders> registered(factory);
}

Ders::Ders(CamcopsApp& app, DatabaseManager& db, const int load_pk) :
    Task(app, db, DERS_TABLENAME, false, false, false)  // ... anon, clin, resp
{
    addFields(strseq(Q_PREFIX, FIRST_Q, LAST_Q), QMetaType::fromType<int>());

    load(load_pk);  // MUST ALWAYS CALL from derived Task constructor.
}

// ============================================================================
// Class info
// ============================================================================

QString Ders::shortname() const
{
    return "DERS";
}

QString Ders::longname() const
{
    return tr("Difficulties in Emotion Regulation Scale");
}

QString Ders::description() const
{
    return tr(
        "A 36-item, self-report measure developed to assess clinically "
        "relevant difficulties in emotion regulation."
    );
}

QStringList Ders::fieldNames() const
{
    return strseq(Q_PREFIX, FIRST_Q, LAST_Q);
}

// ============================================================================
// Instance info
// ============================================================================


bool Ders::isComplete() const
{
    if (anyNull(values(fieldNames()))) {
        return false;
    }

    return true;
}

QVariant Ders::score() const
{
    QVector<int> all_questions(LAST_Q);
    std::iota(all_questions.begin(), all_questions.end(), FIRST_Q);

    return questionsScore(all_questions);
}

QVariant Ders::nonacceptanceScore() const
{
    return questionsScore(NONACCEPTANCE_QUESTIONS);
}

QVariant Ders::goalsScore() const
{
    return questionsScore(GOALS_QUESTIONS);
}

QVariant Ders::impulseScore() const
{
    return questionsScore(IMPULSE_QUESTIONS);
}

QVariant Ders::awarenessScore() const
{
    return questionsScore(AWARENESS_QUESTIONS);
}

QVariant Ders::strategiesScore() const
{
    return questionsScore(STRATEGIES_QUESTIONS);
}

QVariant Ders::clarityScore() const
{
    return questionsScore(CLARITY_QUESTIONS);
}

QVariant Ders::questionsScore(const QVector<int> qnums) const
{
    int total = 0;
    QVariant v;

    for (int qnum : qnums) {
        v = questionScore(qnum);
        if (v.isNull()) {
            return v;
        }
        total += v.toInt();
    }

    return total;
}

QVariant Ders::questionScore(const int qnum) const
{
    const QString fieldname = Q_PREFIX + QString::number(qnum);
    const QVariant v = value(fieldname);
    if (v.isNull()) {
        return v;
    }
    const int answer = v.toInt();

    if (REVERSE_SCORING_QUESTIONS.contains(qnum)) {
        return MAX_Q_SCORE - answer;
    }

    return MIN_Q_SCORE + answer;
}

QStringList Ders::summary() const
{
    auto rangeScore = [](const QString& description,
                         const QVariant score,
                         const int min,
                         const int max) {
        return QString("%1: <b>%2</b> [%3–%4].")
            .arg(
                description,
                convert::prettyValue(score),
                QString::number(min),
                QString::number(max)
            );
    };

    return QStringList{
        rangeScore(
            xstring("factor_nonacceptance"), nonacceptanceScore(), 6, 30
        ),
        rangeScore(xstring("factor_goals"), goalsScore(), 5, 25),
        rangeScore(xstring("factor_impulse"), impulseScore(), 6, 30),
        rangeScore(xstring("factor_awareness"), awarenessScore(), 6, 30),
        rangeScore(xstring("factor_strategies"), strategiesScore(), 8, 40),
        rangeScore(xstring("factor_clarity"), clarityScore(), 5, 25),
        rangeScore(
            xstring("score"), score(), MIN_TOTAL_SCORE, MAX_TOTAL_SCORE
        ),
    };
}

QStringList Ders::detail() const
{
    QStringList lines = completenessInfo();

    const QString altname = "";
    const QString spacer = " ";
    const QString suffix = "";

    const QStringList fieldnames = fieldNames();

    QSharedPointer<NameValueOptions> options = buildOptions();

    for (int i = 0; i < fieldnames.length(); ++i) {
        const QString& fieldname = fieldnames.at(i);
        lines.append(fieldSummaryNameValueOptions(
            fieldname, *options, altname, spacer, suffix
        ));
    }

    lines.append("");
    lines += summary();

    return lines;
}

OpenableWidget* Ders::editor(const bool read_only)
{
    auto options = buildOptions();

    const int min_width_px = 100;
    const QVector<int> min_option_widths_px = {50, 50, 50, 50, 50};

    auto grid = buildGrid(FIRST_Q, LAST_Q, options);
    grid->setMinimumWidthInPixels(min_width_px, min_option_widths_px);

    QVector<QuElement*> elements{
        grid,
    };

    QuPagePtr page((new QuPage(elements))->setTitle(xstring("title")));

    auto questionnaire = new Questionnaire(m_app, {page});
    questionnaire->setType(QuPage::PageType::Patient);
    questionnaire->setReadOnly(read_only);

    return questionnaire;
}

QSharedPointer<NameValueOptions> Ders::buildOptions() const
{
    QSharedPointer<NameValueOptions> options
        = QSharedPointer<NameValueOptions>(new NameValueOptions());

    for (int i = FIRST_OPTION; i <= LAST_OPTION; ++i) {
        auto name = QString("option_%1").arg(i);

        options->append({xstring(name), i});
    }

    return options;
}

QuMcqGrid* Ders::buildGrid(
    int first_qnum, int last_qnum, QSharedPointer<NameValueOptions> options
)
{
    QVector<QuestionWithOneField> q_field_pairs;

    for (int qnum = first_qnum; qnum <= last_qnum; qnum++) {
        const QString& qnumstr = QString::number(qnum);
        const QString& fieldname = Q_PREFIX + qnumstr;
        const QString& description = qnumstr + ". " + xstring(fieldname);
        // const lvalue references prolong the lifespan of temporary objects;
        // https://pvs-studio.com/en/blog/posts/cpp/1006/

        q_field_pairs.append(
            QuestionWithOneField(description, fieldRef(fieldname))
        );
    }

    auto grid = new QuMcqGrid(q_field_pairs, *options);
    // Repeat options every five lines
    QVector<McqGridSubtitle> subtitles{
        {5, ""},
        {10, ""},
        {15, ""},
        {20, ""},
        {25, ""},
        {30, ""},
        {35, ""},
    };
    grid->setSubtitles(subtitles);

    const int question_width = 4;
    const QVector<int> option_widths = {1, 1, 1, 1, 1};
    grid->setWidth(question_width, option_widths);
    grid->setQuestionsBold(false);

    return grid;
}
