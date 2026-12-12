# Mutual Aid Briefing: Admin Guide

For SAR Duty Officers who run the `sar-mutual-aid-briefing` skill in Claude Code.

## The short version

When your team sends searchers to another county's search, each day's team gets a one-page
brief: what the ground is like, what the earlier teams found, the forecast at the ICP,
the drive, and what to pack. The skill drafts that brief from the incident Slack
channels, the National Weather Service and, in California, Caltrans. **The SAR Duty Officer reviews it,
decides, and shares it.** That evening, the returning team's debrief feeds the next day's brief.

The skill drafts and checks. It never posts to Slack, never shares a brief, and never
decides who goes where. Those stay with the Duty Officer.

On its first real mission (a multi-day mutual aid search, December 2026), a fresh run built a usable
Saturday brief from an empty folder in about 6 minutes. The review is where the
Duty Officer's time goes, and it is the part that matters.

> **Before the first mission,** fill in `references/team.md`: the team's name, meet
> point, member-number term, and the shared Drive folder where missions live.

## Who does what

| Role | Does |
|---|---|
| **SAR Duty Officer** | Owns the mission's briefings. Runs the skill, answers its questions, reviews each draft, decides what changes, shares the PDF with the team, and posts the debrief prompt. |
| **Team liaison** | Answers the debrief once for the team, at the ICP, before the drive home. |
| **Skill maintainer** | Keeps the skill and its writing guide current. At close-out, turns the Duty Officer's corrections into rules. |
| **Claude** | Reads Slack and the weather and road sources, drafts the brief, checks the fit, and asks when a fact is missing. |

**One Duty Officer owns a mission at a time.** A mission can run for days, and Duty
Officers change. The mission's `CHANGELOG.md` says who owns it now. If two people
edit the same mission at once, one person's changes can replace the other's, and the
wrong brief can end up on a team's phone. Claude checks the owner line before it
changes anything.

## Where the files live

```
<missions folder from references/team.md>/
  <YYYY-MM> <County> <Area>/         one folder per mission
    CHANGELOG.md        owner, handoffs, one entry per version
    conditions-log.md   every field fact, dated and sourced
    mission.json        the brief's content (the only file to edit)
    photos/             condition photos for page 2
    briefings/          every PDF, every version, never overwritten
    sources/            each weather and road pull
    debriefs/           raw debrief replies, one file per day
    _history/           every replaced copy of a file, with its date and time
```

Drive holds the master copy. Claude downloads the mission through the Google Drive
connector, works on a temporary copy on your Mac, and uploads every change. Claude
never deletes a file in a mission folder. When a file changes, the old copy moves
to `_history/`, so you can always see what a brief said before.


## One-time setup for each Duty Officer

The skill runs on a Mac only. It uses the macOS `sips` tool for photos and the Mac
location of Google Chrome to print the PDF.

1. Install Claude Code.
2. Install Google Chrome in the Applications folder.
3. Open Terminal.
4. Enter `python3 -m venv ~/.venvs/sar-briefing`. This makes a separate folder for the tools that check the PDF's fit, so your Mac's own Python does not change.
5. In Claude, connect the Google Drive connector.
6. Sign in to Google Drive with your team account. Do not use a personal account.
7. Install the skill. Refer to "Install or update the skill" below.
8. In Claude, connect the Slack connector.
9. Sign in to Slack with your own team account.
10. In Claude Code, type `/sar`.
11. Confirm that `sar-mutual-aid-briefing` appears in the list.

You do not need Google Drive for desktop. macOS does not let Claude read the Drive
folder that Drive for desktop puts on your Mac, so the skill uses the connector.

### Install or update the skill

Install from your team's own copy of this repository, so your team profile and writing
rules travel with it. Fork the repository once (the skill maintainer does this), fill in
`references/team.md`, and install from the fork.

1. Open Terminal.
2. Enter `mkdir -p ~/.claude/skills`.
3. Enter `git clone <your fork's URL> ~/.claude/skills/sar-mutual-aid-briefing`.
4. Enter `~/.venvs/sar-briefing/bin/pip install -r ~/.claude/skills/sar-mutual-aid-briefing/requirements.txt`.
5. Quit Claude Code and open it again.

To update, enter `git -C ~/.claude/skills/sar-mutual-aid-briefing pull`, then do steps
4 and 5 again. Mission files are on Drive and are not affected.

The Slack connector reads Slack as you. It sees only the channels you can see.
Incident channels are private, so you must be a member of each channel for the
mission, including channels for days that were stood down.

## Running a mission

### Start the mission

1. Open Claude Code.
2. Type a request that names the mission and the day. Example: "Brief the Saturday team for the Example County mutual aid search."
3. For a new mission, give Claude the county and the area. Claude creates the mission folder in the team's missions folder.
4. Answer the questions that Claude asks.

Claude asks only for facts that Slack does not hold: which days go out, the meet time
at the meet point, the team liaison, trucks, and lodging. **Claude never guesses a person.** If
you do not know the liaison yet, Claude puts "Liaison: TBD" on the brief in yellow.
Replace it before you share the brief.

### Review the draft

Claude sends you the PDF. Read it as a searcher at the meet point at 0245 would read it.
Check these items:

- Page 1 is one page.
- Every per-day line matches that day's roster: who rides up, who lodges, how many trucks.
- The team liaison is the correct person.
- Every fact can be traced to a team report, the forecast, or Caltrans.
- The drive times come from the earlier teams' real times.
- No phone numbers.
- No subject name. The brief describes the subject only.
- Anything that differs from yesterday has a yellow highlight.

