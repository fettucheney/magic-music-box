"""Tests for the pure mapping layer.

These run anywhere — no Pi, no SPI, no MIDI — because mapping.py is pure math.
That separation is the whole point: the testable core is independent of hardware.

Fill these in (and un-skip them) as you implement mapping.py. They double as a
spec: they say what the functions are *supposed* to do before you write them.
"""

import pytest

from magic_music_box.mapping import scale, raw_to_note


@pytest.mark.skip(reason="implement scale() first")
def test_scale_endpoints():
    assert scale(0, 0, 127) == 0
    assert scale(1023, 0, 127) == 127


@pytest.mark.skip(reason="implement scale() first")
def test_scale_midpoint():
    # middle of the input range lands near the middle of the output range
    assert scale(512, 0, 127) == pytest.approx(63, abs=1)


@pytest.mark.skip(reason="implement scale() first")
def test_scale_clamps_out_of_range():
    assert scale(-50, 0, 127) == 0
    assert scale(9999, 0, 127) == 127


@pytest.mark.skip(reason="implement raw_to_note() first")
def test_raw_to_note_range():
    assert raw_to_note(0) == 48
    assert raw_to_note(1023) == 72
    assert 48 <= raw_to_note(500) <= 72
