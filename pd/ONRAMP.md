# Pure Data on-ramp (start here — no prior Pd experience assumed)

Pd is a **visual dataflow** language. Instead of typing lines of code, you place
boxes on a canvas and draw wires between them. Data flows down the wires from box
to box. That's the whole mental model. It feels alien coming from Python for about
a day, then it clicks.

The goal of this on-ramp is small on purpose: **make one sound, then make MIDI
control it.** That's all milestone one needs from Pd. Resist building an instrument.

---

## Step 0 — Install

- **Pi / Linux:** `sudo apt install puredata`
- **Mac/Windows (fine to learn on your laptop first):** download "Pd vanilla" from
  msp.ucsd.edu/software.html

You do NOT need the Pi to learn Pd. Do steps 1–3 on whatever computer you like,
then move the patch to the Pi later.

---

## Step 1 — Make literally any sound (proves audio works)

1. Open Pd. `File -> New` for a blank canvas.
2. Turn on audio: check `Media -> Audio ON` (or the DSP checkbox in the main window).
3. `Put -> Object` (Ctrl/Cmd+1) drops an empty box. Type inside it:  `osc~ 440`
   - `osc~` is a sine oscillator; 440 = 440 Hz = concert A. The `~` means "audio signal".
4. Put another object:  `*~ 0.1`   (turns the volume way down — protect your ears)
5. Put another object:  `dac~`   (this is your speakers / audio output)
6. **Wire them:** click-drag from the bottom-left outlet of one box to the top-left
   inlet of the next.  `osc~ 440`  ->  `*~ 0.1`  ->  `dac~`
   - Wire `*~ 0.1` into BOTH inlets of `dac~` (left and right channel) if you want stereo.
7. You should hear a steady tone. If yes: **audio works.** That's step 1 done.

If you hear nothing: check `Media -> Audio ON`, check the audio-out device in
`Media -> Audio Settings`, check system volume.

---

## Step 2 — Receive a MIDI note (proves the input path)

1. Put an object:  `notein`
   - This receives MIDI note-on messages. It has three outlets: note number,
     velocity, channel.
2. Put a `number` box (`Put -> Number`, Ctrl/Cmd+3) and wire `notein`'s LEFT outlet
   (note number) into it.
3. Configure Pd's MIDI input: `Media -> MIDI Settings`, pick an input device.
   - On the Pi, your Python service's MIDI port will show up here once it's running.
   - On a laptop with no hardware, you can use a virtual MIDI port or an on-screen
     keyboard app to test.
4. Send a MIDI note from anywhere — the number box should show the note number.
   **That proves Pd is receiving MIDI.**

---

## Step 3 — Let MIDI control the pitch (connects input to sound)

Now combine steps 1 and 2 so an incoming MIDI note sets the oscillator's pitch.

1. MIDI note numbers aren't frequencies — note 69 = 440 Hz. Pd has a converter:
   put an object  `mtof`  ("MIDI to frequency").
2. Wire:  `notein` (left outlet, note number)  ->  `mtof`  ->  left inlet of `osc~`.
   - Feeding a number into `osc~`'s left inlet sets its frequency.
3. Keep  `osc~ -> *~ 0.1 -> dac~`  from step 1.
4. Now sending MIDI note 60 plays middle C, 72 plays the C above, etc.

**That's the entire Pd side of milestone one.** When your Python service maps the
knob to a MIDI note and sends it here, turning the knob changes the pitch you hear.

Save this patch as `pd/synth.pd` in the repo.

---

## What NOT to do yet

- Don't add envelopes, filters, or multiple voices. That's roadmap step 4+.
- Don't try to make it sound good. Milestone one is "the chain works," not "it's musical."
- Don't learn all of Pd. You need ~6 objects: `osc~ *~ dac~ notein mtof` and a number box.

Once the knob changes the pitch end-to-end, milestone one is complete and the
portfolio write-up can begin.
