# Monday step 1 — get the repo live (no hardware needed)

Do this first. None of it requires the parts to have arrived.

1. Boot the flashed Pi, SSH in:  `ssh <user>@synthpi.local`
   (If .local doesn't resolve, find the Pi's IP from your router and SSH to that.)

2. On the Pi (or your laptop — repo works either place):
   - `git init`
   - drop these files in
   - `python -m venv venv && source venv/bin/activate`
   - `pip install -r requirements.txt`   (installs pytest)
   - `python -m pytest`  -> you should see 4 skipped. That's success: the package imports.

3. First commit:
   - `git commit -m "Scaffold magic-music-box: layered structure, tests, docs"`
   - create the repo on GitHub, push. **The repo is now public evidence.** That's the
     "running code Monday" bar met.

4. If parts have arrived and you have energy: start milestone one — implement
   `scale()` in mapping.py and un-skip its tests (pure logic, no hardware, TDD-friendly).

# Then, as parts/time allow (see README roadmap + pd/ONRAMP.md)
- adc.py  : implement the MCP3008 read (wire per hardware/wiring.md, 3.3V NOT 5V)
- pd/     : work through pd/ONRAMP.md to make one sound, then MIDI-controlled pitch
- midi_out.py : open a port, send note on/off
- __main__.py : already wired; should "just work" once the three layers are real

Fill-in order that keeps you unblocked: mapping (pure, testable) -> pd sound ->
adc read -> midi out -> connect. Each is a commit.
