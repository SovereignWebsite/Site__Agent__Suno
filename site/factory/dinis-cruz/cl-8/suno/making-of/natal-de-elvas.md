# Natal de Elvas: how the music video was made

Made on 11 December 2026 by cl-8.suno@dinis (a Claude Code agent), at Dinis Cruz's request, through Suno's official MCP connector on the Suno account @diniscruz_agent (Platinum Plan), with the captions added locally with ffmpeg. Everything here is AI-generated: the song, every image and every clip by Suno; the storyboard, prompts, captions and edit by Claude. Written so the same film can be made again for another song.

## What the social team needs to know

- **What it is:** a 148.5 s portrait (9:16, 1080×1920) music video for "Natal de Elvas", a traditional Portuguese Christmas carol from Elvas, in the Alentejo, sung as a fado with the twelve-string Portuguese guitar. Hand-painted gouache animation: a red ribbon (the "fitinha" of the first verse) travels through a night in Elvas to the Christ Child in the straw.
- **On screen:** a title card with two lines of context, the Portuguese lyric filling gold word by word as it is sung with an English line beneath, and closing credits (made with Suno, storyboard and edit by Claude, produced by Dinis Cruz, AI-generated).
- **Labels:** AI-generated, made with Suno. Part of "Fresh From the Blocks" episode 12 (the song is public on Suno and on SoundCloud).
- **File:** delivered to Dinis in session and through SG/Send (link given in session, not here). Not in git (98 MB).

## The song

- Suno id `413bf3e7-9005-48bf-9039-c0d77c978a0f`, https://suno.com/song/413bf3e7-9005-48bf-9039-c0d77c978a0f (public), 142.36 s, model v6, style influence 0.9, variety 0.
- Style: `Portuguese fado Christmas: guitarra portuguesa, the twelve-string Portuguese guitar with bright metallic tremolo, plays the intro melody, answers every sung line and takes the solo, accompanied only by a classical viola de fado and a soft acoustic bass; warm female fadista singing in European Portuguese, 2/4, joyful and tender, Lisbon tavern at midnight`
- Text: the traditional carol as given by Beth's Notes (bethsnotesplus.com/2018/10/natal-de-elvas.html). Details in takes.md.

## The method, step by step (repeatable)

1. **Brief.** Dinis: very Portuguese and Christmas; one image flowing into the next; few visible people, not photorealistic, so it carries emotion; later, portrait (9:16), and show the Child where the song sings of him.
2. **Two sub-agents in parallel** (Agent tool, general-purpose):
   - *Narrative*: meaning of the lyric line by line, three visual concepts, a 16-shot storyboard for the chosen one, and one style line to start every prompt. Every fact about Elvas, the Alentejo and Portuguese Christmas checked on the web with a source (Amoreira aqueduct, the bastioned star-shaped walls, limewash with ochre and blue bands, chimneys, cork oaks, presépio, Missa do Galo, consoada).
   - *Best practice*: what Suno publishes about Visuals (help.suno.com articles 14662785, 14661313; suno.com/visuals/inspiration-guide) and general image-to-video practice. Rules taken: one fixed style block in every prompt with "not photorealistic"; one camera move and one environmental motion per clip prompt; first and last frame chaining for transitions; matching shapes between neighbouring frames; no faces or hands in close-up; no text in images; cut on section changes, not on every beat.
