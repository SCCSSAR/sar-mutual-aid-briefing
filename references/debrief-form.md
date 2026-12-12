# Mutual Aid Debrief: the Workflow Builder form

**Status: draft, not built.** A SAR Duty Officer builds and tests it in the team's Slack.
Workflow Builder needs a paid Slack plan. Nothing below has been tried in production yet.

## Why a form

After a 19-hour day nobody writes a report. A form turns the debrief into about two
minutes of taps on a phone, filled in once per team by the liaison at the ICP debrief,
before the drive home. Fixed answers also read the same every day, so the next brief
can say "Saturday's snow was slush by noon, Friday's was crunchy" without anyone
interpreting free text.

One required text box stays: **the one thing the next team must know.** That's where
the best intel came from on earlier mutual aid searches, and no dropdown captures it.

Photos stay in the thread. Slack's documentation lists no photo-upload question type,
so the posted message asks for them as replies.

## The form

Title: **Mutual Aid Debrief**
Description: *One per team, filled in by the liaison before you leave the ICP. Two minutes. The next team's brief is built from this.*

| # | Question (as shown) | Type | Choices | Required |
|---|---|---|---|---|
| 1 | Incident channel | Slack channel | (picker) | Yes |
| 2 | Your team or assignment | Short answer | e.g. "Team 3, Division B" | No |
| 3 | Hardest travel you hit | Dropdown | Trail / Open cross-country / Brush / Thick brush or deadfall / Boulders or rock | Yes |
| 4 | Steepness | Multiple choice | Gentle / Moderate / Steep / Hands needed | Yes |
| 5 | Snow underfoot | Dropdown | None / Patchy / Crunchy / Slush / Icy / Postholing | Yes |
| 6 | Snow depth | Dropdown | None / Under 2 in. / 2 to 6 in. / 6 to 12 in. / Over 12 in. | Yes |
| 7 | How much of your assignment did you finish? | Multiple choice | All of it / Most / About half / Less than half | Yes |
| 8 | Weather compared with the brief | Multiple choice | Colder / As briefed / Warmer | Yes |
| 9 | Water in the field | Multiple choice | None / Some / Plenty | Yes |
| 10 | Comms in the field | Multiple choice | Radio only / Cell on ridges / Cell most places | Yes |
| 11 | Gear: what mattered, what you carried for nothing, what you wished you had | Long answer | | No |
| 12 | Road and drive: fog, ice, closures, delays | Short answer | | No |
| 13 | The one thing the next team must know | Long answer | | Yes |

Nine taps, one pick, one sentence. The three optional boxes are there for a liaison
who has more to say.

Times (roll, arrive, leave, home safe) are not on the form: teams already post them as
Slack check-ins, and the skill reads them there.

## The message it posts

Posted to the channel from question 1. Each `{…}` is a form answer, inserted with
Workflow Builder's variable picker.

```
*Mutual Aid Debrief* from {Person who used this workflow}, {Your team or assignment}
Travel: {Hardest travel you hit}, {Steepness}
Snow: {Snow underfoot}, {Snow depth}
Finished: {How much of your assignment did you finish?}
Weather vs brief: {Weather compared with the brief}
Water: {Water in the field}  |  Comms: {Comms in the field}
Gear: {Gear: ...}
Road: {Road and drive: ...}
*Next team must know:* {The one thing the next team must know}
:camera: Reply in this thread with 2 or 3 photos. Put a person in the frame for scale, and say which slope or area.
```

The fixed labels ("Travel:", "Snow:", "Next team must know:") are what the skill reads,
so keep them exact. An optional answer left blank shows as an empty label; that's fine.

## Build it

1. In Slack, open **Tools**, then **Workflows**.
2. Select **New Workflow**, then **Build Workflow**.
3. Select **Starts from a link in Slack** as the trigger.
4. Name the workflow **Mutual Aid Debrief**.
5. Add the step **Collect info in a form**.
6. Enter the form title and the description from the section above.
7. Add questions 1 to 13 from the table, in that order.
8. For each question, set the type, the choices, and the required setting from the table.
9. Set who receives the form to the person who used the workflow. The exact menu wording can differ; pick the option that sends the form to whoever tapped the link.
10. Add the step **Send a message to a channel**.
11. Set the channel to the answer to question 1. Use the variable picker to select it.
12. Paste the message text from the section above.
13. Replace each `{…}` with the matching form answer from the variable picker.
14. If you want a running log, add a Google Sheets step that adds one row per response. Put one answer in each column.
15. Select **Finish up**.
16. Set who can use the workflow to everyone in the workspace.
17. Publish the workflow.
18. Copy the workflow link from the Automations list.
19. Paste the link into this file under "Workflow link" below.

Workflow link: _not built yet_

## Test it before a real search

Use a private test channel with two or three people. Do not use a real incident
channel: members are paged into those.

1. Add the workflow link to the test channel's bookmarks bar.
2. On an iPhone, start the workflow from the bookmark.
3. Fill in every question. Record the time it takes.
4. Confirm that the message posts to the test channel.
5. Reply in the thread with one photo.
6. Ask a second person to submit the form from a different phone.
7. Read both messages. Confirm that every label shows the correct answer.

Check these results and record them here:

- **The workflow posts to a private channel.** If it does not, post to one shared
  channel for all debriefs instead, and keep question 1 so each message names its
  incident.
- **The form takes under three minutes on a phone.** If it does not, make questions
  4, 9 and 10 optional.
- **A member who is not the workflow's creator can start it.**
- **A Slack guest account (for example a sheriff's coordinator) can or cannot start it.** Guests do
  not need to submit, so either result is acceptable. Record which.
- **The Google Sheet row appears**, if you added step 14.

## Use it on a mission

1. When you create each incident channel for the mission, add the workflow link to the channel's bookmarks bar.
2. In the brief's timeline, keep the line on the hard-stop row: "Liaison posts the team's debrief in Slack before you leave."
3. The evening before each field day, post a reminder in that day's channel. Name the liaison.
4. The next morning, the skill reads the debrief messages and the photo replies, and adds them to `conditions-log.md`.

If an automation creates your incident channels, adding the bookmark automatically
belongs in that automation, not in this form. Raise it only after the form has proved
itself on a real mission.
