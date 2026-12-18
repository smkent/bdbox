"""bdbox action field type."""

from __future__ import annotations

import operator
from functools import reduce
from typing import TYPE_CHECKING

from bdbox.actions.export import ExportAction
from bdbox.actions.run import RunAction
from bdbox.actions.version import VersionAction
from bdbox.actions.view import ViewAction

if TYPE_CHECKING:
    from typing import TypeAlias

cli_actions = (RunAction, ExportAction, ViewAction, VersionAction)
if TYPE_CHECKING:
    ActionField: TypeAlias = (
        RunAction | ExportAction | ViewAction | VersionAction
    )
else:
    ActionField = reduce(
        operator.or_, (action.cli.field for action in cli_actions)
    )
