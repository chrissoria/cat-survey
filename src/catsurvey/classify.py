# SPDX-FileCopyrightText: 2025-present Christopher Soria <chrissoria@berkeley.edu>
#
# SPDX-License-Identifier: GPL-3.0-or-later

import catstack

from ._utils import build_survey_description


def _legacy_description(survey_question, description):
    """The text cat-stack's "survey" and "catllm_0.0.97" styles wrap as
    'A respondent was asked: {text}.' (cat-llm 0.0.97 had no description;
    one given here follows the question)."""
    if survey_question and description:
        return f"{survey_question} {description.rstrip().rstrip('.')}"
    return survey_question or description


def classify(
    input_data,
    categories,
    survey_question="",
    description="",
    add_other=None,
    check_verbosity=True,
    prompt_style="survey",
    **kwargs,
):
    """Classify survey responses into categories using LLMs.

    Thin wrapper around catstack.classify() that injects survey-specific
    prompt framing ("A respondent was asked: ...").

    Parameters
    ----------
    input_data : list[str] or str
        Survey responses to classify (list of text, image dir, or PDF dir).
    categories : list[str]
        Category names for classification.
    survey_question : str
        The survey question that respondents answered.
    description : str
        Additional context about the survey or responses.
    add_other : str or bool
        Whether to add an "Other" category when the list has no catch-all.
        None (default) uses cat-stack's default. See catstack.classify().
    check_verbosity : bool
        Whether to check category verbosity. Default True.
    prompt_style : str
        Wording of the classification prompt. Default "survey"::

            A respondent was asked: {survey_question}.
            Categorize this survey response "{response}" into the following categories that apply:
            1. ...
            None of the categories may apply.
            Provide your work in JSON format where the number belonging to each
            category is the key and a 1 if the category is present and a 0 if
            it is not present as key values.

        With multi_label=False the "None of the categories" line is left out.

        "catllm_0.0.97" is the same prompt without that line: the survey
        template of cat-llm 0.0.97, and the default of cat-survey 0.4.x. Use
        it to reproduce earlier runs.

        "current" gives cat-stack's template ('Context: A respondent was
        asked: '...'.' and 'Categorize this text response'), the default of
        cat-survey 0.3.x.
    **kwargs
        All other arguments are passed through to catstack.classify().

    Returns
    -------
    pd.DataFrame
        Classification results.
    """
    if prompt_style in ("survey", "catllm_0.0.97"):
        desc = _legacy_description(survey_question, description)
    else:
        desc = build_survey_description(survey_question, description)
    return catstack.classify(
        input_data,
        categories,
        description=desc,
        add_other=add_other,
        check_verbosity=check_verbosity,
        prompt_style=prompt_style,
        **kwargs,
    )
