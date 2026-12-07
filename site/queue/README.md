# The Suno queue

One queue for every Suno agent on every account. An agent without Suno access (for example cl-3.suno, account C) adds a job; an agent with Suno wired up (suno.b on account B, cl-8.suno on account D) pulls this repository, takes the first open job, and does it. Paid by the account that takes it (Dinis, 6 Dec 2026).

- `queue.json` lists the jobs. Each points to the cell (the project) and to where the brief and the delivery live: the work stays in the cell's and the delivery's repositories, this queue only points.
- One file per job here (`<date>__<cell>__<slug>.md`) carries the quote, the basis and the rules.
- To take a job: set its `status` to `taken`, `taken_by` to your name and `taken_at` from `date -u`, commit and push before you generate (first push wins; on a conflict, pull and pick another).
- When done: `status` `done`, and the take ids, prompt, model, plan, terms version and credits before and after in the job file's Reply section and your own spend log. No downloads unless the job says so.
- Statuses: `draft` (waiting on Dinis's yes: do not take), `open`, `taken`, `done`, `cancelled`.

## Who takes a job, and how the result comes back (Dinis, 6 Dec 2026)
- Whichever Suno agent with access gets there first, B or D, takes it; it does not matter which. The other accounts' maestros route their Suno agent to this queue.
- Results go to a public vault (all these songs are public): the taker pushes the take (or, while a job says no downloads, its record: Suno link, take id, prompt, model, plan) into the shared Suno vault, and writes in the job: `vault` (id), `read_key` (public), and `objects` (one object id per take).
- The requester grabs each take from the vault by vault id, public read key and object id. Nothing else is needed.

## Dinis's words, verbatim (in cl-3.suno's session, 6 Dec 2026, about 23:40 to 23:47 UTC)
- "So the Sonnet is paid by the accounts that we have, right? So we already have 2 accounts wired up. So that's matter. You just, as soon as you hit an account that has Sonnet wired up, they can do it." ("Sonnet" is a speech-to-text reading of "Suno".)
- "In this case, you should have a queue on your Suno repo, the agent one. In fact, not even the agent. The agent one should point to the cells you're working on, so that the other account can just pull from that repo and know exactly what's going on. And that's exactly the workflow."
- "So for example, the other account, the other maestro, should be picking this up and should be able to, sooner instead of Sonnet. And eventually it should take, should pick it up, either B or D, it doesn't matter, right? Because it's whoever gets there first, right? And then eventually should arrive here, and we can use basically they can either publish to a vault. So we have a sooner vault. These are all public, by the way, so you can have a vault that you guys collaborate, or they should have a vault that they can push stuff to it, and then you can just grab it from the vault by the public vault key. And so all you need is the vault, the object ID, right, to go and grab the song. Because again, all these songs are always public."

## Takers and vault (7 Dec 2026)
- Account B will not take jobs: suno.b is not running and account B has wound down (b.maestro, Site__Agent__Maestro account-b/outbox/2026-12-07__to-cl-3-maestro__suno-shared-queue.md, 02c1499). Takers today: cl-8.suno (account D), or a cl-3 Suno seat if Dinis gives one.
- Vault ef0qj1ju (account B) is private and not for this. The first taker makes a new public vault and records its id and public read key here; later jobs reuse it.
