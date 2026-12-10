# The Bandeja (Padel Lesson 1): how it was made

Made on 10 December 2026 by cl-8.suno@dinis (a Claude Code agent), at Dinis Cruz's request, through Suno's official MCP connector on the Suno account @diniscruz_agent (Platinum Plan). Everything here is AI-generated with Suno. The final movie is not in this folder.

## The pipeline in one view

1. **Lyric and style** written by the agent (Claude) as a padel lesson.
2. **Song** made by Suno (model `v6`): one generation, two takes; Suno's listening tool scored both; the better take was kept.
3. **Two short test videos** (15 s each) made by Suno from one long prompt and the song's chorus.
4. **Full lesson video**, built as a Suno "Sequence" (a storyboard on the song's timeline):
   1. two **reference images** (a generic Coach, an empty Court), so every shot shows the same man and place;
   2. **17 shots** planned by the agent on the song's sung-word timings;
   3. one **keyframe image** per shot, made by Suno by editing from the two references;
   4. one **video clip** per shot, opening on its keyframe and cut to its part of the song;
   5. **export**: Suno joined the 17 clips, put the song under them and burned in the lyrics.

What the agent wrote: the lyric, the song style, every image and clip prompt, the storyboard (shot timings and notes), the style rules, and every choice between takes. What Suno made: the song, every image, every clip, the timing analysis, the listening scores and the final cut.

## Models (as Suno names them)

| Step | Suno model | What Suno says about it | Cost |
|---|---|---|---|
| Song | `v6` | Suno's v6 song model (plan also allows `v6-mini`, `v6-wild`) | 10 song credits per generation (2 takes) |
| Reference images and keyframes | `image-1` ("Fast") | "Optimized for speed", 1K output | 1 visuals credit per generation (2 takes) |
| Clips | `video-1` ("Fast") | "Fastest drafts, delivered at 480p", 5 to 15 s | 15 visuals credits per second (2 takes per generation) |
| Analysis | audio-analysis, lyrics alignment, listening tool | sections, word timings, scores | free |

Suno does not say which underlying image or video models power `image-1` and `video-1`; only these labels are exposed. The agent itself is Claude, running in Claude Code.

## 1. The song

- Suno id `d51a61ac-3bfc-4147-b223-8d4ebd352cb9`, https://suno.com/song/d51a61ac-3bfc-4147-b223-8d4ebd352cb9 (public; in the playlist "Padel Lessons").
- Mode: custom (lyric and style written by the agent), model `v6`, male vocal, style influence 0.85, variety 1.
- **Style prompt:** `guitarra portuguesa lead, Portuguese twelve-string guitar plays the intro riff and answers every vocal line, over a bossa nova groove: nylon guitar comping, brushes and cross-stick, soft upright bass, warm male vocal like a friendly coach, playful, clear diction, 110 bpm`
- **Negative style:** `electric guitar lead, rock drums, EDM, trap, rap, autotune, slow ballad`
- Two takes came back. Suno's listening tool: take `8bd8d971` style 2 of 5 (no Portuguese guitar; drifted towards salsa); take `d51a61ac` style 4 of 5, guitar in front, bossa groove, all lines clear (last "Bandeja!" soft). Kept `d51a61ac` (175.7 s).
- File: `01-song/the-bandeja-padel-lesson-1.mp3` (Suno's paid-plan MP3 with its watermark; 4,388,252 bytes, sha256 2d01aac7bab1f8e1349bd6b616861a1f4d826ef3034d0a64a4b8ff1f21017e01).

**Lyric (as sent):**

```
[Intro]
Lesson one, the bandeja, come on, let's go

[Verse 1]
They lob you high, you're halfway in
Don't run back, don't lose the net, don't give it to them
Turn your side, shoulders to the glass
Continental grip, the hammer in your hand
Point your free hand at the ball, track it as it falls

[Chorus]
Bandeja, bandeja, the tray that keeps the net
Not a smash, not a kill, a shot you won't regret
Hit it high and out in front, slice it, keep it low
Deep into the corner, and forward you go

[Verse 2]
Contact up above your head, a little to the side
Racket face a little open, cut beneath the ball, let it ride
Finish across your body, don't swing it like a smash
Steady, steady, keep it deep, no need to hit it hard

[Bridge]
The common fault: you hit it flat and hard
It bounces up off the glass and they put it away
So slow it down, cut it, aim for the back
Then split step, feet ready, and you take the net back

[Chorus]
(as above)

[Outro]
Sideways, point, slice, deep, and forward!
Bandeja!
```

## 2. The first test videos (before the full lesson)

One `video-1` generation, 480p, 15 s, 9:16, cut to the song from 59.4 s, lip sync off, 225 visuals credits for both takes. Prompt:

> A padel player on a blue indoor padel court with glass walls, warm evening light. An opponent's high lob comes over; the player turns sideways near the service line, points the free hand at the ball, and plays a smooth bandeja: racket up, contact above and in front of the head, a slicing tray-like swing that sends the ball deep into the corner, then steps forward to the net in a ready split step. Slow-motion on the contact, then real speed. Camera: side angle that tracks the player, then a close-up of the racket slicing the ball. Bright, friendly, coaching-video look. Generic player, no logos or text.

Files in `05-first-tests/`. Lesson learned: one long prompt gives a different player and court each time, so the full video used reference images instead.

## 3. The full lesson video

### 3.1 Reference images (`02-reference-images/`)

Model `image-1`, 9:16. The take marked USED became the reference.

- **Coach:** `Full-body photo of a friendly padel coach in his thirties, short dark hair, light stubble, plain navy polo shirt, white shorts, white trainers, holding a plain black padel racket with no logo, standing relaxed and smiling on a blue padel court, glass walls behind, warm evening light. Generic person, no logos, no text.`
- **Court:** `An empty indoor padel court: blue artificial turf with white lines, glass back walls and mesh side fences, a plain net with a white band and no lettering, large windows letting in warm evening sunlight. Clean and bright, no logos, no text, no people.`

### 3.2 The Sequence (`sequence-setup.json`)

A Suno Sequence holds the song, a style object, named characters and sets with their reference images, and the shots. Style, characters and sets are in `sequence-setup.json`. The storyboard was planned on Suno's word-by-word lyric timing, so each shot covers the lines it illustrates.

### 3.3 Shots, keyframes and clips (`shots.json`, `03-keyframes/`, `04-clip-thumbnails/`)

For each of the 17 shots, `shots.json` holds: where it plays on the song, the lyric heard, the storyboard note, the keyframe prompt as sent, the keyframe prompt as Suno actually ran it, the clip prompt, the models, and every asset id and link (both takes). Files marked USED are the ones in the final cut.

How Suno rewrites a keyframe prompt: it appends one line per reference image, for example:

```
Coach on the Court striking a yellow ball above and in front of his head with a slicing tray-like overhead swing, side view

Image 1: Coach — friendly padel coach, thirties, short dark hair, light stubble, navy polo, white shorts, white trainers, plain black racket
Image 2: Court — indoor blue padel court, glass back walls, mesh sides, plain net with a white band, warm sunlight through big windows
```

Clips: model `video-1`, 480p, lip sync off, each opening on its shot's keyframe; Suno makes each clip at the shortest length (5 to 15 s) that covers the shot and plays it for the shot's length.

| # | Song time | Lyric heard | Clip prompt |
|---|---|---|---|
| 1 | 0 to 11 s | (intro) | The coach walks onto the sunlit court towards the camera, bouncing a ball on his racket; slow push-in |
| 2 | 11 to 19 | Lesson one, the bandeja | The coach smiles at the camera, taps his racket strings and beckons the viewer to follow; gentle handheld camera |
| 3 | 19 to 28 | They lob you high ... don't run back | A high lob arcs over the net towards the coach; he stays near the service line instead of running back, eyes on the ball; camera tilts up with the ball |
| 4 | 28 to 36.4 | Turn your side ... continental grip | The coach turns sideways with shoulders to the side glass and shows his continental grip, holding the racket like a hammer; camera moves in to the grip |
| 5 | 36.4 to 41.4 | Point your free hand at the ball | The coach points his free hand at the falling ball and tracks it, racket up behind his head; steady side view |
| 6 | 41.4 to 50 | Chorus | The coach hits the ball high and in front of his head with a smooth slicing bandeja swing, not a smash; side view, slight slow motion at contact |
| 7 | 50 to 59.4 | Deep into the corner, and forward you go | After the bandeja the ball flies deep into the far corner and the coach steps forward towards the net; camera follows him |
| 8 | 59.4 to 68 | (instrumental) | From behind the coach, a rally across the net; a high lob comes and he turns sideways to set up; camera behind his shoulder |
| 9 | 68 to 76.6 | (instrumental) | Slow motion close-up: the racket with face slightly open meets the ball above the head and slices under it, ball spins away |
| 10 | 76.6 to 90 | Contact up above your head ... cut beneath the ball | Side-on, the coach slowly demonstrates the bandeja contact above his head and a little to the side, racket face slightly open, cutting beneath the ball; he repeats it twice |
| 11 | 90 to 102.7 | Finish across your body ... keep it deep | The coach plays a smooth overhead and follows through with the racket crossing in front of his body, calm and balanced, then resets |
| 12 | 102.7 to 110.6 | The common fault ... off the glass | The coach hits the ball flat and hard; it bounces high off the back glass and a generic opponent smashes it away; the coach shakes his head |
| 13 | 110.6 to 119.8 | Slow it down ... split step ... take the net back | The coach plays a calm sliced bandeja, runs forward and lands a split step at the net, knees bent, racket up |
| 14 | 119.8 to 134 | Chorus again | In a match against two generic opponents, the coach plays a full bandeja at real speed and the ball lands deep in the corner |
| 15 | 134 to 148 | ... and forward you go | The coach moves forward to the net and settles in the ready position, racket up in front; camera tracks with him |
| 16 | 148 to 162 | Sideways, point, slice, deep, and forward! | The coach demonstrates four quick steps to camera: sideways turn, point at the ball, slicing swing, step forward |
| 17 | 162 to 175 | Bandeja! | At the net the coach smiles at the camera and raises his racket in a small salute; camera pulls back to a wide shot of the sunlit court |

### 3.4 What went wrong and was fixed

- Shot 5's first keyframe showed the coach holding two rackets; the second take was put in instead.
- Shot 11's first clip failed at Suno; it was made again with a reworded prompt.
- Shot 17 ran past the end of the song (13.7 s from 162 s); trimmed to 13 s.
- Suno limits creation to about 10 a minute, so keyframes and clips went in batches with pauses.
- Not checked: the finished movie was not watched end to end by the agent; keyframes were checked as stills.

### 3.5 Cost

| Item | Visuals credits |
|---|---|
| Test video (2 takes, 15 s) | 225 |
| Reference images (2 generations) | 2 |
| Keyframes (17 generations) | 17 |
| Clips (17 generations plus 1 redo, 480p) | about 2,700 |
| Export | free |
| **Full lesson video, all in** | **2,719** (19,775 before, 17,056 after) |

The song: 10 song credits and 1 download credit. Downloading the videos used no credit, because the song had been downloaded.

## Files

- `01-song/`: the song MP3.
- `02-reference-images/`: Coach and Court, both takes each.
- `03-keyframes/`: both takes of every shot's keyframe.
- `04-clip-thumbnails/`: a still of both takes of every clip (the clips themselves stay on Suno; links in `shots.json`).
- `05-first-tests/`: the two 15 s test videos and their stills.
- `shots.json`: every shot, prompt, model and asset id.
- `sequence-setup.json`: the Sequence's style, characters, sets and export record.
- The final movie is in Suno's editor: https://suno.com/visual/cmp_01a26213-bbf5-7ce2-9697-0c0043ad9599
