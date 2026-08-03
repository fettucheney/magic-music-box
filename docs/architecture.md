# Architecture

<!-- TODO: replace with a real diagram image (docs/architecture.png) and export the
     ASCII version below into it. A clean diagram reads as systems thinking at a glance. -->

```
[ knob ] --analog--> [ MCP3008 ] --SPI--> [ Python control service ]
                                                 |  MIDI
                                                 v
                                         [ Pure Data ] --> [ audio ]
```

## Layers (and why they're separate)

- **adc.py** — the only module that touches SPI/MCP3008. Swappable, mockable.
- **mapping.py** — pure functions, raw value -> musical value. No hardware. Fully tested.
- **midi_out.py** — the only module that touches MIDI. Swappable, mockable.
- **__main__.py** — the thin control loop that wires the three together.
- **config.py** — all constants in one place.

The point of the split: the interesting logic (mapping) is testable without a Pi,
and either hardware end can be replaced or simulated without touching the rest.
