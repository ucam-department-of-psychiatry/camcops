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

#pragma once
#include <QPointer>

#include "aqfamily.h"
#include "tasklib/task.h"


class CamcopsApp;
class OpenableWidget;
class Questionnaire;
class QuMcqGrid;

void initializeAq(TaskFactory& factory);

class Aq : public AqFamily
{
    Q_OBJECT

public:
    Aq(CamcopsApp& app,
       DatabaseManager& db,
       int load_pk = dbconst::NONEXISTENT_PK,
       QObject* parent = nullptr);
    // ------------------------------------------------------------------------
    // Class overrides
    // ------------------------------------------------------------------------
    virtual QString shortname() const override;
    virtual QString longname() const override;
    virtual QString description() const override;

    // ------------------------------------------------------------------------
    // Instance overrides
    // ------------------------------------------------------------------------
    virtual QStringList summary() const override;
    // ------------------------------------------------------------------------
    // Task-specific calculations
    // ------------------------------------------------------------------------
    QVariant socialSkillScore() const;
    QVariant attentionSwitchingScore() const;
    QVariant attentionToDetailScore() const;
    QVariant communicationScore() const;
    QVariant imaginationScore() const;

public:
    static const QString AQ_TABLENAME;
};
