---
title: Interactive diagrams
description: Every interactive figure in the guide, chapter by chapter, with a link and a one-line summary.
---

# Interactive diagrams

This page lists every figure in the guide, chapter by chapter. Each title links straight to the figure.

Most figures have numbered steps. Each step picks the view that makes its point more clearly. Some steps show the figure flat, in 2D. Others show it with depth, in 3D. After the last step, *Free play* lets you switch between 2D and 3D yourself. The Steps column says how many steps a figure has and how many of them are in 3D.

## The overview figures

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 1: Studio recording versus the AMBE-3000](index.md#fig-studio-ambe) | A 4.3-second studio voice alongside its 1,926-byte AMBE-3000 round-trip, with matching 0 to 8 kHz spectrograms. | Audio and 2D spectrograms |
| [Figure 2: Harmonic comb spacing and pitch](index.md#fig-harmonics-overview) | The harmonics of one pitch under the codec’s 3.7 kHz cutoff. A deeper voice fits more of them. | None: 2D or 3D, your choice |

---

## Part I · The Mathematics You Need

### [1. Why sinusoids](01-why-sinusoids.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 3: Amplitude, frequency and phase of a sine wave](01-why-sinusoids.md#fig-three-numbers) | One sine wave and the three numbers that describe it: how tall it is, how fast it repeats, and where it starts. | None: 2D or 3D, your choice |
| [Figure 5: Periodic vowel cycles and unvoiced consonant noise](01-why-sinusoids.md#fig-utterance) | A spoken sentence, magnified on the vowel in “sells”, where the same pulse repeats every 5.38 ms. | 3, 2 in 3D |
| [Figure 6: Wave shapes passing through a low-pass filter](01-why-sinusoids.md#fig-filter) | A 150 Hz sine wave goes through a low-pass filter and comes out the same shape, only resized and a little later. | 3 |
| [Figure 7: Short-time spectra across a spoken sentence](01-why-sinusoids.md#fig-utterance-spectra) | The spectrum of each 20 ms window as a sentence plays, from 0 to 4 kHz. | 3, 1 in 3D |

### [2. The Fourier transform and the DFT](02-fourier-and-the-dft.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 8: Running sum when the test frequency matches](02-fourier-and-the-dft.md#fig-probe-in-step) | A 200 Hz recording multiplied against a 200 Hz test sine wave. Every product is positive, so the running sum climbs to 80. | Static 2D diagram |
| [Figure 9: Running sum when the test frequency misses](02-fourier-and-the-dft.md#fig-probe-out-of-step) | A 200 Hz recording multiplied against a 250 Hz test sine wave. Positive and negative products cancel, so the running sum ends at zero. | Static 2D diagram |
| [Figure 10: Multiplying and summing a single test frequency](02-fourier-and-the-dft.md#fig-probe-sine) | A 200 Hz test wave multiplied against a 200 Hz recording. When the two line up, the running sum climbs. | 2, all in 2D |
| [Figure 11: Recovering magnitude and phase with sine and cosine tests](02-fourier-and-the-dft.md#fig-probe-cosine) | A sine test and a cosine test run together. Their two sums always land on the same circle. | 3, 1 in 3D |
| [Figure 12: Three ways to write one point on the complex plane](02-fourier-and-the-dft.md#fig-complex-plane) | One point written as a pair of numbers, as a length and an angle, and with Euler’s formula. All three agree. | 4, 1 in 3D |
| [Figure 13: Frequency resolution across the 50 Hz DFT bins](02-fourier-and-the-dft.md#fig-probe-sweep) | The combined test swept from 0 to 400 Hz on a 20 ms block. It peaks at 200 Hz and reads zero at every other 50 Hz step. | 1, all in 2D |
| [Figure 14: Forward and inverse DFT round-trip](02-fourier-and-the-dft.md#fig-dft-roundtrip) | 160 audio samples transformed into 160 spectral numbers and rebuilt with the inverse DFT to match the original wave with zero error. | Static 2D diagram |
| [Figure 15: Harmonics and formant envelope versus consonant noise](02-fourier-and-the-dft.md#fig-speech-spectrum) | A vowel spectrum showing evenly spaced harmonic spikes under a smooth formant envelope, contrasted with a broad noise spectrum for sh. | Static 2D diagram |

### [3. Windows and frames](03-windows-and-frames.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 16: Tapering the edges of a block](03-windows-and-frames.md#fig-window-shapes) | The same block cut three ways. Hann and Hamming fade the edges, so the cut has no sudden step. | 4, 1 in 3D |
| [Figure 17: Spectral leakage from a tone between bins](03-windows-and-frames.md#fig-leakage) | A tone between bins leaks across the spectrum. A window keeps that leak from hiding a weak tone nearby. | 6, 1 in 3D |
| [Figure 18: Time resolution versus frequency resolution](03-windows-and-frames.md#fig-tradeoff) | Short blocks show when a click happens. Long blocks separate the harmonics. No block length does both. | 5, all in 2D |

### [4. Why vocoders discard phase](04-phase.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 19: All phases at 0° versus random starting phases](04-phase.md#fig-phase-scramble) | Ten harmonics added with every phase at 0° versus random phases. The wave shape changes completely while sounding almost the same. | Static 2D diagram |
| [Figure 20: The 72-bit voice frame leaves zero bits for phase](04-phase.md#fig-frame-bits) | One 20 ms voice frame split into 48 voice bits and 24 error-correction bits, with zero bits left for phase. | Static 2D diagram |
| [Figure 21: Restarting at phase zero versus carrying phase across a frame seam](04-phase.md#fig-frame-seam) | A harmonic crossing from a 120 Hz frame to a 122 Hz frame: restarting at phase zero creates a jump, while carrying phase on runs smoothly. | Static 2D diagram |

---

## Part III · The Model

### [7. Multi-band excitation](07-multi-band-excitation.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 22: Harmonic comb spacing and pitch](07-multi-band-excitation.md#fig-harmonics) | How many harmonics fit under the 3.7 kHz cutoff at each pitch, for a deep voice and a high one. | 3, 1 in 3D |
| [Figure 23: Single-switch and 8-band voicing on real speech](07-multi-band-excitation.md#fig-voicing) | One 20 ms frame of a vowel, a hiss or a mix, coded with one voicing switch or with eight. | 5, 1 in 3D |

### [8. How the encoder measures pitch, voicing and amplitudes](08-analysis.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 24: 20 ms frames and their overlapping analysis windows](08-analysis.md#fig-frames) | Each 20 ms frame moves on 160 samples, but its 255-sample window reaches into the frames on both sides. | 5, 1 in 3D |
| [Figure 25: Autocorrelation comb and pitch score](08-analysis.md#fig-pitch-search) | Each candidate pitch period, scored by adding up the autocorrelation at one, two and three periods. | 5, all in 2D |

### [9. Turning measurements into bits](09-quantization.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 26: Scalar grid versus vector codebook](09-quantization.md#fig-vq-space) | Neighboring harmonics rise and fall together, so a trained codebook puts its codes where the points actually are. | 6, 2 in 3D |
| [Figure 27: Harmonic levels of a vowel frame and its neighbors](09-quantization.md#fig-envelope) | One vowel frame’s harmonic levels, the error that rounding them adds, and the frames around it. | 5, 3 in 3D |
| [Figure 28: Block DCT hierarchy from level and tilt to fine detail](09-quantization.md#fig-envelope-blocks) | The spectral envelope split into blocks. Dropping coefficients removes fine detail first and keeps each block’s level. | 4, 1 in 3D |

### [10. The D-STAR frame on the air](10-the-dstar-frame.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 29: Life of a 20 ms D-STAR voice frame from audio to RF](10-the-dstar-frame.md#fig-frame-path) | One 20 ms frame of speech followed through a real AMBE-3000, from audio to bits and back. | 8, 2 in 3D |
| [Figure 30: The 72 captured channel bits of a 20 ms voice frame](10-the-dstar-frame.md#fig-bits) | The 72 bits the chip sent for each frame. Even in a steady vowel, the changes spread across all 9 bytes. | 3, all in 3D |
| [Figure 31: Golay and Hamming error correction with bit interleaving](10-the-dstar-frame.md#fig-fec-protection) | Golay and Hamming codes, with interleaving, protecting the most important bits against errors. | 4, all in 3D |

### [11. Synthesis: rebuilding the voice](11-synthesis.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 32: Summing voiced harmonics](11-synthesis.md#fig-harmonic-sum) | A vowel frame rebuilt from its harmonics. Changing their starting phases changes the wave’s shape but not its spectrum. | 4, 3 in 3D |
| [Figure 33: Crossing the 20 ms frame boundary](11-synthesis.md#fig-frame-boundary) | Three ways to carry each harmonic from one frame to the next across a 20 ms boundary. | 5, 1 in 3D |
| [Figure 34: Combining the voiced oscillator bank and shaped noise](11-synthesis.md#fig-synth) | Each frame’s eight bands split between harmonics and shaped noise, the two parts the decoder adds together. | 3, 2 in 3D |

---

## Part IV · Hearing It

### [12. Listen: real hardware examples](12-listen.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 35: Original versus decoded spectrograms and harmonic valleys](12-listen.md#fig-listen-terrain) | The original and decoded spectrum of each test sentence side by side, with the depth of the gaps between harmonics. | 6, 2 in 3D |

---

## Part V · The Open Problem

### [13. What is not established](13-what-is-not-established.md)

| Figure | What it shows | Steps |
| :--- | :--- | :--- |
| [Figure 37: Comparing log-of-mean-energy and mean-of-logs gain](13-what-is-not-established.md#fig-gain-definitions) | Two ways to measure a frame’s level, and how far apart they land on flat and steep spectra. | 4, all in 2D |

---

**[← Glossary](18-glossary.md)** · **[Back to Overview →](index.md)**
