# Mutual Aid Debrief: the Workflow Builder form

**Status: built and tested by one person on one team's Slack (2026-12-11).** One phone
run took 1:57. The second-person and guest checks are still open (see "Test results"
below). Workflow Builder needs a paid Slack plan.

## Why a form

After a 19-hour day nobody writes a report. A form turns the debrief into about two
minutes of taps on a phone, filled in once per team by the liaison at the ICP debrief,
before the drive home. Fixed answers also read the same every day, so the next brief
can say "Saturday's snow was slush by noon, Friday's was crunchy" without anyone
interpreting free text. The choices cover dry, muddy and wet ground as well as snow,
so the same form works on a summer wilderness search.

One required text box stays: **the one thing the next team must know.** That's where
the best intel came from on earlier mutual aid searches, and no dropdown captures it.

Photos go in the channel, not the form. The skill already reads photos from the whole
incident channel, so the form only has to remind the liaison before they submit:
question 13's hint asks for 2 or 3. A hint holds at most 125 characters. A File upload question was left out on purpose
(2026-12-11). It adds a question, and nobody has checked how an uploaded photo shows
up in the posted message. The solo test found the reason for the hint: the only photo
prompt was the post's last line, which the liaison sees after they submit.

## Where it posts

There is no channel question. The workflow posts to **the channel where it was
started**. Two ways to start it from inside the day's incident channel both post to
that channel (tested 2026-12-11):

- **The featured button.** Featuring the workflow replaces the message box with two
  buttons: **Submit Mission Debrief** and **Send a Message**. This is the one to point
  the liaison at.
- **The workflow link, posted as a message in the channel.** The link shows no start
  card. Tapping it opens a Workflow panel; then select **Start Workflow**.

Started from the link anywhere else (a DM, another channel), the debrief should land
there instead (not tested). Post the link only inside the incident channel.

## Add it to a channel

Do this in each new incident channel. You must be able to use the workflow yourself.

1. Open the incident channel.
2. Select the **Workflows** tab at the top of the channel.
3. Select **Feature workflow**.
4. Search for **Submit Mission Debrief** and select it.
5. Select **Feature**.
6. If Slack says "Not everyone in this channel can find and use this workflow", the permission is still too narrow. Select **Skip** only in a test channel. In a real incident channel, widen the permission first (see "Use it on a mission", step 1).
7. Select the **Messages** tab. Confirm that the **Submit Mission Debrief** button shows in place of the message box.

The picker lists only workflows that are not already featured in that channel.

## The form

Title: **Mutual Aid Debrief**. The workflow itself is named **Submit Mission Debrief**, because the featured button shows the workflow's name. Workflow Builder's form step has no description field;
the workflow's own description (on the start card) carries it instead:
*Answers post to this channel for everyone to read. 13 taps, about 3 minutes.*

Every answer posts as an ordinary message in the channel, where everyone in it can read it, guests included. The start card and question 1's hint both say so, so a responder knows before they type.

| # | Question (as shown) | Type | Choices | Required |
|---|---|---|---|---|
| 1 | Your team or assignment | Short answer, hint "For example: Team 3, Division B. Everything you enter posts to this channel for everyone to read." | | No |
| 2 | Toughest terrain you hit | Dropdown | Trail / Open cross-country / Brush / Thick brush or deadfall / Boulders or rock | Yes |
| 3 | Steepness | Radio Buttons | Gentle / Moderate / Steep (Type 1) | Yes |
| 4 | Worst ground conditions | Dropdown | Dry / Muddy / Water / Patchy snow / Crunchy snow / Slush / Icy / Postholing | Yes |
| 5 | Snow/water depth | Dropdown | None / Under 2 in. / 2 to 6 in. / 6 to 12 in. / Over 12 in. | Yes |
| 6 | How much of your assignment did you finish? | Radio Buttons | All of it / Most / About half / Less than half | Yes |
| 7 | Weather compared with the brief | Radio Buttons | Colder / As briefed / Warmer | Yes |
| 8 | Water sources to refill from | Radio Buttons | None / Some / Plenty | Yes |
| 9 | Radio in the field | Radio Buttons | Good / Spotty or poor | Yes |
| 10 | Cell coverage in the field | Radio Buttons | None / On ridges / Most places | Yes |
| 11 | Gear: what mattered, what you carried for nothing, what you wished you had | Paragraph | | No |
| 12 | Road and drive: fog, ice, water, debris, closures, delays | Short answer | | No |
| 13 | The one thing the next team must know | Paragraph, hint "What do you wish you had known before going out? After you submit, post 2 or 3 photos here, with a person for scale." | | Yes |

Use **Radio Buttons** for every one-pick question. Workflow Builder's "Multiple choice"
type lets a person pick more than one, and "Steep, Gentle" helps nobody.

Times (roll, arrive, leave, home safe) are not on the form: teams already post them as
Slack check-ins, and the skill reads them there.

## The message it posts

Posted to the channel where the workflow was started. Each `{…}` is a form answer,
inserted with Workflow Builder's **Insert a variable** link. The two **bold** labels
are bold set in the editor, not asterisks.

