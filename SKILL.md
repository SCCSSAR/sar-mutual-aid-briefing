---
name: sar-mutual-aid-briefing
description: >
  Builds a SAR team's one-page mutual aid field briefing for each day's team going to
  another county's search (a printable PDF per day, plus an optional page of
  condition photos), and runs the debrief that collects conditions from each
  returning team so the next day's brief is better. Pulls prior teams' reports,
  photos and rosters from the incident Slack channels, the NWS forecast and
  forecaster discussion for the ICP, road conditions (Caltrans, California only) and drive time.
  Use it whenever the SAR Duty Officer mentions a mutual aid search or callout to another county,
  briefing or prepping the next team, "what should the Saturday team know", a
  field briefing, prep sheet, packing list or one-pager for searchers, refreshing a
  brief with new weather or feedback, or collecting debriefs, conditions or photos
  from a team that just got back. Do NOT use for the team's own local callouts or their
  after-action reviews, training handouts, or incident recaps.
---

# SAR Mutual Aid Field Briefing

**Runs in Claude Code on the SAR Duty Officer's Mac.** It needs the Slack connector
(signed in as a member of the mission's incident channels), Google Chrome (to print
the PDF), Python 3 with the fit-check environment at `~/.venvs/sar-briefing` (ADMIN-GUIDE.md, setup step 4), and the Google Drive connector signed in with the
Duty Officer's team account (missions live in the shared folder named in
`references/team.md`). Setup, roles and handoff between Duty Officers: `ADMIN-GUIDE.md`.

A mutual aid search sends your team to another county, often for several days
running, often with first-timers. Each day's team gets a one-page brief built from
what the previous teams found, plus the forecast and the roads. Then that team's
debrief feeds the next brief. The loop is the point: a brief is only as good as the
last debrief.

## Read first

1. `references/team.md`: the team's name, meet point, member-number term and
   missions folder. Every team-specific value comes from here.
2. `references/drive-sync.md`: **pull the mission from Drive before anything else**,
   and push every change back. Scripts run on the local working copy.
3. `references/writing-guide.md` (this skill): what goes in each section and why,
   plus privacy and handling. Every rule there came from a correction a Duty Officer
   made; follow it rather than re-deriving the layout.
4. The mission folder's `CHANGELOG.md`, top entry first: it says which Duty Officer
   owns the mission now and what is in progress. Then `conditions-log.md`.

## Files

| Path | What it is |
|---|---|
| `scripts/build_brief.py <mission>` | mission.json + photos/ → one PDF per day in `briefings/`. Text is HTML; `{key}` is filled from each day's `vars`. |
| `scripts/fetch_conditions.py <mission>` | NWS hourly temps at the brief's clock times, forecast text, alerts, forecaster discussion, Caltrans routes, free-flow drive time. Saves a copy to `sources/`. |
| `scripts/check_fit.py <mission>` | Page count, footer collisions (overflow hides UNDER the footer, it does not add a page), leftover placeholders, room left. Writes PNG previews. |
| `references/team.md` | Your team's values: name, meet point, member numbers, missions folder. Fill in once. |
| `references/drive-sync.md` | Where missions live on Drive; pull, push, and never overwrite. |
| `references/writing-guide.md` | Section-by-section content rules, privacy, versions. |
| `references/debrief.md` | When and how to ask returning teams, the v1 Slack prompt, v2 options. |
| `references/debrief-form.md` | The Workflow Builder debrief form: questions, posted message, build steps, test results. Built, tested by two people, open to every member. |
| `assets/example-mission.json` | A fictional mission in the layout of a real v2 brief. Layout only. |
| `assets/logo-placeholder.png` | Default logo. Set `logo` in mission.json to use your team's. |

Each mission lives in the team's missions folder (`references/team.md`) as
`<YYYY-MM> <County> <Area>/` (`references/drive-sync.md`):

```
mission.json        content and config (the only file you edit to change the brief)
photos/             condition photos, 600 x 800 JPG, numbered in page order
briefings/          <slug>-briefing-<day>-v<N>.pdf, every version kept
sources/            conditions pulls, one file per pull
debriefs/           raw debrief replies copied from Slack, one file per day
conditions-log.md   dated, sourced field intel; the first input to every brief
CHANGELOG.md        owner, handoffs, and one entry per version with the review edits
```


## Workflow

### 1. Set up the mission

