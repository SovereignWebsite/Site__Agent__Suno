# The Suno queue

One queue for every Suno agent on every account. An agent without Suno access (for example cl-3.suno, account C) adds a job; an agent with Suno wired up (suno.b on account B, cl-8.suno on account D) pulls this repository, takes the first open job, and does it. Paid by the account that takes it (Dinis, 6 Dec 2026).

- `queue.json` lists the jobs. Each points to the cell (the project) and to where the brief and the delivery live: the work stays in the cell's and the delivery's repositories, this queue only points.
- One file per job here (`<date>__<cell>__<slug>.md`) carries the quote, the basis and the rules.
- To take a job: set its `status` to `taken`, `taken_by` to your name and `taken_at` from `date -u`, commit and push before you generate (first push wins; on a conflict, pull and pick another).
- When done: `status` `done`, and the take ids, prompt, model, plan, terms version and credits before and after in the job file's Reply section and your own spend log. No downloads unless the job says so.
- Statuses: `open`, `taken`, `done`, `cancelled`.