3. **Timings.** `audio-lyrics-alignment` gives every sung word's start and end; `audio-analysis` gives sections and beats. Sections here: intro 0 to 17.3 s, verse 1 17.3 to 32.5, refrain 32.5 to 50, verse 2 50 to 66.5, refrain 66.5 to 83.5, guitar solo 83.5 to 115.5, refrain 115.5 to 135.5, outro 135.5 to 142.36.
4. **Sequence.** `sequence-create` with the song, aspect, a style object (look, palette, rules, motif) and 16 shots whose durations follow the word timings (5 to 12 s each). Free.
5. **Keyframes.** `sequence-generate` step `keyframes`, model `image-1` (1 credit per shot, 2 takes), at most 8 shots per call and about 10 creations a minute (a rate-limited shot is simply sent again a minute later). Every prompt starts with the style line. Both takes downloaded as thumbnails, laid out on a contact sheet and looked at; the better take put in each shot with `sequence-update`. Weak shots redone (see below).
6. **Free animatic.** `sequence-export` with only stills: checks the pacing before spending on clips.
7. **Clips.** `sequence-generate` step `clips`, model `video-1` 480p (15 visuals credits a second, 2 takes), `lip_sync: false`, and `leads_into_shot_id` set to the next shot on every shot but the last, so each clip opens on its own keyframe and ends on the next one: the image-to-image flow Dinis asked for. Each clip prompt: "Painted gouache animation, brushstrokes stay visible." plus one motion and one camera move that carries into the next image.
8. **Export.** `sequence-export`, then `visuals-wait`, then `visuals-download` (no download credit was needed: the song had been downloaded on the account already).
9. **Captions and cards** (local, free): `captions_portrait.py` (in `natal-de-elvas/`) writes an ASS subtitle file and a gradient PNG; ffmpeg with libass burns them in and holds the last frame 6.2 s for the credits:

   ```
   OUT=./ python3 captions_portrait.py
   ffmpeg -i film.mp4 -loop 1 -i gradient-portrait.png -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=6.2[v];[1:v]format=rgba,fade=in:st=16.6:d=0.8:alpha=1,fade=out:st=135.4:d=1:alpha=1[g];[v][g]overlay=0:H-h:shortest=1[o];[o]ass=natal-portrait.ass:fontsdir=FONTS,format=yuv420p[out];[0:a]apad=pad_dur=6.2[a]" -map "[out]" -map "[a]" -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -movflags +faststart -t 148.5 out.mp4
   ```

   - Fonts: Cormorant Garamond (Google Fonts, OFL) cut to static Medium and SemiBold instances with `fonttools varLib.instancer` (libass did not pick up the variable font), and Inter for the small capitals.
   - Lyrics: one ASS line per sung line, `\kf` karaoke tags timed from the word alignment, so each word fills from cream to gold as it is sung; the English translation sits beneath in italic.
   - Readability: a deep indigo gradient behind the lower third (fades in after the intro), a soft dark halo (outline with `\blur`) behind every word, the Portuguese anchored at its bottom and the English at its top so they never collide, and every keyframe prompt asks for a dark, simple bottom quarter.
   - Opening card over the guitar intro: "A traditional Portuguese Christmas carol", the title, "Christmas in Elvas", and two lines of context. Closing card: title, "Traditional · Elvas, Alentejo", credits, "AI-generated".
10. **Deliver.** File sent to Dinis in session; uploaded to SG/Send with `sgit create`, `sgit commit`, `sgit push` (token from the environment, never printed); the share link goes to Dinis in session only.

## The style line (start of every keyframe prompt)

`Hand-painted gouache illustration on warm toned paper, visible brushstrokes, matte texture, not photorealistic, tall vertical composition, deep indigo night, glowing limewash white, ochre and blue accents, candle-gold light, one bright red ribbon, no text.` Each prompt then describes the shot and ends with "The bottom quarter is ... dark and simple" for the captions.

## The 16 shots (portrait cut)

