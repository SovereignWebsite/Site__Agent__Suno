# Classical melodies on Suno: what we tried and why it is blocked (17 Dec 2026)

> From 17 Dec 2026 the ACE Music work belongs to cl-8.acemusic@dinis in SovereignWebsite/Site__Agent__Acemusic (site/factory/dinis-cruz/cl-8/acemusic/; copies of this file, the ACE scores and the converter and checker in from-suno/, commit 1b02f77). This copy stays as the record of what cl-8.suno did.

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

## What worked elsewhere: ACE Music (17 Dec, Dinis)
Dinis uploaded our own rendering of the full Rondo (audio/rondo-alla-turca-rendered.mp3, refused by Suno in test 7) to ACE Music (acemusic.ai, model "V1.1 Preview", Cover mode). It was accepted and made covers: "Rondo alla Brasileira" (two takes, 1:36 and 1:22, prompt starting "Can you follow the melody exactly...") and "Rondo Alla Turca (A Cap...)" (3:00, "Fast, energetic contemporary classical..."). So the block is Suno's screening, not the file. Before we use ACE Music for anything published, its terms need reading and counsel's view, as we did for Suno (terms-suno.md).

### API and MCP options for ACE Music (from a search on 17 Dec; third-party listings, not checked against official docs)
- Hosted API at api.acemusic.ai (ACE-Step 1.5 / ACE Music 1.1), key from acemusic.ai's API key page, sent from an ACE_MUSIC_API_KEY variable; returns base64 MP3. One listing says it is free; not confirmed.
- MCP servers: AceDataCloud mcp-acemusic (hosted, token, paid per song); useapi.net ACE Music MCP (remote HTTP, auth header).
- Local: ACE-Step is open source (arXiv 2506.00045); SongForge-MCP and non906 ace-step-mcp run it locally and need a GPU (about 12 GB VRAM).
- Connecting any of these needs Dinis's go-ahead; a key goes in through the environment's secure credential form, never into the repo or chat.

