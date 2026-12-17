"""cat-survey's classify() defaults to cat-llm 0.0.97's survey prompt plus a
line saying that none of the categories may apply."""

from unittest.mock import patch

import catsurvey


def _call(**kw):
    with patch("catstack.classify") as m:
        catsurvey.classify(["moved in with my wife"], ["Partner"], **kw)
    return m.call_args.kwargs


def test_default_is_survey_with_the_raw_question():
    kw = _call(survey_question="Why did you move?")
    assert kw["prompt_style"] == "survey"
    assert kw["description"] == "Why did you move?"


def test_0_0_97_style_still_gets_the_raw_question():
    kw = _call(survey_question="Why did you move?", prompt_style="catllm_0.0.97")
    assert kw["prompt_style"] == "catllm_0.0.97"
    assert kw["description"] == "Why did you move?"


def test_add_other_default_is_left_to_cat_stack():
    assert _call()["add_other"] is None
    assert _call(add_other=False)["add_other"] is False


def test_description_follows_the_question():
    kw = _call(survey_question="Why did you move?", description="Asked of movers.")
    assert kw["description"] == "Why did you move? Asked of movers"


def test_current_style_keeps_the_0_3_framing():
    kw = _call(survey_question="Why did you move?", prompt_style="current")
    assert kw["prompt_style"] == "current"
    assert kw["description"] == "A respondent was asked: 'Why did you move?'."


def test_rendered_default_prompt():
    from catstack.text_functions_ensemble import build_context_line, build_text_classification_prompt
    kw = _call(survey_question="Why did you move?")
    msgs = build_text_classification_prompt(
        "moved in with my wife", "1. Partner",
        survey_question_context=build_context_line(kw["description"], kw["prompt_style"]),
        prompt_style=kw["prompt_style"])
    assert msgs[-1]["content"] == (
        "A respondent was asked: Why did you move?.\n"
        'Categorize this survey response "moved in with my wife" into the following categories that apply:\n'
        "1. Partner\nNone of the categories may apply.\n\n"
        "Provide your work in JSON format where the number belonging to each category is the key "
        "and a 1 if the category is present and a 0 if it is not present as key values.")
