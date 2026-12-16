# SAR Mutual Aid Field Briefing

A Claude Code skill for search and rescue teams. When your team sends searchers to
another county's search, it builds a one-page field briefing for each day's team from
what the earlier teams reported in Slack, the National Weather Service forecast for the
ICP, road conditions, and the drive time. Then it collects each returning team's
debrief, so the next day's brief is better than the last.

**The SAR Duty Officer stays in charge.** The skill drafts and checks. It never posts to
Slack, never shares a brief, never guesses who is the team liaison, and never decides who
goes where. The Duty Officer reviews, applies judgement and approves the brief.

- **Duty Officers:** start with [ADMIN-GUIDE.md](ADMIN-GUIDE.md).
- **Claude:** [SKILL.md](SKILL.md) is the entry point.
- **To see what it makes:** [examples/sample-briefing.pdf](examples/sample-briefing.pdf) is a
  sample brief for a made-up mission, built from [examples/sample/](examples/sample/).

<a href="examples/sample-briefing.pdf"><img src="examples/sample-briefing-preview.png" width="600" alt="The sample brief: page 1 is the day's briefing (bottom line, timeline, weather, drive, conditions, packing list); page 2 is condition photos with faces blurred."></a>

On its first real mission, a multi-day mutual aid search in December 2026, a fresh run
built a usable day's brief from an empty folder in about 6 minutes. The review is
where the Duty Officer's time goes, applying their judgement and expertise.

## What it needs

- **A Mac.** The scripts use macOS `sips` for photos and Google Chrome to print the PDF.
- **Claude Code**, which needs a paid Claude plan or Anthropic API billing.
- **Python 3**, with the fit check's packages in their own environment (ADMIN-GUIDE.md, setup step 4).
- **The Slack and Google Drive connectors** in Claude, signed in with team accounts.
  Incident channels hold the earlier teams' reports; a shared Drive folder holds the missions.

## Getting started

1. Fork this repository. Your fork is where your team's rules live.
2. Fill in [`references/team.md`](references/team.md): team name, meet point, the term
   for member numbers, and the Drive folder for missions.
3. Read [`references/writing-guide.md`](references/writing-guide.md) and change what does
   not fit your team. Every rule in it came from a real correction, with the reason noted.
4. Set `SAR_BRIEFING_CONTACT` to a team email address. The weather service asks every
   caller for a contact.
5. Install the skill on each Duty Officer's Mac (ADMIN-GUIDE.md).

## Privacy

A mission folder holds a missing person's description and photos taken by members.
The skill is built so that none of it leaves the team.

- **The subject's name is never recorded.** Description only.
- **No phone numbers** in a brief or a mission file. Incident channels list them; they stay in Slack.
- **Slack is read-only.** The skill does not post, react, or send.
- **Only coordinates leave the Mac:** the ICP, a valley point and the meet point go to
  the weather and routing services. Nothing about the subject or members does.
- **Briefs go out as files**, never as hosted web pages.
- **Mission data never goes in this repository.** `.gitignore` blocks the usual mission
  files (briefings, photos, debriefs, PDFs, images) as a backstop.

## Outside services

| Service | Used for | Note |
|---|---|---|
| National Weather Service API | Hourly forecast, alerts, forecaster discussion | US only. Set `SAR_BRIEFING_CONTACT` |
| Caltrans road conditions | Chain controls and closures | California only. Elsewhere, leave `routes` empty and check your state's site by hand |
| OSRM public route server | Free-flow drive time, as a cross-check | A demo server for light use. Earlier teams' real drive times always win |

All Python dependencies are permissive: pdfplumber and pdfminer.six (MIT), pypdfium2
(BSD-3 or Apache-2.0), Pillow (MIT-CMU). The fit check originally used PyMuPDF, which
is AGPL-3.0; it was replaced before release, and both versions gave the same results on
the same test briefs.

## Status

Measured:
- A replay of the first mission's Saturday brief, built from the incident channels alone,
  passed all 10 checks against the brief the Duty Officer actually shared.
- The fit check catches overflow at the boundary: one or two extra sentences pass, three
  fail. The PyMuPDF and pdfplumber versions agree on every test case.

Not yet tested:
- The Slack Workflow Builder debrief form (`references/debrief-form.md`) is built, tested by two people, and open to every member of the workspace.
- Any operating system but macOS, and any road source but Caltrans.
- Any team but the one that built it.

The replay test itself is not in this repository: it names real incident channels and a
real search. ADMIN-GUIDE.md says how to build your own.

## AI Influence Level

[![AI Influence Level 3](https://img.shields.io/badge/AI%20Influence%20Level-3-6E56CF)](https://danielmiessler.com/blog/ai-influence-level-ail)

**AIL:3, AI Created, Human Full Structure.** See [the AIL framework](https://danielmiessler.com/blog/ai-influence-level-ail) for what the levels mean.

The skill, scripts and documentation here were written by Claude (Anthropic), working in
Claude Code. A SAR Duty Officer set the requirements and structure, reviewed every
briefing that went to a team, and merges every change.

Decisions a person made, not the model:

- Lead the brief with conditions and exertion, then the day's numbers.
- A person fact (the liaison, trucks, lodging) is asked for, never inferred.
- A softer forecast that was updated after the brief is not news: no new version, no Slack note.
  Over-prepared beats a stream of corrections that may reverse.
- Cut context the reader can't act on: keep the fact, drop the throat-clearing and story-telling.
- A truck carries 5 searchers at most, and 4 is the rule of thumb. More than 5 means two trucks, driven as a caravan.
- Doc versions are whole numbers, and a shared brief is never overwritten.
- The debrief happens at the ICP before the drive home, not at home after a 19-hour day.
- Briefs go out as files only, and the subject's name is never recorded.
- BSD-3-Clause, with no copyleft dependencies.

And the model got things wrong. Its first fit check failed a good page because it read
the page background as content, and it passed text that had slid under the footer,
which is the failure the check exists to catch. Testing found both. A draft also told
Saturday's team that two members would meet them at the ICP when those members were
riding up with them; the Duty Officer caught it, and checking each day's line against
that day's roster became a rule. There will be other issues, we'll improve this as we go. 
If you find areas for improvement, please let us know so we all improve.

## License

BSD 3-Clause. See [LICENSE](LICENSE).
