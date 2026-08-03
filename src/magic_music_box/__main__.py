"""Entry point: the control loop that ties the layers together.

Run with:  python -m magic_music_box

This is the milestone-one target: read the knob, map it to a note, emit MIDI,
repeat. Keep this file thin — it should read like a sentence. The real work
lives in adc.py, mapping.py, and midi_out.py.
"""

from __future__ import annotations

import time

from . import config
from .adc import ADCReader
from .mapping import raw_to_note
from .midi_out import MidiOut


def main() -> None:
    adc = ADCReader(config.SPI_BUS, config.SPI_DEVICE)
    midi = MidiOut(config.MIDI_PORT_NAME)
    period = 1.0 / config.POLL_HZ
    current_note: int | None = None

    try:
        while True:
            raw = adc.read_channel(config.KNOB_CHANNEL)
            note = raw_to_note(raw, config.LOWEST_NOTE, config.HIGHEST_NOTE)

            # TODO milestone one: when the note changes, note_off the old one
            # and note_on the new one so the pitch tracks the knob.
            if note != current_note:
                if current_note is not None:
                    midi.send_note_off(current_note, config.MIDI_CHANNEL)
                midi.send_note_on(note, channel=config.MIDI_CHANNEL)
                current_note = note

            time.sleep(period)
    except KeyboardInterrupt:
        pass
    finally:
        if current_note is not None:
            midi.send_note_off(current_note, config.MIDI_CHANNEL)
        midi.close()
        adc.close()


if __name__ == "__main__":
    main()
