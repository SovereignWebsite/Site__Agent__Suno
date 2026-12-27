# Senhora, Valei-me: the music video, made twice (Suno and Higgsfield)

Made on 27 December 2026 by cl-8.suno@dinis (Claude), at Dinis Cruz's request: "are you able to use this in Suno to create a new video? And also in Higgs field ... try both scenarios", after the Natal de Elvas video did well and Dinis named the image-to-image transitions as what worked. AI-generated throughout.

## The song
Portugal by region song 19, Senhora, Valei-me (Suno 133c8032), cut locally to 2:31 with ffmpeg: it plays to the end of the second refrain (145.7 s) and fades out over 5.5 s (the full take is 3:31). The short audio was not uploaded anywhere; it was laid over the finished films here.

## One storyboard, two animations
- 16 portrait shots, 9 to 9.5 s each, 0 to 151 s, planned on the song's word timings, each pair of neighbours sharing a shape (fog band, pine, deer's arc, cliff edge, grotto arch, chapel arch, the gold arc of light as a motif).
- Keyframes: Suno image-1, 2 takes each, picked on a contact sheet (takes in `senhora-valei-me/keyframe-takes.txt`; picks 1-2, 2-1, 3-2, 4-1, 5-1, 6-2, 7-2, 8-1, 9-1, 10-1, 11-1, 12-2, 13-1, 14-1, 15-1, 16-1). Style line: hand-painted gouache on warm toned paper, not photorealistic, pearl-grey fog, sea blue, ochre cliffs, limewash white, dawn gold, no text, bottom quarter calm for captions.
- **Suno version:** Sequence cmp_01a2b526-6202-70b2-b35d-e53c32abec81 on the original song; clips video-1 480p with `leads_into_shot_id`, so each opens on its keyframe and ends on the next; export ast_01a2b52d-d677-734e-8b49-846a4919bbef (151 s). First take of each clip used.
- **Higgsfield version:** the same 16 keyframes uploaded to Higgsfield; clips Seedance 2.6 (the default), mode omni_reference, start_image = the shot's keyframe, end_image = the next shot's, 720p, silent, 9 or 10 s; each clip sped up by about 5 percent to its 9.5 s shot (not trimmed, so every join stays exact), joined with ffmpeg.
- Both: faded audio, gradient and captions burned in locally (`senhora-valei-me/captions_nazare.py`, VARIANT=suno or higgsfield for the credit line), opening card over the intro, end card held 6 s. 1080x1920, 157 s.

## Cost
- Suno: 2,386 visuals credits (16 keyframes, 16 clips); 12,642 before, 10,256 after.
- Higgsfield: 1,106 credits for 16 clips; 3,950 before, 2,844 after.
- No song or download credits (the song was already unlocked).

## Checked, and not checked
Checked by sampled frames, not watched end to end. Suno: in one moment of the cliff shot the rider is drawn twice; a sampled frame catches two caption lines crossing in their quarter-second fade, as in Natal. The films are not in git (too large); they were sent to Dinis in the session.

## Delivery
Dinis chose the Higgsfield version for publishing (27 Dec). Uploaded to a new SG/Send vault (id bi3bznct) with a README; the key went to Dinis in the session only. Verified by cloning it back (same sha256, 4b1af5ce...).

## Lessons
- Suno's section-cut edit (reference_audio_ids, "cut these verses") does not keep the original performance: it regenerated new takes on v6.1 and dropped the wrong verses. For a shorter song, trim the original audio locally with the listener's section times.
- The same keyframes animated by two engines make a fair comparison of the animation alone.

## The second film: O Galo de Barcelos (27 Dec)
Same method, Higgsfield animation only (Dinis chose it). Audio: song 22 cut to 2:28, fading after the second refrain (the roast rooster has just stood up). Sequence cmp_01a2b8f6-e2d3-7dba-80d6-94b6ac9bf813 for the keyframes (takes in `senhora-valei-me/galo-keyframe-takes.txt`; picks 1-1, 2-1, 3-1, 4-1, 5-1, 6-1, 7-1, 8-1, 9 redone (the first two takes looked like a live hen, not a roast), 10-1, 11-1, 12-1, 13-1, 14-1, 15-1, 16-2). 16 Seedance 2.6 clips, start and end frames, the last one 6 s for a 5.5 s shot. Captions `senhora-valei-me/captions_galo.py`. 153.5 s. Cost: 17 Suno visuals credits, 1,089 Higgsfield credits.
Checked by sampled frames: in the banquet shot (about 1:10) Seedance briefly paints a live golden hen on the table beside the roast while moving in on the platter, a small spoiler of the twist. Sent to Dinis in the session; not yet on SG/Send.