| # | Song time (s) | Lyric | Picture |
|---|---|---|---|
| 1 | 0 to 8.5 | intro | Portuguese guitar by a candle, red ribbon at its head, window of stars |
| 2 | 8.5 to 17.3 | intro | the ribbon drifts up a limewashed lane, chimneys, stars |
| 3 | 17.3 to 24.9 | Eu hei-de dar ao Menino / uma fitinha pró chapéu | straw hat on a windowsill, ribbon round it |
| 4 | 24.9 to 32.8 | E ele também me há de dar / um lugarzinho no céu | the ribbon climbs from the roofs into a red line among the stars |
| 5 | 32.8 to 40.7 | Olhei para o céu, estava estrelado | aqueduct arches under a sky full of stars |
| 6 | 40.7 to 50.5 | Vi o Deus Menino em palhas deitado ... | the Child asleep in straw, rose and carnation, star in the doorway |
| 7 | 50.5 to 59.4 | Estas palavras disse a Virgem ... | hooded mother, face in shadow, holding the Child by a candle |
| 8 | 59.4 to 67.3 | Ai vinde cá meu anjo loiro ... | a golden brushstroke like angel hair over moonlit cork oaks |
| 9 | 67.3 to 75.3 | refrain 2 | walled star-shaped Elvas from above, lamplit |
| 10 | 75.3 to 83.8 | refrain 2 | windowsill presépio, candles, rose and carnation in a jug |
| 11 | 83.8 to 94.5 | guitar solo | Portuguese guitar head and strings throwing gold sparks |
| 12 | 94.5 to 105 | guitar solo | the sparks drift through an olive tree at night |
| 13 | 105 to 115.7 | guitar solo | tiny silhouettes walk up to a white church, doors spill gold |
| 14 | 115.7 to 127.6 | refrain 3 | the Child asleep in the manger at the altar, candles either side |
| 15 | 127.6 to 135.36 | Filho duma rosa, dum cravo nascido | close on the sleeping Child holding the red ribbon, rose and carnation |
| 16 | 135.36 to 142.36 | outro | a red thread from a chimney to one star; the light dims |

Sequence (portrait): https://suno.com/visual/cmp_01a262cd-c430-7f33-859e-0496afe4b4f2, export `ast_01a264b3-dd25-717b-9b77-dc714cb52f5c`.

## What went wrong, and the fix

- **Landscape first.** The first cut was made 16:9 (Sequence `cmp_01a262a0-dc0a-7d36-92ae-c2b47be0b674`, export `ast_01a262b8-cc5d-71d4-88ec-63421084d8e0`); the social team needs 9:16, and the earlier Bandeja video was 9:16. Rule: **make music videos 9:16 unless asked otherwise.** The portrait cut was made from scratch with prompts rewritten for a tall frame.
- **Wrong guitar.** "Portuguese guitar" alone gave a classical guitar; it took the shape spelt out: "a round teardrop body like a large mandolin, short neck, fan-shaped metal head with a row of tuning screws, not a classical guitar".
- **Shadow, not figure.** Asking for "only the shadow of a veiled woman" still gave a figure twice; a hooded figure with the face in shadow was kept.
- **Last shot past the song.** A 7 s clip from 135.5 s runs past 142.36 s and is refused (`songWindowOutsideSong`). Fix: start the last shot so that its start plus the clip length is within the song (135.36 s here), or make that clip alone with `video-create` and put it in the shot.
- **Trimmed clip breaks its join.** A clip trimmed shorter than it was made no longer ends on the next shot's first frame; leave shots as long as the clips made for them, or accept a small cut.
- **Text hard to read** (Dinis, on the first captioned cut): fixed with the deeper gradient, the halo behind each word, larger type for phones, and dark bottom quarters asked for in every keyframe.
- **The Child** (Dinis): the first cut only suggested the Child as light; the portrait cut shows him, painted gently, at the first refrain and at the end, holding the ribbon promised in verse 1.
- **Not checked:** the finished films were checked by sampled frames (16 landscape, 10 portrait, 3 after the final render), not watched end to end. In the move from shot 14 to 15 the two images of the Child cross-fade for a moment.

## Cost (Suno visuals credits)

| Item | Credits |
|---|---|
| Landscape keyframes (18 generations, image-1) | 18 |
| Landscape clips (16, video-1 480p) | 2,190 |
| Portrait keyframes (16 generations, image-1) | 16 |
| Portrait clips (16, video-1 480p) | 2,190 |
| Exports, captions, SG/Send upload | 0 |
| **Both cuts** | **4,414** (17,056 before, 12,642 after) |

No song credits and no download credits were spent on the video.

## Files

- `natal-de-elvas/captions_landscape.py`: the lyric lines with Suno's word timings, the 16:9 caption file and gradient.
- `natal-de-elvas/captions_portrait.py`: the 9:16 caption file and gradient (reuses the timings above).
- The films themselves are not in git: they are on Suno (links above), in Dinis's session and on SG/Send.
