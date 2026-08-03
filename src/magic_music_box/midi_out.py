"""MIDI layer: turn control values into MIDI messages and send them to Pd.

Like the ADC layer, this module is a boundary: the rest of the program hands it
musical intent ("play this note", "set this parameter to this value") and it
deals with the MIDI details. Nothing above it needs to know MIDI byte formats.
"""

from __future__ import annotations


class MidiOut:
    """Sends MIDI messages to a port (Pure Data listens on this port)."""

    def __init__(self, port_name: str | None = None) -> None:
        """Open a MIDI output port.

        Args:
            port_name: substring of the port to open; None picks a default.
        """
        # TODO: open a port with python-rtmidi / mido, e.g.
        #   import mido
        #   self._port = mido.open_output(port_name)
        raise NotImplementedError("Open a MIDI output port")

    def send_note_on(self, note: int, velocity: int = 64, channel: int = 0) -> None:
        """Start a note. note is a MIDI number 0..127 (60 = middle C)."""
        # TODO: build and send a note_on message
        raise NotImplementedError

    def send_note_off(self, note: int, channel: int = 0) -> None:
        """Stop a note."""
        # TODO
        raise NotImplementedError

    def send_control_change(self, control: int, value: int, channel: int = 0) -> None:
        """Send a CC message (0..127) — the natural fit for a knob."""
        # TODO
        raise NotImplementedError

    def close(self) -> None:
        """Close the MIDI port."""
        # TODO
        raise NotImplementedError
