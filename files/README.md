# Magic Music Box

> A hardware synthesizer that reads physical controls and generates MIDI, built on a Raspberry Pi.

<!-- TODO: replace this line with a one-sentence hook once the prototype works. -->
<!-- TODO: add a GIF/photo of the working device right here — this is the single most important thing in the README. -->

## What it is

A Python control service running on a Raspberry Pi reads analog inputs (potentiometers)
through an MCP3008 ADC over SPI, and emits MIDI to a Pure Data sound engine that
produces audio in real time. Turn a knob, hear the sound change.

<!-- TODO: expand once milestone one is working. Keep it honest and concrete. -->

## Architecture

```
[ Physical knob ] --analog--> [ MCP3008 ADC ] --SPI--> [ Python service (Pi) ]
                                                              |
                                                          MIDI messages
                                                              |
                                                              v
                                                    [ Pure Data engine ] --> [ audio out ]
```

<!-- TODO: replace the ASCII sketch with a real diagram (docs/architecture.png) before calling this portfolio-ready. -->

### Why this design

- **Decoupled control layer and sound engine.** The Python service only speaks MIDI;
  it knows nothing about how sound is made. This means the instrument can grow — more
  controls, different Pd patches, modulation, layering — without rearchitecting the core.
- **MCP3008 over SPI.** The Pi has no analog inputs; the ADC bridges physical controls
  to the digital side. SPI keeps the read loop fast enough for real-time response.
- **Pure Data as the sound engine.** <!-- TODO: fill in your own reasoning here in your words. -->

<!-- TODO: this section is where an interviewer looks. Every "why" should be YOURS,
     something you can defend out loud with no laptop. -->

## Hardware

| Part | Purpose |
|------|---------|
| Raspberry Pi 3 Model B | Runs the control service |
| MCP3008 | 8-channel 10-bit ADC — reads analog knobs over SPI |
| 10kΩ potentiometer(s) | Physical controls |
| Breadboard + jumper wires | Prototype wiring |

<!-- TODO: add wiring notes / pin map, or link to hardware/wiring.md -->

## Setup

<!-- TODO: fill in once you've done it yourself, step by step, so it actually works. -->

```bash
# Enable SPI on the Pi:  sudo raspi-config  ->  Interface Options  ->  SPI  ->  Enable
git clone <your-repo-url>
cd magic-music-box
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Running

<!-- TODO -->

```bash
python -m magic_music_box
```

## Roadmap

The current milestone is a single knob controlling a single note end-to-end. The
architecture is built to grow along this path:

1. **One knob → one note** — full signal chain working *(current milestone)*
2. Multiple controls → pitch, volume, timbre
3. Switch between Pd patches → different instruments
4. Map controls to modulation → filters, envelopes, LFOs
5. Multiple voices / channels → layered sound
6. Sequencing / looping → live multi-layered composition

Later hardware revisions: custom PCB, machined/printed enclosure, dedicated control surface.

## The hard problem I solved

<!-- TODO: once you hit a real debugging challenge (SPI timing, MIDI latency, a wiring
     gotcha), write it up here — the problem, how you diagnosed it, how you fixed it.
     This is the section interviewers probe. Having it written = having the answer rehearsed. -->

## What I'd do next

<!-- TODO -->

## License

MIT <!-- or your choice -->
