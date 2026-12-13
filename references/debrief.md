# Debrief: getting conditions back from each team

The briefing is only as good as what the last team reported. On earlier mutual aid
searches the reports were rich (terrain, footing, weather against the forecast,
gear) and the next teams benefited. On the first mission this skill ran on, most of it had to be dug out of chat.
This file is how to ask, when to ask, and where the answers go.

## When to ask (this matters more than the questions)

Not at home at 2200. After a 19-hour day nobody writes a report, and the details are
already fading.

1. **At the ICP debrief, before the drive home.** The team is together, the day is
   fresh, and someone is waiting for the trucks to load anyway. The **team liaison**
   (or whoever leads the team) answers **once for the team**, not every searcher.
2. **Fallback: the front passenger on the drive home**, once there is coverage,
   by voice-to-text.
3. Everyone else adds photos and one-liners in the thread whenever they like.

Put the ask in the briefing's timeline (the depart row or the debrief row) so the
liaison knows it is coming, and post the prompt in the day's incident channel the
evening before.

## v1: a thread prompt (works today, no setup)

The SAR Duty Officer (or the liaison) posts this in the incident channel. Replies go in the thread.
Answers can be a few words each; voice-to-text is fine.

```
Debrief for the next team. Liaison: one reply for the team, before you leave the ICP if you can.
Everyone: add photos and one-liners below anytime.

1. Ground: steep? brush? snow depth and feel (crunchy / slush / ice)? water?
2. Pace: how much of your assignment did you finish, in how many hours?
3. Weather vs forecast: colder or warmer than the brief said? wind? what you wore that worked
4. Gear: what mattered, what you carried for nothing, what you wished you had
5. ICP and drive: food, water, comms (cell/Starlink/radio channel), road, fog/ice, times (left ICP, home)
6. The one thing the next team must know
7. Photos: 2 or 3, ideally with a person or object in frame for scale. Say which slope or area.
```

Seven numbered questions, so a reply can be "1. steep burn scar, 4 in. crunchy on
north faces, no water. 2. ..." and still be parsed.

## v2 options to explore (lighter for the searcher)

**Workflow Builder needs a paid Slack plan** (Slack offers nonprofit discounts). The
form below is built and tested by one person; the reaction poll and audio clip are
untried.

| Option | Searcher effort | What it gives the brief | Open questions |
|---|---|---|---|
| **Workflow Builder form** behind a link pinned (or bookmarked) in each incident channel. Mostly multiple-choice: terrain, ground (dry / muddy / water / snow types), pace (all / most / half / less of assignment), weather vs forecast (colder / as forecast / warmer), plus 2 short text fields (gear, one thing to know). Posts the answers to the channel. | One tap to open, 1:57 on a phone in the first test | Structured answers that read the same every day, so trends across days are easy to see | Answered: one workflow posts to whichever channel it is started in, so it reuses across incident channels. Photos are posted in the channel, not uploaded in the form; the post's last line asks for them, in bold, with an @mention of the liaison. Question 1 is a required checkbox confirming that the answers post to the channel. Whether someone who is not a workflow manager can feature it is untested. Guest submission is deferred. |
| **Reaction poll**: the liaison reacts to a pinned message with set emoji (e.g. ❄️ crunchy, 💧 slush, 🧊 ice) | Seconds | Two or three coarse signals | Too coarse alone; good as a supplement |
| **Audio clip** in the thread: a 60-second voice note from the liaison | Lowest for the speaker | Rich detail | Whether Slack transcribes clips on this plan is unconfirmed. Without a transcript the skill can't read it |

The form is the strongest candidate: fixed choices are fast after a long day, and
they make day-over-day comparison automatic. **The build (questions, posted message,
build steps, test results) is `references/debrief-form.md`.** Add it to each mutual aid
incident channel by featuring it when the team starts to wrap up (any member can use it from any channel), so the liaison starts it from inside that channel. How to read the posted debriefs is below.

### Reading a form debrief

A form debrief is a message that starts "Mutual Aid Debrief from <name>, <team>".
Find it by that first line, not by the sender. The sender is the workflow's name,
**Submit Mission Debrief**, and posts made before 2026-12-11 show the old name. Read
every one in the day's incident channel, then:

1. Read the photos posted that field day, in the channel or in the debrief's thread. If there are none, tell the Duty Officer so they can ask the liaison.
2. Copy the message as posted into `debriefs/<field day>.md`. Copy answers as plain text. A typed answer can carry Slack formatting, such as `_italic_`.
3. Take the field day from the incident channel's date, not the post time. A debrief posted after midnight on the drive home belongs to the day before. If the channel name has no date, use the post date and say so in the debriefs file.
4. Source each line with the submitter's first name, the team answer and the field day.
5. Skip a label that has no answer.
6. File each label under the conditions log's questions:

| Label | Conditions log question |
|---|---|
| Terrain, Ground, Depth, Refill water | 1. Ground |
| Finished | 2. Pace. The form does not ask for hours; take them from the day's check-ins. |
| Weather vs brief | 3. Weather vs forecast |
| Gear | 4. Gear |
| Road, Radio, Cell, Carrier | 5. ICP and drive |
| Next team must know | 6. The one thing (quote it) |
| Photos posted in the channel or thread | 7. Photos |

7. Tell the Duty Officer about anything that needs action, not only a log line: a vehicle problem (for Logistics), gear the next brief should add, or a new hazard. Write the same list in the mission's `CHANGELOG.md` entry.

Through the Slack connector the bold labels arrive wrapped in `*…*`. Ground and
Carrier can list several answers, separated by commas; log each one. Posts made before
2026-12-12 read `Ground: <worst>, <depth>` with no Depth label and no Carrier. If the
form's labels change, update this table.

## Where answers go: the mission's conditions log

Each reply becomes dated, sourced lines in `<mission folder>/conditions-log.md`, one
section per field day, grouped by the seven questions. Keep the source on every
line (first name, team, date) so the brief can cite "Dec 8 team" and a reader can
trace a claim. Note disagreements between teams instead of averaging them away.

Copy photos into `photos/` with the sharer and date noted in `conditions-log.md`.

When the next brief is written, the conditions log is the first input. Slack is the
fallback for anything the log missed.