### Connected (17 Dec, about 03:40Z)
Dinis added ACE Music as a claude.ai connector (https://acemusic.ai/mcp, OAuth). In this session: Free plan, credits refill 08:00Z, 10 upload minutes (8 a file). Tools: create_song (2 versions, 4 credits), continue_score (1 credit), upload_audio, get_song, list_songs, download_song (paid plan only), get_skill. Skills read before any song: lyrics, score-format, cover, mashup. Key points: v1.1 sings a score (ABC in its own dialect, or MIDI: the highest single-note track becomes the melody); it never takes audio, so a cover means upload, get the transcribed score, edit it, render; lyric tags must match the score's sections; never quote published lyrics.

### First ACE Music song (17 Dec, 03:22Z): Rondo à Portuguesa
Dinis: "create that Turkish march song in the Portuguese guitar style from the score". The right hand of the Mutopia score (midi/rondo-alla-turca-melody-120.mid), converted to ACE Music's ABC by tools/mid2abc.py (1/16 grid, top note of each chord, grace notes dropped, pickup put at the end of an empty first bar, 128 bars of 2/4, every bar checked), at 112 bpm, melody in the instrumental voice: midi/rondo-alla-turca-ace.abc. ACE Music v1.1, instrumental, guitarra portuguesa lead, viola de fado and bass, no drums. Accepted, no copyright block. Two versions: so_dea735a276e54883968e8854 (140 s, https://acemusic.ai/song/gcuirh6qy9pe) and so_20b95c8696d748b8aa263bb9 (113 s, https://acemusic.ai/song/satygiqi3r8a). 4 ACE credits. I could not listen: downloads need a paid plan, so Dinis judges them on the song pages.

### Second ACE Music song (17 Dec, 03:40Z): A Vingança da Rainha
Dinis: the Act II song, "use the full melody and score", instrumental first. The whole Queen of the Night voice part of No. 14, transcribed from the Schirmer vocal score (IMSLP318849, public domain) at 600 dpi, doubtful spots checked against the full score (IMSLP318850): 99 bars, 369 notes, F4 to F6, L:1/32 so the quaver triplets of bars 69 to 72 are written 3+3+2. Grace notes (bars 13, 15, 24, 26, 28, 35, 37, 39) left out; the bar 94 trill as a plain note; bar 89 keeps Schirmer's quaver pickup. Files: midi/der-holle-rache-full-ace.abc, midi/der-holle-rache-full.mid; checker tools/check_abc.py (bar sums, lengths, key and accidentals, writes the MIDI). ACE Music v1.1 instrumental, guitarra portuguesa lead: so_6acf4078c89745549bc30423 (https://acemusic.ai/song/a9b7aabpb9zt) and so_10b8e358382f48919a84c19a (https://acemusic.ai/song/nu2bx5c2cygy). 4 ACE credits. Dinis picked the 144 s version (nu2bx5c2cygy): "exactly what I was looking for". Its page: ace-music/a-vinganca-da-rainha.html.

## Suno ids
- Test 1: MIDI 2abd10d4 (clips vanished). Test 2: MIDI a06a80ba. Test 3: MIDI 9da1a931, takes 2a1e5c0e and 2bef6600. Extension ddadb8d5, full song 8bd66604 "Fado de Dúvida" (163 s, private). Test 4: MIDI e0d75653. Test 6: upload 317d65ca. Test 7: upload 0e2710f5. Test 8: MIDI 7fd4f2ed.
- Spent: 20 song credits in all (test 3 and the extension); no downloads.

## Files in classical-melodies/
- midi/KV331_3_RondoAllaTurca.mid: Mutopia Project, licence Public Domain (source of tests 1, 2, 7).
- midi/rondo-alla-turca-melody-120.mid (test 1) and rondo-variation-84.mid (test 2): right hand taken from it.
- midi/der-holle-rache-bars-1-6.mid (test 3, passed) and der-holle-rache-bars-1-12.mid (tests 4, 5): our transcriptions of the voice part from IMSLP318850 (full score) and IMSLP318849 (Schirmer vocal score), both Public Domain on IMSLP. D minor, 140 bpm. Bar 13 onwards has ornaments whose rhythm we could not read with certainty, so we stopped at 12.
- midi/bwv1007-1-cello-prelude.mid: Mutopia, Schirmer 1916 edition, Public Domain (test 8).
- audio/: our renders (plain additive synthesis, no samples or recordings): the 12 bars (test 6) and the full Rondo, both hands, 120 bpm, 129.5 s (test 7; the file Dinis used on ACE Music).
- tools/heads2.py (notehead pitch finder on a scanned treble staff) and grid2.py (pitch-grid overlay for checking by eye): how the transcription was checked. tools/render-midi.py: a rewritten version of the render method (the one-off code was not kept, so its output will not match the mp3s byte for byte).
- The flutetunes MIDI Dinis found was not used or kept: its terms allow non-commercial use only and forbid derived works.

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
- Other generators may accept the same file (ACE Music did); check each service's terms before publishing anything made there.

## Sources
- AI Music Kit, "Uploaded audio matches existing work of art" error: https://aimusickit.com/fr/blog/suno-uploaded-audio-matches-existing-work-of-art
- Inksprout, Suno blocked on your own song: https://inksprout.co/guides/suno-visuals-blocked/
- The Decoder, Suno tightens rules: https://the-decoder.com/ai-music-generator-suno-tightens-rules-to-fight-spam-and-address-growing-copyright-concerns/
- Suno Watermark blog, why Suno blocks cover uploads: https://sunowatermark.com/blog/suno-cover-upload-blocked/
- Jack Righteous, Suno blocked my own song: https://jackrighteous.com/en-gb/blogs/ai-music-distribution-guide/suno-blocked-my-own-song-copyright-upload-errors
- Suno Safety Center: https://suno.com/safety
- Heise, copyright blocks easy to bypass (reported, not used): https://heise.de/-11246932
- Wikipedia, public domain music: https://en.wikipedia.org/wiki/Public_domain_music
