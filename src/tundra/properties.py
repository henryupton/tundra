"""
Object properties tundra sets with ALTER <object> SET, compared with what Snowflake reports.

A property tundra can read back from a listing is sent only when the live value differs, so
an object the spec already describes plans as skipped. One it can't read back, or an object
missing from the listing, is always sent: a property is skipped only when Snowflake reports
the value the spec asks for.
"""

from dataclasses import dataclass
from typing import Any, List, Mapping, Optional, Sequence


@dataclass(frozen=True)
class Property:
    """
    clause: the SET clause, e.g. DISABLED = FALSE
    key: the live property it's compared with, or None when no listing reports it
    value: the value the clause sets, in the form the live property is read in
    """

    clause: str
    key: Optional[str] = None
    value: Any = None


def changed_properties(
    wanted: Sequence[Property], live: Optional[Mapping[str, Any]]
) -> List[Property]:
    """The properties in `wanted` whose live value isn't known to match."""
    if live is None:
        return list(wanted)
    return [
        prop
        for prop in wanted
        if prop.key is None or prop.key not in live or live[prop.key] != prop.value
    ]