```
**Mutual Aid Debrief** from {Person who used this workflow}, {Your team or assignment}
Terrain: {Toughest terrain you hit}, {Steepness}
Ground: {Worst ground conditions}, {Snow/water depth}
Finished: {How much of your assignment did you finish?}
Weather vs brief: {Weather compared with the brief}
Refill water: {Water sources to refill from}
Radio: {Radio in the field}  |  Cell: {Cell coverage in the field}
Gear: {Gear: ...}
Road: {Road and drive: ...}
**Next team must know:** {The one thing the next team must know}
Photos: post 2 or 3 in this channel. Put a person in the frame for scale, and say which slope or area.
```

The fixed labels ("Terrain:", "Ground:", "Radio:", "Next team must know:") are what the skill reads,
so keep them exact. An optional answer left blank shows as an empty label; that's fine.
Read through the Slack connector, the bold labels come back wrapped in `*…*`.

## Build it

1. In Slack, select **More**, then **Agents & tools**, then **Workflows**.
2. Select **New**, then **Build Workflow**.
3. Select **From a link in Slack** as the trigger.
4. Add the step **Collect info in a form**.
5. Enter the form title from the section above.
6. Add questions 1 to 13 from the table, in that order. For each question, set the type, the choices and the required setting. Press Enter in a choice field to add the next choice. "Make this required" is ticked by default, so untick it for questions 1, 11 and 12.
7. Select **Preview form**. Confirm the 13 questions, their types and their required settings.
8. Save the form step. Do not pick the suggested List, Google Sheets or Channel Message step.
9. Select **Add Step**, then **Send a message to a channel**.
10. Set the channel to **Channel where the workflow was used**.
11. Delete all of the pre-filled message text. Slack fills the box with every question and answer. Use real key presses (select all, then Delete), and confirm the box is empty.
12. Type the message from the section above. Insert each `{…}` with **Insert a variable**.
13. Select the two bold labels and press Cmd+B. Do not type asterisks: Workflow Builder posts them as literal characters.
    To add a label in front of an answer that starts a line, place the cursor at the end of the line above. Press Enter, type the label, then press Delete to join the two lines. The editor moves a cursor at the start of a line to after the answer.
14. Save the step. Read the saved step on the canvas. Confirm that no pre-filled text came back.
15. Select the workflow name at the top. Set the name to **Submit Mission Debrief** and the description from the section above. The description has an 80-character limit.
    The name is the label on the channel button and the sender name on each post.
16. Select **Finish Up**.
17. Under "Who can find and use this workflow?", select **Workflow managers only** for testing.
18. Select **Publish**.
19. In the published dialog, select the test channel, tick **Feature this workflow in channel**, and select **Add to Channel**.
20. If Slack offers to widen the permission, select **Skip** while testing.

Workflow link: paste yours here. It only works inside your own workspace.

## Test it before a real search

Use a private test channel. Do not use a real incident channel: members may be paged
into those.

1. On a phone, open the test channel.
2. Start the workflow from the featured button next to the message box.
3. Fill in every question. Record the time it takes.
4. Confirm that the message posts to the test channel.
5. Post one photo in the channel.
6. Widen the permission to one other person. Ask them to submit the form from their phone.
7. Read both messages. Confirm that every label shows the correct answer.

## Test results

| Check | Result |
|---|---|
| Posts to a private channel | **Pass** (2026-12-11) |
| Every label shows the correct answer | **Pass**, desktop and phone (2026-12-11) |
| Under three minutes on a phone | **Pass**, 1:57 on the 12-question first version (2026-12-11). Not yet re-timed with 13 questions |
| Revised 13-question form: every label shows the correct answer | **Pass**, desktop (2026-12-11) |
| Bold labels render as bold | **Pass** after replacing asterisks with Cmd+B (2026-12-11) |
| A workflow manager can feature it from the channel's Workflows tab | **Pass** (2026-12-11) |
| Started from the link posted in the channel, it posts to that channel | **Pass** (2026-12-11) |
| The skill reads the posts into `conditions-log.md` | **Pass**, dry run on the test posts (2026-12-11) |
| End to end, one person: feature it from the doc steps, submit on a phone, process into a test mission folder | **Pass** (2026-12-11). About 3 minutes on the phone with the 13-question form (9:08 to 9:11 in the activity log). No photo came through the thread |
| Renaming the workflow changes the channel button at once, with no republish | **Pass** (2026-12-11). Posts made before the rename keep the old sender name |
| A member who is not the workflow's creator can start it | Not tested yet |
| A Slack guest account (for example a sheriff's coordinator) can start it | Not tested yet. Guests do not need to submit, so either result is fine. Record which. |
| A member can add the workflow to a new incident channel | Not tested yet. If only workflow managers can, the Duty Officer adds it to each mission channel. |

To time a run, open the workflow, select **Workflow Actions**, then **Activity log**, and open the run. It shows when the run started and when it posted, to the minute.

If the form ever runs over three minutes on a phone, make questions 3, 8, 9 and 10 optional.

## Use it on a mission

1. Widen the permission to everyone in the workspace (one time, after the open checks pass).
2. When you create each incident channel for the mission, feature the workflow in it (see "Add it to a channel").
3. In the brief's timeline, keep the line on the hard-stop row: "Liaison posts the team's debrief in Slack before you leave."
4. The evening before each field day, post a reminder in that day's channel. Name the liaison, and say to start the debrief from the button in that channel.
5. The next morning, the skill reads the debrief messages and the photo replies, and adds them to `conditions-log.md` (see `references/debrief.md`, "Reading a form debrief").

If an automation creates your incident channels, adding the workflow automatically
belongs in that automation, not in this form. Raise it only after the form has proved
itself on a real mission.
