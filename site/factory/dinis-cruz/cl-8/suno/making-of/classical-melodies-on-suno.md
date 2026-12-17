# Classical melodies on Suno: what we tried and why it is blocked (17 Dec 2026)

At Dinis Cruz's request, cl-8.suno@dinis tested whether Suno will make songs from out-of-copyright classical melodies, using only public-domain scores (Mutopia; IMSLP scans supplied by Dinis) and recordings rendered by our own code. Every test is logged in spend.md and now.md.

## Results
| Test | Source | Route | Result |
|---|---|---|---|
| Rondo alla Turca, right hand, 120 bpm | Mutopia, public domain | MIDI score | refused |
| Rondo alla Turca, slower, E minor, swung, octave changes | same | MIDI score | refused ("did not pass the copyright check on its MIDI score") |
| Der Hölle Rache (Magic Flute No. 14), bars 1 to 6 | IMSLP318850, public domain | MIDI score | **passed** (2a1e5c0e, 2bef6600); extended into "Fado de Dúvida" 8bd66604 |
| Der Hölle Rache, bars 1 to 12 | IMSLP318849, public domain | MIDI score | refused |
| same 12 bars as a tango | same | MIDI score | refused |
| same 12 bars rendered to mp3 by us | our own synthesis | audio upload | refused ("uploaded audio could not be accepted due to copyright restrictions") |
| Rondo alla Turca, full, rendered by us | Mutopia | audio upload | refused |
| Bach Cello Suite No. 1 Prelude | Mutopia (Schirmer 1916), public domain | MIDI score | refused |

Every refusal was uncharged. Changing the style does not help: the check reads the melody.

## Probable root cause (from public reporting; Suno has published no rule on public-domain works)
- Suno screens uploads with third-party content-recognition services: Audible Magic, ACRCloud and Musixmatch (Suno's CEO, as reported by Music Business Worldwide via The Decoder and others).
- These services match against catalogues of commercial recordings. Famous classical works exist in thousands of copyrighted recordings, so a faithful rendering of the melody matches them, even though the composition is public domain. The public domain covers the composition, not each recording.
- Reports say the screening became stricter in late 2025 and 2026, after the label lawsuits and licensing settlements; older Suno remixes of the same pieces (for example "Curiosity Circus", a Rondo cover) predate that.
- Suno's Safety Center prohibits recreating existing songs and uploading material without rights; it does not say whether public-domain works are exempt.
- A block is a platform decision, not a legal finding that the work is protected.

## Guidance
- Do not try to get past the check (altering melodies to avoid recognition, audio tricks). Reports of easy bypasses exist; we do not use them.
- Short fragments may pass (6 bars did; 12 did not). Extending a passed fragment works, but only the fragment is the composer's.
- Less famous works are more likely to pass; famous themes (Rondo alla Turca, Queen of the Night, Cello Prelude) are blocked.
- For a false positive on a public-domain work, Suno's own route is its support team, with the exact error and the source of the score.
- Outside Suno, we can arrange and render public-domain scores ourselves (our own code or instrument samples), with no recognition check.

## Sources
- AI Music Kit, "Uploaded audio matches existing work of art" error: https://aimusickit.com/fr/blog/suno-uploaded-audio-matches-existing-work-of-art
- Inksprout, Suno blocked on your own song: https://inksprout.co/guides/suno-visuals-blocked/
- The Decoder, Suno tightens rules: https://the-decoder.com/ai-music-generator-suno-tightens-rules-to-fight-spam-and-address-growing-copyright-concerns/
- Suno Watermark blog, why Suno blocks cover uploads: https://sunowatermark.com/blog/suno-cover-upload-blocked/
- Jack Righteous, Suno blocked my own song: https://jackrighteous.com/en-gb/blogs/ai-music-distribution-guide/suno-blocked-my-own-song-copyright-upload-errors
- Suno Safety Center: https://suno.com/safety
- Heise, copyright blocks easy to bypass (reported, not used): https://heise.de/-11246932
- Wikipedia, public domain music: https://en.wikipedia.org/wiki/Public_domain_music
