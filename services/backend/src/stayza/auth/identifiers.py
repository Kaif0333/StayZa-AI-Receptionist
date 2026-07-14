from __future__ import annotations

import re
import unicodedata

from email_validator import EmailNotValidError, validate_email

_PHONE_SEPARATORS = str.maketrans("", "", " .()-")
_E164_PATTERN = re.compile(r"^\+[1-9][0-9]{7,14}$")


class IdentifierError(ValueError):
    """Raised when a public account identifier cannot be safely canonicalized."""


def _normalized_text(value: str) -> str:
    normalized = unicodedata.normalize("NFKC", value).strip()
    if not normalized or any(unicodedata.category(character) == "Cc" for character in normalized):
        raise IdentifierError("Identifier contains unsupported characters")
    return normalized


def canonicalize_email(value: str) -> str:
    normalized = _normalized_text(value)
    try:
        validated = validate_email(
            normalized,
            check_deliverability=False,
            allow_smtputf8=False,
            allow_display_name=False,
        )
    except EmailNotValidError as error:
        raise IdentifierError("Enter a valid email address") from error
    canonical = validated.normalized.casefold()
    if len(canonical) > 254:
        raise IdentifierError("Enter a valid email address")
    return canonical


def canonicalize_phone(value: str) -> str:
    normalized = _normalized_text(value)
    compact = normalized.translate(_PHONE_SEPARATORS)
    if compact.startswith("00"):
        compact = f"+{compact[2:]}"
    elif compact.startswith("0") and len(compact) == 11 and compact[1:].isdigit():
        compact = f"+91{compact[1:]}"
    elif len(compact) == 10 and compact.isdigit() and compact[0] in "6789":
        compact = f"+91{compact}"
    elif len(compact) == 12 and compact.startswith("91") and compact.isdigit():
        compact = f"+{compact}"

    if _E164_PATTERN.fullmatch(compact) is None:
        raise IdentifierError("Enter a valid phone number including country code")
    return compact