Ask the Duty Officer only what Slack can't tell you: which days are going out, the
meet time if one is set, and anything decided off-Slack. **The team liaison, trucks and
lodging are people facts: if Slack doesn't state them, ask. Never infer a liaison
from who is lodging or who is senior.** If the Duty Officer can't be asked, put
`<span class="hl">Liaison: TBD</span>` in the brief and list it as an open question.
Create the folder in Drive and in your working copy, start `CHANGELOG.md` with an owner line
(`Owner: <name>, SAR Duty Officer, since <date>`), and start `mission.json` from `assets/example-mission.json` (or
the previous mission's), with `org` and `logo` set from `references/team.md` and `conditions` filled in: ICP coordinates, a valley
point, the team's meet point (`references/team.md`) as origin, the briefing / midday / hard-stop hours, Caltrans route
numbers on the way (California only; leave `routes` empty elsewhere and check the
state's road conditions by hand).

### 2. Gather what the earlier teams found

Find **every** channel for the mission first (`slack_search_channels` on the event
name; multi-day channels usually carry the day as a suffix), including days that stood down
or never rolled: they explain gaps. Then read them with the Slack connector
(read-only): team reports, photos, times (roll, arrive, home safe), and **channel
descriptions**, which usually hold the roster, vehicles and lodging. Record facts in `conditions-log.md`
with a source on every line. Download photos worth showing (scale, context) with
`slack_read_file`, which saves the file locally, then resize into `photos/`:
`sips -Z 800 <file> --out photos/NN-name.jpg` (800 px on the long side). The page
crops each photo to a centered square, so when the subject is off-center, crop a
square around it first (`sips -c <h> <w> --cropOffset <y> <x>`).

Don't copy phone numbers, and never record the subject's name.

### 3. Pull live conditions

```
python3 scripts/fetch_conditions.py "<mission folder>"
```

Read the whole output. The hourly table gives the temps boxes. The forecaster
discussion is where fog and ice calls live, and it changes during the day. For the
drive, use the earlier teams' real times (roll to arrive, leave to home safe); the
router's free-flow figure is only a cross-check, and real times can land on either
side of it.

### 4. Write the brief

Fill `mission.json` following `references/writing-guide.md`. If you start from
`assets/example-mission.json`, treat it as **layout only**: every fact and number in it
is fictional (radio counts, temps, tracks, food). Replace or delete
each one from this mission's sources; a figure you can't source stays out. Put what differs by
day (meet times, temps, fog, lodging, trucks, the team line) in each day's `vars`.
Check every per-day line against **that day's** roster.

### 5. Build, check, look

```
python3 scripts/build_brief.py "<mission folder>"
~/.venvs/sar-briefing/bin/python scripts/check_fit.py "<mission folder>"
```

Then **read the preview PNGs** the check prints, full page and bottom strip, for
every day. A PASS means nothing collides; it doesn't mean it reads well. On
overflow, cut words, never type size.

### 6. Review with the Duty Officer

Send the PDFs with SendUserFile. **Never publish the brief as a hosted artifact or
web page**: it carries the team's branding and describes the subject. Apply the edits,
rebuild, re-check, re-send. Log each round in `CHANGELOG.md`, and push the PDFs,
`mission.json` and `CHANGELOG.md` to Drive after each round.

Versions are whole numbers. Keep editing at the current version until the Duty Officer
says it's shared with the teams; after that, the next change bumps `version` in
mission.json, so the shared PDF is never overwritten.

Re-run step 3 the evening before each day goes out. **Tell the Duty Officer only when the
forecast is materially different**: a hazard appears that the brief doesn't cover, or
the brief now under-prepares the team. A softer call than the brief (less fog, a
degree warmer) is not news: the brief errs cautious on purpose, it may flip back, and
an update for it is noise. Mention it in passing at most; no new version, no Slack
note. [Duty Officer, 2026-12-11: "Better for them to slightly over-prepare."]

### 7. Debrief each returning team

Follow `references/debrief.md`. Post the prompt (or hand it to the Duty Officer to post) the
evening before, aimed at the team liaison at the ICP debrief.

Processing the debrief is the Planning function for the next field day, so it runs
**the same evening**, as soon as the liaison posts, not the next morning. The next
team should have any new brief before they go to bed, and at the latest before they
wake up. [Duty Officer, 2026-12-11: "the new PDF and diffs will be posted for the OPnext channel that evening, hopefully before they go to bed. but at least before they wake up."]

1. Read the debrief and photos, save them raw to `debriefs/` (and push them), and add
   the facts to `conditions-log.md`.
2. Give the Duty Officer the action list (`references/debrief.md`, "Reading a form
   debrief", step 7).
3. Carry anything that changes the next brief into `mission.json`. The next brief is
   usually already shared, so this is a new version (step 6).
4. Draft a short **What changed since v<N>** note for the Duty Officer to post with the
   new PDF in the next day's incident channel: one line per change, in plain words,
   nothing that stayed the same. A reader who already read v<N> should need only this.
5. If nothing in the debrief changes the next brief, say so. No new version, no note.

### 8. Close out

When the mission ends, ask the Duty Officer which corrections from this mission
should become rules. Write them under "Proposed rules" in the mission's
`CHANGELOG.md`, each with its date and the edit it came from. The skill maintainer
moves the ones that hold into `references/writing-guide.md`; edit the writing guide
directly only when the person you're working with is the maintainer.

**Handoff.** When the Duty Officer hands the mission to another, add a `CHANGELOG.md`
entry naming the current version, what is shared, and what is open, then update the
owner line. A new owner's first request starts with reading that entry. Keep the
mission folder; the next mission in similar terrain starts from it.
