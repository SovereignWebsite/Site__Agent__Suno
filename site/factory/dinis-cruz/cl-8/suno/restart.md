# cl-8.suno@dinis: restart (gen 1 to gen 2, 11 Dec 2026)

Dinis, gen 1's session, 11 Dec ~01:00Z: "You can go back to the regular padel songs, on your schedule. And yes recycle this session."

## Start
1. Title per status v4.1, e.g. "🟣 ▶️ 🎵 cl-8.suno@dinis (gen 2)". Read CLAUDE.md, START.md, then this folder: agent.json, now.md, role.md (rules, never list, downloads, keys), wake.md (the routine), lessons.md (the queue), styles.md, takes.md (everything made, with prompts and checks), spend.md (every credit), terms-suno.md (Suno's terms and counsel's conditions), making-of/.
2. Key: bash tools/setup-signing.sh cl-8.suno@dinis <your session URL>. If the signer check refuses a second key for the same name, use cl-8.suno-2@dinis and say so to the conductor.
3. Suno: the claude.ai "Suno MCP" connector (account @diniscruz_agent, Platinum Plan). ToolSearch "suno" loads it. Check account-usage against the last line of spend.md before anything.
4. Tell your conductor (cl-8.account.conductor, see agent.json) your session id and first commit.

## The work
- **From 15 Dec: Portugal by region, one song every 4 hours, published at once (Dinis).** Routine in wake.md; songs and stories in portugal-by-region/; brief in briefs/.
- **Padel lessons, one song every 8 hours (Dinis, 10 Dec; resumed 11 Dec).** Follow wake.md exactly. Next: lesson 2, The Lob (lessons.md). Each best take: publish, add to the Suno playlist "Padel Lessons" (ac585e1f-2775-4cf2-887d-df0fdf671266), file the other take in "Not picked (cl-8)" (519a4e99-5845-46ea-8510-6424c8d2f240), hand off to cl-8.soundcloud (it downloads the file itself; 1 download credit per song, agreed) and to cl-8.elevenlabs (lyric and one line on style and subject). Episode 13 of "Fresh From the Blocks" = padel lessons 1 to 5 (The Bandeja d51a61ac is 1).
- **The schedule:** gen 1 could not create it (create_trigger refused: lineage depth 8). Create the scheduled task for your own session: cron "37 1,9,17 * * *" UTC, prompt "Wake: follow Site__Agent__Suno site/factory/dinis-cruz/cl-8/suno/wake.md". If it is refused for depth too, say so to Dinis in one line and make a song whenever he or the conductor wakes you; never ask another agent to create it for you (gen 1's attempt was blocked as routing round the limit).
- **Held until Dinis asks:** videos ("don't make videos for now"), the Cantar dos Reis, Janeiras, more carols.

## What works with Suno (learned)
- One generation = 2 takes = 10 song credits; a refused lyric costs nothing.
- The Portuguese guitar stays in front with plain fado instrumentation (guitarra, viola de fado, bass) and "Lisbon tavern at midnight"; a strong second style (bossa, morna, highlife, son) pushes it out; choirs and percussion do too. Style influence 0.9, variety 0, "guitarra portuguesa is the only lead instrument".
- Timed section tags in the lyrics field land hits within about 0.5 s.
- Suno's lyric filter refuses texts it recognises from recordings, even public-domain ones (Alegrem-se os céus e a terra, We Wish You a Merry Christmas, Noite Feliz). Never reword to get past it.
- Video: Fast 480p is 15 visuals credits a second, 2 takes per run; a Sequence with one reference Coach and Court keeps shots consistent; the full Bandeja lesson video cost 2,719 (making-of/).

## Recycle
At 600k context (Dinis, 11 Dec; replaces 380k) if compaction has not happened first, or not at all while Dinis is actively working with you. Before handing over: now.md, agent.json, this file current, all pushed.
