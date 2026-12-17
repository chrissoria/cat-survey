# Changelog

All notable changes to cat-survey will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] - 2026-12-16

### Changed
- **`classify()` now tells the model that no category may apply.** The default
  is `prompt_style="survey"` (new in cat-stack 2.9.0): the 0.4.x prompt plus the
  line `None of the categories may apply.` after the category list. In a test on
  two survey questions with Gemini 2.5 Flash and Qwen 3 (2026-12-14), the line cut
  false positives by 11-17%. Single-label prompts do not carry it.
- **The model is offered an "Other" category by default** when the list has no
  catch-all (`add_other=None`, cat-stack's default; was `"prompt"`). Its column is
  returned only with `add_other=True`. `False` leaves it out of the prompt.
- **Results change.** Expect fewer 1s. Pass `prompt_style="catllm_0.0.97"` to
  keep the 0.4.x prompt and reproduce earlier runs.
- The `cat-stack` dependency floor is raised to `>=2.9.0`.
- Package description and links updated; the homepage is now catllm.com.

## [0.4.0] - 2026-10-20

### Changed
- **`classify()` now sends cat-llm 0.0.97's survey prompt by default**
  (`prompt_style="catllm_0.0.97"`, new in cat-stack 2.7.0):

      A respondent was asked: {survey_question}.
      Categorize this survey response "{response}" into the following categories that apply:
      1. ...
      Provide your work in JSON format where the number belonging to each category is the key and a 1 if the category is present and a 0 if it is not present as key values.

  This is the wording behind the JSSAM survey-coding results, which scored
  higher than the 0.3.x wording in that paper's round-2 comparison. Holding it
  fixed keeps prompt wording constant across studies. A `description`, when
  given, follows the question inside the same sentence.
- **Results change.** 0.3.x sent `Context: A respondent was asked:
  '{survey_question}'..` and `Categorize this text response`. Pass
  `prompt_style="current"` to keep that prompt, or pin `cat-survey<0.4` /
  `cat-stack<2.7` to reproduce earlier runs exactly.
- The `cat-stack` dependency floor is raised to `>=2.7.0`.

### Added
- Unit tests for the prompt style (`tests/test_prompt_style.py`).

## [0.3.0] - 2026-08-04

### Added
- **`collapse_themes` is now re-exported from the shared cat-stack engine**,
  completing the two-stage survey workflow (`explore()` ->
  `collapse_themes()`) without a second import. Its prompts are
  self-contained rather than domain-keyed, so no survey wrapping applies.
- README documents the two-stage workflow (`explore()` -> `collapse_themes()`)
  and lists `collapse_themes()` in the API table.
- **`[agent]` and `[codex-agent]` extras** — install the Claude- and
  ChatGPT-subscription backends (`pip install "cat-survey[agent]"`), mirroring
  cat-stack's extras of the same names.

### Fixed
- `extract()` and `explore()` no longer require `api_key` as a positional
  argument — it defaults to `None`, so the subscription/CLI backends
  (`claude-code`, `claude-agent`, `codex-agent`) and `ollama` work without a
  placeholder key. Mirrors the same fix in the cat-stack engine (2.5.x).

### Changed
- The `cat-stack` dependency floor is raised from `>=1.6.3` to `>=2.5.1`: the
  `collapse_themes` re-export (with `top_n`/`prune`) requires it, and the old
  floor would have made `import catsurvey` fail against a pre-2.4 engine.

## [0.2.3] - 2026-07-03

### Fixed
- **`extract()` no longer triggers a `DeprecationWarning` from cat-stack.**
  The wrapper forwarded the deprecated `survey_question=` parameter to
  `catstack.extract()`; it now passes the canonical `description=` (both
  land in the same resolved description, so behavior is unchanged).
  cat-stack 2.0.0 (stable) is out; the existing `cat-stack>=1.6.3` pin
  resolves to it automatically.

---

## [0.2.1] - 2026-05-16

### Changed
- **`extract()` and `explore()`** now pass `domain="survey"` to `catstack.extract()`
  and `catstack.explore()`, selecting the survey-specific prompt templates (preserving
  the `"respondent"` / `"reason a respondent might give"` language introduced in
  cat-stack v1.0.20). Behavior is unchanged from prior releases; this change is a
  correctness fix ensuring the survey prompt is used even as cat-stack's default moves
  to a domain-neutral template.
- Requires `cat-stack >= 1.0.20`.

---

## [0.2.0] - 2026-05-11

### Changed
- **Canonical import name normalized to `catsurvey`** (no separator), matching
  the rest of the cat-* family. The previous name `cat_survey` continues to
  work as a backward-compatible alias; both forms resolve to the same module
  object. Existing code does not need to change.
- **Source directory** renamed from `src/cat_survey/` to `src/catsurvey/`.
  Alias ships as `src/cat_survey/__init__.py`.
- **Internal imports** of `cat_stack` rewritten to `catstack`. Now requires
  `cat-stack>=1.0.19`.

---

## [0.1.0] - Initial release

- Survey response classification, extraction, exploration, and summarization
  via the cat-stack engine.
