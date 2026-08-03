"""Config: constants and settings in one place, not scattered as magic numbers."""

from __future__ import annotations

# SPI / ADC
SPI_BUS = 0
SPI_DEVICE = 0
KNOB_CHANNEL = 0          # which MCP3008 channel the first pot is wired to

# MIDI
MIDI_PORT_NAME = None      # substring match; None = default port
MIDI_CHANNEL = 0

# Musical range for milestone one
LOWEST_NOTE = 48           # C3
HIGHEST_NOTE = 72          # C5

# Control loop
POLL_HZ = 100              # how often to read the knob, times per second