Tell Claude what to change in plain words. Claude rebuilds, checks the fit, and sends
the PDF again. Each round goes into `CHANGELOG.md`.

### Share the brief

1. Tell Claude that you shared the brief.
2. Share the PDF file with the team in the incident Slack channel.

Do not share a link to a hosted copy. The PDF carries the team's branding and the
subject's description, so it goes out as a file only.

After you share a version, the next change makes a new version (v2, v3). A shared
PDF is never overwritten. Versions are whole numbers only.

### The evening before each field day

1. Ask Claude to refresh the conditions for the next day.
2. Read what Claude reports.
3. If the forecast now leaves the team under-prepared, ask for a new version.
4. On a computer, bookmark the debrief form in that day's incident channel. A bookmark does not change the message box, and it makes featuring at wrap-up two selections. The steps are in `references/debrief-form.md`, under "Add it to a channel".
5. Post a reminder in that day's incident channel. Name the liaison, and say a **Submit Mission Debrief** button appears in the channel when the team starts to wrap up. They select it, answer, then post 2 or 3 photos in the channel.

If the form is not set up, post the text prompt from `references/debrief.md` instead, and name the liaison in it.

### When the team wraps up

1. Wait until the team says it is wrapping up or leaving Staging.
2. On a computer, open that day's incident channel and select the **Workflows** tab.
3. On the bookmarked **Submit Mission Debrief** card, select **⋮**, then **Feature workflow**.

Do not feature it earlier. A featured form replaces the message box for everyone in the channel for the whole day. The Slack phone app has no way to feature or bookmark a workflow (none found, 2026-12-11). If you cannot reach a computer at wrap-up, post the workflow link in the channel instead.

**A softer forecast is not news.** Less fog or a degree warmer than the brief does not
get a new version or a Slack note. The brief errs on the cautious side on purpose, the
forecast can flip back, and an update for a softer call is noise. Update only for a new
hazard or a change that leaves the team under-prepared.

### The evening of each field day

Processing the debrief is the Planning function for the next field day. Do it the
same evening, not the next morning. The next team should have any new brief before
they go to bed, and at the latest before they wake up.

1. When the liaison posts the debrief, ask Claude to collect it.
2. Read the action list Claude gives you. Pass anything for Logistics or the IC to them.
3. Review the new entries in `conditions-log.md`.
4. If Claude says the debrief changes the next day's brief, review the new version.
5. Post the new PDF in the next day's incident channel, with Claude's **What changed** note.
6. Tell Claude that you shared it.

If the debrief changes nothing in the next brief, Claude says so. Post nothing.

Claude reads the replies and photos, saves them to `debriefs/`, and adds the facts to
`conditions-log.md` with a source on each line.

The debrief prompt and its timing are in `references/debrief.md`. The Workflow Builder
form the liaison uses is in `references/debrief-form.md`. It is open to every member
of the workspace. Guests may be left out, which is fine for now.

### Close out

1. Tell Claude that the mission is complete.
2. Answer which of your corrections should become rules for the next mission.

Claude writes those as proposed rules in the mission's `CHANGELOG.md`. The skill
maintainer reviews them and adds the ones that hold to `references/writing-guide.md`.

Keep the mission folder. The next mission in similar terrain starts from it.

## Handing a mission to another Duty Officer

1. Ask Claude to write a handoff entry in `CHANGELOG.md`.
2. Confirm that the entry names the current version, what is shared, and what is open.
3. Change the owner line to the new Duty Officer's name and the date.
4. Tell the new Duty Officer in Slack.
5. Stop editing the mission folder.

The new Duty Officer starts by asking Claude to read the mission's `CHANGELOG.md`.

## Rules that do not change

- **Slack is read-only for Claude.** Claude does not post, react, or send.
- **No phone numbers** on a brief or in a mission file. Incident channels list them;
  they stay in Slack.
- **The subject's name is never recorded.** Description only.
- **Briefs go out as files**, never as hosted pages.
- Only the ICP, a valley point and the meet point go to the weather and routing
  services. Nothing about the subject or members leaves the Mac.

## When something goes wrong

- **If the fit check reports a collision,** the text runs under the footer. Cut words. Do not make the type smaller.
- **If Claude cannot find the Mutual Aid Briefings folder,** the Google Drive connector is signed in to a personal account. Disconnect it, then connect it again with your team account.
- **If Claude cannot see an incident channel,** you are not a member of it. Join the channel, then ask again.
- **If Caltrans (California only) returns no text or text that makes no sense,** check the route at roads.dot.ca.gov. Give the result to Claude.
- **If the weather pull fails,** wait 5 minutes and ask again. The weather service sometimes refuses a request and then answers the next one.
- **If the build stops with a missing-key error,** a `{placeholder}` in `mission.json` has no value for that day. Give Claude the missing value.
- **If Claude cannot find Chrome,** install Google Chrome in the Applications folder.

## Changing the skill

Changes go through the skill maintainer, in the team's fork, on a branch, through a
pull request. Do not edit an installed copy: the next update replaces it.

Every rule in `references/writing-guide.md` came from a correction a Duty Officer
made. Expect your team's rules to differ, and change them in your fork.

### Test a change

Build a replay test from your first real mission: start from an empty mission folder,
let the skill build a day's brief from the incident channels alone, and compare it with
the brief the Duty Officer shared. Run it after any change to the writing guide or the
scripts. **Keep the test private:** it names real incident channels and a real search.
