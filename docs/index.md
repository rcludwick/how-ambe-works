# How AMBE Works

When you press the push-to-talk button on a D-STAR or DMR radio, it does not send a recording of your voice.
Fifty times a second, a chip inside the radio boils a tiny slice of your speech down to 9 bytes.
That is barely enough space for nine typed letters, yet the radio on the other end turns those bytes back into a voice you can recognize.
{: .lede }

## Sending a recipe instead of a recording

A plain telephone recording captures 8,000 numbers every second to trace a sound wave.
At 16 bits per number, that takes 128,000 bits every second.
A narrow digital radio channel gives your voice 2,400 bits per second, plus 1,200 bits for error correction.
That is less than one fiftieth of the raw stream, far too tight to ship a waveform directly.

Instead of sending the sound wave, AMBE sends a compact recipe for rebuilding it.
Every 20 milliseconds, the encoder listens to your voice and measures a handful of physical traits.
It finds how fast your vocal cords are vibrating, which parts of the sound are buzzy or breathy, and how your mouth shapes the tone.
The receiving radio reads that recipe and synthesizes a fresh voice from scratch.

You can hear and see the tradeoff right now in [**Figure 1**](#fig-studio-ambe).
Play both clips to compare a 4.3-second studio recording[^studio-clip] against the same sentence after a physical DVSI AMBE-3000 chip squeezed it into 1,926 bytes and rebuilt it.
Look at the two spectrograms underneath.
The studio voice carries crisp energy all the way up to 8 kHz, while the AMBE-3000 drops everything above 3.7 kHz and carves the remaining voice into horizontal bands.

<figure id="fig-studio-ambe" class="anim-figure" data-fig-num="Figure 1">
  <div class="anim-figure__head">
    <p class="anim-figure__title" data-fig-num="Figure 1">Studio recording versus the AMBE-3000</p>
  </div>
  <div class="ab-pair">
    <div class="ab-side">
      <span class="ab-label">Studio recording</span>
      <audio controls preload="none" src="assets/audio/studio-original.wav"
             aria-label="Studio audiobook recording, 16 kHz original"></audio>
      <img class="ab-spec" src="assets/studio-original-spec.svg" width="476" height="190" loading="lazy"
           alt="Spectrogram of the 4.3-second studio recording from 0 to 8 kHz showing full-bandwidth voice and consonant energy.">
    </div>
    <div class="ab-side ab-side--codec">
      <span class="ab-label">Through the AMBE-3000</span>
      <audio controls preload="none" src="assets/audio/studio-ambe.wav"
             aria-label="Same recording passed through a physical DVSI AMBE-3000 chip in D-STAR mode"></audio>
      <img class="ab-spec" src="assets/studio-ambe-spec.svg" width="476" height="190" loading="lazy"
           alt="Spectrogram of the AMBE-3000 decoded recording from 0 to 8 kHz showing a sharp 3.7 kHz cutoff with nothing above it.">
    </div>
  </div>
</figure>

Every chapter on this site pairs plain explanations with interactive figures you can drag and listen to.
[**Figure 2**](#fig-harmonics-overview) is a quick preview from Part III.
Press *Play* to hear a synthetic vowel, adjust *Volume* if needed, and drag the *Fundamental frequency* slider from a deep voice up to a high one.
The vertical spikes are the tones that make up the voice, and the dashed curve is the vowel shape your mouth gives them.
If the labels on that plot feel unfamiliar right now, do not worry.
Part I starts from a single sine wave and builds every piece from the ground up, one interactive diagram at a time.

<!-- slot: harmonics -->

<div data-fig-num="Figure 2" id="fig-harmonics-overview" data-anim="harmonics" data-title="Harmonic comb spacing and pitch" data-caption="Each spike is one harmonic of the voice, at a whole-number multiple of its pitch: 120 Hz, 240 Hz, 360 Hz and on up. Every spike below the 3.7 kHz cutoff is one amplitude the radio has to send. Drag the pitch down toward a deep voice, and the spikes crowd closer together, so more of them fit under the cutoff." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/harmonics.png" width="1280" height="720" loading="lazy"
       alt="A harmonic comb at the male recording's median pitch, 132.2 Hz, with 27 harmonics under the cutoff at 3.7 kHz, drawn over the female recording's median pitch, 174.8 Hz, with 21.">
  <figcaption>A lower pitch packs more harmonics under the 3.7 kHz cutoff.
  At 132.2 Hz there are 27 amplitudes to send, and at 174.8 Hz there are 21.</figcaption>
</figure>
</div>

<!-- end slot: harmonics -->

## How this guide is organized

### Part I: The mathematics

1. **[Sinusoids](01-why-sinusoids.md):** Why a vocal tract bends most wave
   shapes out of recognition, and why pure sine waves pass through with their
   shape intact.
2. **[The Fourier transform and the DFT](02-fourier-and-the-dft.md):** How
   comparing a 20 ms slice of speech against sine and cosine test waves pulls
   out the strength and timing of each frequency.
3. **[Windows and frames](03-windows-and-frames.md):** Why chopping speech off
   at a sharp edge spills energy into nearby frequencies, how tapering the
   edges stops that spill, and why voice coders work in 20 ms slices.
4. **[Why vocoders discard phase](04-phase.md):** Why your ear barely notices
   when harmonics start relative to each other in a steady vowel, and how
   dropping that timing saves bits a 72-bit frame cannot spare.

### Part II: How speech works

5. **[Voice as source and filter](05-source-and-filter.md):** How your vocal
   cords supply buzz and hiss while your mouth and throat sculpt them into
   vowels and consonants.
6. **[Reading a spectrogram](06-reading-a-spectrogram.md):** How to spot
   pitch harmonics, vowel resonances, and consonant hiss on a frequency plot
   over time.

### Part III: The model

7. **[Multi-band excitation](07-multi-band-excitation.md):** Why treating a
   whole 20 ms slice as either pure buzz or pure hiss makes speech sound
   robotic, and how deciding band by band fixes it.
8. **[How the encoder measures pitch, voicing and amplitudes](08-analysis.md):**
   How the encoder tries candidate voices against the real speech and keeps the
   closest match.
9. **[Turning measurements into bits](09-quantization.md):** How the encoder
   fits up to 56 harmonic heights into 48 voice bits. It carries over what
   barely changed from the last frame, traces the curve with fewer points, and
   sends numbers that point into a fixed lookup table.
10. **[The D-STAR frame on the air](10-the-dstar-frame.md):** How the 72-bit
    frame adds check bits to protect its most sensitive numbers and shuffles
    the rest so a burst of static cannot wipe out one field at once. It also
    shows how voice frames pair with the 24-bit slow-speed data slot.
11. **[Synthesis: rebuilding the voice](11-synthesis.md):** How the receiver
    rebuilds voiced harmonics with sine oscillators and fills unvoiced bands
    with shaped noise. It invents smooth phase on the fly and blends 20 ms
    slices together without clicks.

### Part IV: Hearing it

12. **[Listen: real hardware examples](12-listen.md):** Eight spoken test
    sentences before and after a physical DVSI AMBE-3000 chip, with
    side-by-side audio players and 3D plots showing where the chip's output
    differs from the original.

### Part V: Reference

- **[The patent landscape](16-patents.md):** Chronological guide to the MIT and
  DVSI patent family and expiration dates.
- **[Sources and method](17-sources.md):** Primary bibliography, hardware
  capture methodology, and verification tools.
- **[Glossary](18-glossary.md):** Plain-language definitions of vocoder, DSP,
  and digital radio terms cross-linked to chapters and figures.
- **[Interactive diagrams](19-diagrams.md):** Complete visual index of every
  2D and 3D interactive diagram across the site.

## Scope and independence

This repository contains **no software AMBE encoder or decoder**. Every
interactive diagram renders precomputed hardware captures from a retail DVSI
AMBE-3000 chip or generic signal-processing formulas on synthetic waveforms.
This project is independent of Digital Voice Systems, Inc.; AMBE, IMBE, and
AMBE+2 are trademarks of DVSI, used here solely to identify the technology
under discussion.
{: .source-note }

This repository publishes its prose and figures under CC BY 4.0 and its build
and verification scripts under MIT. If you spot a citation or measurement issue,
please [open an issue on GitHub](https://github.com/rcludwick/how-ambe-works/issues).

[^studio-clip]: LibriTTS-R speaker 1272 (OpenSLR 141), used under CC BY 4.0, paired with a D-STAR capture from a physical DVSI AMBE-3000 chip.

Last reviewed: 2026-11-29.
{: .source-note }
