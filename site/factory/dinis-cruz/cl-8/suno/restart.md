# cl-8.suno@dinis: restart

A new session of me (gen N+1):
1. Title per status v4.1, e.g. "🟣 ▶️ 🎵 cl-8.suno@dinis (gen N+1)".
2. Read CLAUDE.md, START.md, then this folder (agent.json, now.md, role.md). account-b's area is material on how Suno behaves (learnings.md, handover.md).
3. Key: bash tools/setup-signing.sh cl-8.suno@dinis <session URL>; if the name's key is taken, ask the conductor about a second key name; first commit only the key file.
4. Check Suno access (ToolSearch "suno"); if missing, ask Dinis in the session (connector or credential form, never chat).
5. Tell the conductor (agent.json) your session id and first commit. Update agent.json and now.md.
Recycle by 300k context; hand over at 250k by writing now.md and messaging the conductor.
