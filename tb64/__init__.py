from __future__ import annotations

from typing import TYPE_CHECKING, Any
import binascii
import re

__all__ = [
    "b64encode",
    "b64decode",
]

from . import _tb64 as _ext


bytes_types = (bytes, bytearray)


def _bytes_from_decode_data(s: Any) -> bytes | bytearray:  # pyright: ignore[reportAny]
    if isinstance(s, str):
        try:
            return s.encode('ascii')
        except UnicodeEncodeError:
            raise ValueError('string argument should contain only ASCII characters')
    if isinstance(s, bytes_types):
        return s
    try:
        return memoryview(s).tobytes()  # pyright: ignore[reportAny]
    except TypeError:
        msg = (  # pyright: ignore[reportAny]
            "argument should be a bytes-like object or ASCII string, nor %r" %
            s.__class__.__name__  # pyright: ignore[reportAny]
        )
        raise TypeError(msg) from None  # pyright: ignore[reportAny]


def b64encode(data: bytes | bytearray, altchars: bytes | None = None) -> bytes:
    """Encode bytes to Base64 ASCII bytes."""

    encoded = _ext.b64encode(data)

    if altchars is not None:
        assert len(altchars) == 2, repr(altchars)
        return encoded.translate(bytes.maketrans(b'+/', altchars))

    return encoded



def b64decode(data: bytes, altchars: bytes | None = None, validate: bool = False) -> bytes:
    """Decode the Base64 encoded bytes-like object or ASCII string s.

    Optional altchars must be a bytes-like object or ASCII string of length 2
    which specifies the alternative alphabet used instead of the '+' and '/'
    characters.

    The result is returned as a bytes object.  A binascii.Error is raised if
    s is incorrectly padded.

    If validate is False (the default), characters that are neither in the
    normal base-64 alphabet nor the alternative alphabet are discarded prior
    to the padding check.  If validate is True, these non-alphabet characters
    in the input result in a binascii.Error.
    """
    s = _ext.b64decode(data)
    if altchars is not None:
        altchars = _bytes_from_decode_data(altchars)
        assert len(altchars) == 2, repr(altchars)
        s = s.translate(bytes.maketrans(altchars, b'+/'))
    if validate and not re.fullmatch(b'[A-Za-z0-9+/]*={0,2}', s):
        raise binascii.Error('Non-base64 digit found')
    return binascii.a2b_base64(s)


def standard_b64encode(s):
    """Encode bytes-like object s using the standard Base64 alphabet.

    The result is returned as a bytes object.
    """
    return b64encode(s)

def standard_b64decode(s):
    """Decode bytes encoded with the standard Base64 alphabet.

    Argument s is a bytes-like object or ASCII string to decode.  The result
    is returned as a bytes object.  A binascii.Error is raised if the input
    is incorrectly padded.  Characters that are not in the standard alphabet
    are discarded prior to the padding check.
    """
    return b64decode(s)
