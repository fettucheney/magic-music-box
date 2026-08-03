"""Mapping layer: pure functions that turn raw ADC values into musical values.

This is the heart of "your" logic and the easiest part to TEST, because it's
just math with no hardware. Keep it free of any SPI/MIDI imports so the tests
never need a Pi. This is where you demonstrate you understand the value of a
pure, testable core.
"""

from __future__ import annotations


def scale(raw: int, out_min: int, out_max: int,
          in_min: int = 0, in_max: int = 1023) -> int:
    """Linearly map a raw ADC reading onto an output range.

    Example: scale(512, 0, 127) -> ~63  (middle of a MIDI CC range)

    Args:
        raw: input value, expected in [in_min, in_max].
        out_min, out_max: target range (inclusive).
        in_min, in_max: source range; defaults to the MCP3008's 0..1023.

    Returns:
        Integer in [out_min, out_max].
    """
    # TODO: implement and clamp to [out_min, out_max].
    # Watch integer division and off-by-one at the range edges — worth a test.
    raise NotImplementedError


def raw_to_note(raw: int, lowest: int = 48, highest: int = 72) -> int:
    """Map a knob reading to a MIDI note number in [lowest, highest]."""
    # TODO: likely just a call to scale(). A thin wrapper, but it names intent.
    raise NotImplementedError
