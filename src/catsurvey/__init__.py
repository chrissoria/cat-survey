# SPDX-FileCopyrightText: 2025-present Christopher Soria <chrissoria@berkeley.edu>
#
# SPDX-License-Identifier: GPL-3.0-or-later

from .__about__ import __version__
from .classify import classify
from .extract import extract
from .explore import explore
from .summarize import summarize

# Semantic consolidation for explore() output, re-exported from the shared
# cat-stack engine so the survey workflow (explore -> collapse_themes) is
# complete without a second import. Its prompts are self-contained (not
# domain-keyed), so no survey wrapping is needed.
from catstack import collapse_themes

__all__ = [
    "classify",
    "extract",
    "explore",
    "summarize",
    "collapse_themes",
]
