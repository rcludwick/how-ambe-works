# Sinusoids

Every chapter in this guide describes speech as a sum of [sine waves](18-glossary.md#sine-wave).
You might wonder why engineers pick sine waves instead of pulses, triangles, or some other shape.
It is not just neat math.
A sine wave is the only shape that can travel through your [vocal tract](18-glossary.md#vocal-folds-and-vocal-tract) and a radio channel without bending into a different shape.
{: .lede }

## The three numbers of a sinusoid

Three numbers describe any pure sine wave completely.
Give someone those three numbers, and they can draw the exact same wave without ever seeing yours.

- **[Amplitude](18-glossary.md#amplitude):** How tall the wave swings from zero to peak, which sets its
  loudness.
- **[Frequency](18-glossary.md#frequency):** How many complete cycles pass each second, which sets its
  pitch. Its unit is the hertz.
- **[Phase](18-glossary.md#phase):** Where in its cycle the wave sits at time
  zero, measured as an angle from 0° to 360°.

You can hear amplitude and frequency right away, while your ear barely notices the phase of individual [harmonics](18-glossary.md#harmonic) inside a steady 20 ms [frame](18-glossary.md#frame-and-analysis-window).
Because of that, a 2,400 bit/s vocoder can drop phase measurements before transmission and build smooth phase at the receiver (see [Chapter 11](11-synthesis.md)).

In [**Figure 3**](#fig-three-numbers), drag the *Amplitude*, *Frequency* and *Phase* sliders to watch the solid wave pull away from the dashed reference.

<!-- slot: three-numbers -->

<div data-fig-num="Figure 3" id="fig-three-numbers" data-anim="three-numbers" data-title="Amplitude, frequency and phase of a sine wave" data-caption="One sine wave and the three numbers that describe it. They say how tall it is, how fast it repeats, and where it starts." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/three-numbers.png" width="1280" height="720" loading="lazy"
       alt="A sine wave of amplitude 1, three cycles across, drawn over a dashed reference wave it sits exactly on, with a short vertical bar marking its amplitude.">
  <figcaption>One sinusoid over the reference it started as. The reference
  has amplitude 1, frequency 1 and phase 0.</figcaption>
</figure>
</div>

<!-- end slot: three-numbers -->

## Sine and cosine from one spinning point

A sine wave and a [cosine wave](18-glossary.md#cosine-wave) are two views of the same point going round a circle.
In [**Figure 4**](#fig-complex-circle), step through to watch the point turn and trace both waves at once.
You can drag the 3D view to inspect its helix path from any angle.

<!-- slot: complex -->

<div data-fig-num="Figure 4" id="fig-complex-circle" data-anim="complex" data-title="A point going round a circle draws a sine wave and a cosine wave" data-caption="One point turning round a circle. Its two shadows are a cosine wave and a sine wave, the same sinusoid a quarter turn apart." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/complex.png" width="1280" height="720" loading="lazy"
       alt="Left: a square plane with a point at radius 1 and 35 degrees from the real axis. Right: x plotted over two turns as a cosine, and y as a sine.">
  <figcaption>One point going round a circle. Plotted against the turns, its
  x traces a cosine wave and its y traces a sine wave.</figcaption>
</figure>
<ol class="anim-steps" markdown="1">
<li data-r="1" data-theta="35" data-spin="trace" data-view="3d" data-preset="corner" markdown="block">
This point goes round a circle at a steady rate. Its turns are laid out
in depth, so its path is a helix. Its shadow on the floor is a cosine
wave, and its shadow on the back wall is a sine wave.
</li>
<li data-view="3d" data-preset="end" markdown="block">
Seen end on, the helix flattens into the circle the point goes round. The
cosine is how far the point sits to the side. The sine is how high it sits.
</li>
<li data-theta="125" data-spin="trace" data-view="3d" data-preset="corner" markdown="block">
Set the starting angle to 125°. Both shadows slide along together. The
starting angle is the sinusoid's phase, and the circle's radius is its
amplitude.
</li>
</ol>
</div>

<!-- end slot: complex -->

## A sound has to pass through a filter

Suppose you want to send someone's voice over a narrow digital radio channel without wasting bits.
The most obvious idea is to describe the audio waveform directly.
On an [oscilloscope](18-glossary.md#oscilloscope), a spoken [vowel](18-glossary.md#vowel) looks like a repeating train of pulses.
You might try recording the shape of one pulse, measuring how many times a second it repeats, and sending just those numbers.

That works reasonably well for a steady vowel from your vocal cords.
It breaks down on [consonants](18-glossary.md#consonant) and [fricatives](18-glossary.md#fricative) made by your lips, tongue, and teeth.

To compare one cycle of a vowel with the next, you first need to mark where each cycle starts.
A **[pitch marker](18-glossary.md#pitch-marker)** sits at the same point in every cycle, such as the peak of each pulse.
In [**Figure 5**](#fig-utterance), look at 60 milliseconds of the vowel in "sells" magnified below the sentence.
The pulses repeat every 5.38 milliseconds.
Step into the 3D view to stack those slices front to back, or press *Play* to hear the recording.

<!-- slot: utterance -->

<div data-fig-num="Figure 5" id="fig-utterance" data-anim="utterance" data-caption="The vowel in the word “sells” is magnified. The same pulse in the vowel repeats every 5.38 ms." data-caption-unvoiced="The fricative “sh” in the word “shells” is magnified. Its waveform has no repeating pulse, only noise." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/utterance.png" width="1280" height="720" loading="lazy"
       alt="The top shows the waveform envelope of the spoken sentence She sells sea shells by the sea shore, with a 60 ms window marked on a vowel. Below it are those 60 ms at full sample resolution, a train of pulses one period apart.">
  <figcaption>A spoken sentence, and 60 ms of a vowel from it at full
  sample resolution. The vowel is a train of pulses, one every 5.38 ms.</figcaption>
</figure>
<ol class="anim-steps" markdown="1">
<li data-window="voiced" data-view="2d" markdown="block">
In the vowel of “sells”, the same pulse comes round every 5.38 ms.
</li>
<li data-window="voiced" data-layout="stacked" data-view="3d" data-preset="corner" markdown="block">
The [vowel](18-glossary.md#vowel) in “sells” is cut at each pulse and
stacked front to back. The ten slices are nearly the same shape.
</li>
<li data-window="unvoiced" data-layout="stacked" data-view="3d" data-preset="corner" markdown="block">
The [fricative](18-glossary.md#fricative) “sh” in “shells” is cut the
same way. Its ten slices share no shape.
</li>
</ol>
</div>

The time from one pulse to the next is the
**[pitch period](18-glossary.md#fundamental-frequency-and-pitch-period)**.
Dividing one second by the pitch period gives the pitch you hear.
For this vowel, 1 divided by 5.38 ms is about 186 Hz.[^pulse-rate]

On the vowel in "sells", your vocal cords open and close every 5.38 milliseconds and stack into ten nearly matching slices.[^vowel-corr]
Switch to the "sh" in "shells" and that repeating pattern vanishes.
A [fricative](18-glossary.md#fricative) is turbulent air pushed through a narrow gap in your mouth, leaving ten unrelated noise slices with no [pitch period](18-glossary.md#fundamental-frequency-and-pitch-period) to mark (see [voiced and unvoiced speech](18-glossary.md#voiced-and-unvoiced-speech)).[^sh-corr]

<!-- end slot: utterance -->

Even for a clean vowel, a second problem shows up the moment the sound leaves your vocal cords.
Between your vocal cords and the microphone sits an acoustic tube made of your throat and mouth.
Your tongue, jaw, and lips constantly reshape that tube.
That changing shape boosts some frequencies and muffles others.

By the time a [vowel](18-glossary.md#vowel) reaches the air, it has passed through an [acoustic filter](18-glossary.md#acoustic-filter).
That filter smears each pulse out in time.
After every pulse, the tube keeps ringing for a moment before it dies away, like a bell after you strike it.
Change the vowel, and the shape of that ringing pulse changes completely.

## Why sine waves survive an acoustic filter unchanged

Instead of picking a pulse shape and watching a filter bend it out of recognition, ask a simpler question.
Which wave shapes can pass through a linear filter and come out looking like themselves?

A **low-pass filter** is the simplest kind of filter.
Like a closed door between rooms, it lets low-pitched rumbles pass through while quieting sharp high-pitched tones.
Send a square wave through a low-pass filter, and its sharp corners round off.
Send a sawtooth ramp or a triangle wave through it, and the straight slopes sag and bend.

Send a pure sine wave into that same filter, and a pure sine wave comes out the other side at the exact same frequency.
The filter can only change two things about it.
It can scale the wave's [amplitude](18-glossary.md#amplitude) up or down, and it can delay its [phase](18-glossary.md#phase).

In [**Figure 6**](#fig-filter), test this directly by sending four different wave shapes through a low-pass filter.
Toggle *Rescale and realign* to resize the output to match the input and slide it back by the filter's delay.
The amber line shows what is left over, the original minus that adjusted copy, so you can see at a glance how much the shape bent.

<!-- slot: filter -->

<div data-fig-num="Figure 6" id="fig-filter" data-anim="filter" data-caption="This shows various signals going through a low-pass filter" data-caption-reshaped="A 150 Hz {shape} wave goes through a low-pass filter and comes out a different shape, because the filter changes each of its harmonics by its own amount." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/filter.png" width="1280" height="720" loading="lazy"
       alt="A wave going into a low-pass filter, drawn dashed, and a copy of the output rescaled and realigned, drawn thick, with the signal filtered out drawn in amber.">
  <figcaption>Four wave shapes passing through a two-pole low-pass filter at
  330 Hz.</figcaption>
</figure>
<ol class="anim-steps" markdown="1">
<li data-shape="sine" data-aligned="off" markdown="block">
A sine wave goes in (dashed) and comes out (thick) a different size and a
little later, but it is still a sine wave.
</li>
<li data-shape="sine" data-aligned="on" markdown="block">
*Rescale and realign* makes a copy of the wave coming out, resized to match
the wave going in and shifted back by the filter's delay. The amber line is
the signal filtered out, the original minus that copy. It stays under one
percent.
</li>
<li data-shape="sawtooth" data-aligned="on" markdown="block">
For a sawtooth wave, the signal filtered out (the amber line) stays
large, whatever cutoff you pick.
</li>
</ol>
</div>

For the pure sine wave, the leftover amber line stays under one percent at every cutoff setting.[^rounding]
For the other three shapes, no single gain and delay can make the output match the input.

Why does the filter bend every shape except a sine wave?
A sawtooth, square, or triangle wave is secretly a stack of sine waves at whole-number multiples of its base frequency.
Those sine waves are its [harmonics](18-glossary.md#harmonic).
Under [**Figure 6**](#fig-filter), the *each sine inside* readout lists the exact gain and delay the filter gives each harmonic.

Because the filter passes low frequencies and rolls off high ones, each harmonic gets a different gain and a different delay.
When those unevenly scaled and shifted harmonics add back together, the combined wave takes on a new shape.
A pure sine wave has only one harmonic, so the filter can only scale and delay it.

<!-- end slot: filter -->

Mathematicians call a shape like this an *eigenfunction* of a linear filter.
Over a 20-millisecond slice, your vocal tract acts like a steady linear filter.
Splitting speech into sine waves turns a messy pulse-reshaping problem into a simple list of gains across frequency.

## The same rule on the radio side

That rule is not unique to speech or acoustics.
Any linear path that holds steady during a measurement treats sine waves the same way.

Your radio gear obeys it too.
A run of coax cable, the filters inside your transceiver, and the cavity duplexers at a repeater site can each make a sine wave stronger or weaker and delay it slightly.
None of them changes its frequency.
The same three numbers describe both the voice entering your microphone and the radio signal leaving your antenna.

## Watching a sentence as a sequence of spectra

Once you describe speech by how much sinusoidal energy sits at each frequency, two things get much simpler.

1. **A vocal tract filter becomes a smooth curve.** Instead of tracking shifting
   pulse shapes in time, the vocoder measures the
   [spectral envelope](18-glossary.md#spectral-envelope) across frequency.
2. **Every speech sound shares the same axes.** Whether you say a vowel ("ah")
   or a fricative ("sh"), the encoder measures energy from 0 to 4 kHz in each
   20-millisecond [frame](18-glossary.md#frame-and-analysis-window).

The shapes of the individual spectra change from vowel to consonant, yet the coordinate system stays identical on every frame.
[**Figure 7**](#fig-utterance-spectra) stacks those 20-millisecond spectra from front to back across a full spoken sentence.
Step through it to compare a vowel window against a consonant window, then see the whole sentence unfold in 3D.

<!-- slot: utterance-spectra -->

<div data-fig-num="Figure 7" id="fig-utterance-spectra" data-anim="utterance-spectra" data-caption="The spectrum of each 20 ms window as a sentence plays, from 0 to 4 kHz." markdown="1">
<figure class="anim-fallback" markdown="0">
  <img src="assets/posters/utterance-spectra.png" width="1280" height="720" loading="lazy"
       alt="A waterfall of the sentence She sells sea shells. It shows one spectrum every 20 ms, stacked from front to back in time and coloured by level.">
  <figcaption>The spectrum of every 20&nbsp;ms window of one sentence, in a
  box fixed at 0 to 3.7&nbsp;s, 0 to 4&nbsp;kHz and -85 to 0&nbsp;dBFS.</figcaption>
</figure>
<ol class="anim-steps" markdown="1">
<li data-sentence="c" data-voice="lj" data-pick="low-heavy" data-view="2d" markdown="block">
In this 20&nbsp;ms window of “She sells sea shells”, most of the energy sits
in a few humps below 1&nbsp;kHz.
</li>
<li data-sentence="c" data-voice="lj" data-pick="high-heavy" data-view="2d" markdown="block">
In another window of the same sentence, most of the energy sits at 2&nbsp;kHz
and above, spread over a wide band.
</li>
<li data-sentence="c" data-voice="lj" data-pick="low-heavy" data-view="3d" data-preset="corner" markdown="block">
Stacked front to back, the windows of the whole sentence show its spectrum
changing as it plays.
</li>
</ol>
</div>

<!-- end slot: utterance-spectra -->

[^pulse-rate]: A pulse every 5.38 milliseconds works out to 186 pulses per
    second.
[^vowel-corr]: Neighboring slices of the vowel have an average
    correlation of 0.95.
[^sh-corr]: Neighboring slices of the "sh" have a correlation of 0.06.
[^rounding]: That remainder comes only from rounding the filter's delay to
    the nearest whole sample.

---

**Next: [The Fourier transform and the DFT](02-fourier-and-the-dft.md).**
How the encoder measures which sinusoids are present in a block of samples.
Back to [the start](index.md). To jump straight to the vocoder model, see
[What AMBE actually is](07-multi-band-excitation.md).
{: .chapter-nav }

Last reviewed: 2026-11-29.
{: .source-note }
