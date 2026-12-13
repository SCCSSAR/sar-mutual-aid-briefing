# Mutual Aid Debrief: the Workflow Builder form

**Status: built and tested on one team's Slack (2026-12-11), by its builder and a second
person, and open to every member of the workspace.** Runs take about 3 to 4 minutes
(see "Test results" below). Guest submission is not needed for now (Duty Officer, 2026-12-11), so the guest check is deferred, not open. Workflow Builder needs a paid Slack plan.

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
incident channel, so the post only has to ask for them. Its last line does: **Photos:**
in bold, then an @mention of the liaison, asking for 2 or 3 in the channel. That reaches them right
after they submit, in the channel where the photos go. A hint under the last question asked
first, and the second-person test (2026-12-11) showed nobody reads hint text. A File
upload question was left out on purpose: it adds a question, and nobody has checked how
an uploaded photo shows up in the posted message.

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

Do this in each new incident channel. The liaison gets a **Submit Mission Debrief**
button in place of the message box, so they never need a link.

The channel's **Workflows** tab is easy to misread. It has two lists, and a workflow
in either list shows as the same card with a play button. Only the **featured** list
puts the button next to the message box. A **bookmarked** workflow looks the same on
the tab and does nothing for the liaison.

Before you start, make sure the channel can use the workflow (see "Use it on a
mission", step 1).

1. Open the incident channel.
2. Select the **Workflows** tab at the top of the channel.
3. Do not select the play button on any card. It starts a debrief, and a debrief you submit posts to the channel for everyone to read.
4. Find **Submit Mission Debrief** on the tab.
   - If it is under **Featured workflows**, go to step 7.
   - If it is under **Bookmarked workflows**, select **⋮** on its card, then **Feature workflow**. Go to step 6.
   - If it is not on the tab, select **Feature Workflow**. Search for **Submit Mission Debrief** and select it. Select **Feature**.
5. If Slack says "Not everyone in this channel can find and use this workflow", do not select **Skip**. Select **Cancel**, add the channel to the workflow's permission, and start again. Select **Skip** only in a test channel.
6. Confirm that **Submit Mission Debrief** now shows under **Featured workflows**.
7. Select the **Messages** tab. Confirm that two buttons show in place of the message box: **Submit Mission Debrief** and **Send a Message**.

If step 7 shows a normal message box, the workflow is not featured. Go back to step 2.

The Feature Workflow search lists only workflows that are not already featured in that channel.

## The form

Title: **Mutual Aid Debrief**. The workflow itself is named **Submit Mission Debrief**, because the featured button shows the workflow's name. Workflow Builder's form step has no description field;
the workflow's own description (on the start card) carries it instead:
*Answers post to this channel for everyone to read. 14 taps, about 3 minutes.*

Every answer posts as an ordinary message in the channel, where everyone in it can read it, guests included. The start card says so, and question 1 is a required "I understand" checkbox, so a responder cannot submit without reading it. Hint text alone was not enough: in the second-person test the responder missed two hints and only learned from the post that everyone could read it.

| # | Question (as shown) | Type | Choices | Required |
|---|---|---|---|---|
| 1 | Your answers post to this channel, and everyone in it can read them. | Checkboxes | I understand | Yes |
| 2 | Your team or assignment | Short answer, hint "For example: Team 3, Division B." | | No |
| 3 | Toughest terrain you hit | Dropdown | Trail / Open cross-country / Brush / Thick brush or deadfall / Boulders or rock | Yes |
| 4 | Steepness | Radio Buttons | Gentle / Moderate / Steep (Type 1) | Yes |
| 5 | Ground conditions you hit (pick all) | Checkboxes | Dry / Muddy / Water / Patchy snow / Crunchy snow / Slush / Icy / Postholing / Snow hiding brush or holes | Yes |
| 6 | Snow/water depth | Dropdown | None / Under 2 in. / 2 to 6 in. / 6 to 12 in. / Over 12 in. / Unknown (snow over brush) | Yes |
| 7 | How much of your assignment did you finish? | Radio Buttons | All of it / Most / About half / Less than half | Yes |
| 8 | Weather compared with the brief | Radio Buttons | Colder / As briefed / Warmer | Yes |
| 9 | Water sources to refill from | Radio Buttons | None / Some / Plenty | Yes |
| 10 | Radio reception in the field | Radio Buttons | Good / Spotty or poor | Yes |
| 11 | Cell coverage in the field | Radio Buttons | None / On ridges / Most places | Yes |
| 12 | Carriers with any signal | Checkboxes | Verizon / AT&T / T-Mobile / Other | No |
| 13 | Gear: what mattered, what you carried for nothing, what you wished you had | Paragraph | | No |
| 14 | Road and drive: fog, ice, water, debris, closures, delays | Short answer | | No |
| 15 | The one thing the next team must know | Paragraph, hint "What do you wish you had known before going out?" | | Yes |

Use **Radio Buttons** for every one-pick question, and **Checkboxes** for the two
pick-all questions (5 and 12). Both show every choice on the phone, one tap each.
Workflow Builder's "Multiple choice" type also allows several picks but hides them in a
dropdown, and a one-pick question that allows several helps nobody: "Steep, Gentle".

Ground is pick-all because a team rarely meets one condition all day: ice in the shade,
slush in the sun. "Snow hiding brush or holes", with the depth "Unknown (snow over
brush)", covers ground where nobody can see how deep it is and every step risks an
ankle. Carriers is optional and pick-all because coverage depends on the carrier: on one
field day a searcher had patchy signal on one carrier where others had none on another,
and a single "Cell: None" hid it. [Field team, 2026-12-12 form feedback]

Times (roll, arrive, leave, home safe) are not on the form: teams already post them as
Slack check-ins, and the skill reads them there.

## The message it posts

Posted to the channel where the workflow was started. Each `{…}` is a form answer,
inserted with Workflow Builder's **Insert a variable** link. The three **bold** labels
are bold set in the editor, not asterisks. To bold a label, type it, select it, then
press Cmd+B (Ctrl+B on Windows); toggling bold before you type does not stick.

```
**Mutual Aid Debrief** from {Person who used this workflow}, {Your team or assignment}
Terrain: {Toughest terrain you hit}, {Steepness}
Ground: {Ground conditions you hit (pick all)}  |  Depth: {Snow/water depth}
Finished: {How much of your assignment did you finish?}
Weather vs brief: {Weather compared with the brief}
Refill water: {Water sources to refill from}
Radio: {Radio reception in the field}  |  Cell: {Cell coverage in the field}  |  Carrier: {Carriers with any signal}
Gear: {Gear: ...}
Road: {Road and drive: ...}
**Next team must know:** {The one thing the next team must know}
**Photos:** {Person who used this workflow}, post 2 or 3 in this channel for the debrief. Ideally a picture with a person or object in the frame for scale, and say which slope or area.
```

The fixed labels ("Terrain:", "Ground:", "Radio:", "Next team must know:") are what the skill reads,
so keep them exact. An optional answer left blank shows as an empty label; that's fine.
Read through the Slack connector, the bold labels come back wrapped in `*…*`.
A pick-all answer posts its choices joined by commas: `Ground: Icy, Postholing  |  Depth: 2 to 6 in.`

If you later change a question's type (for example Dropdown to Checkboxes), its variable
in the message turns red and the step shows **Needs attention**. Select the variable,
then **Update this variable**. Every edit stays a draft until you select **Publish
Changes**; the workflow link does not change, so bookmarks and the featured button keep
working.

## Build it

1. In Slack, select **More**, then **Agents & tools**, then **Workflows**.
2. Select **New**, then **Build Workflow**.
3. Select **From a link in Slack** as the trigger.
4. Add the step **Collect info in a form**.
5. Enter the form title from the section above.
6. Add questions 1 to 15 from the table, in that order. For each question, set the type, the choices and the required setting. Press Enter in a choice field to add the next choice. "Make this required" is ticked by default, so untick it for questions 2, 12, 13 and 14.
7. Select **Preview form**. Confirm the 15 questions, their types and their required settings.
8. Save the form step. Do not pick the suggested List, Google Sheets or Channel Message step.
9. Select **Add Step**, then **Send a message to a channel**.
10. Set the channel to **Channel where the workflow was used**.
11. Delete all of the pre-filled message text. Slack fills the box with every question and answer. Use real key presses (select all, then Delete), and confirm the box is empty.
12. Type the message from the section above. Insert each `{…}` with **Insert a variable**.
13. Select the three bold labels and press Cmd+B. Do not type asterisks: Workflow Builder posts them as literal characters.
    To add a label in front of an answer that starts a line, place the cursor at the end of the line above. Press Enter, type the label, then press Delete to join the two lines. The editor moves a cursor at the start of a line to after the answer.
14. Save the step. Read the saved step on the canvas. Confirm that no pre-filled text came back.
15. Select the workflow name at the top. Set the name to **Submit Mission Debrief** and the description from the section above. The description has an 80-character limit.
    The name is the label on the channel button and the sender name on each post.
   Select **Upload** and choose `assets/debrief-form-icon.png` (a green clipboard), then **Save** on the crop. Slack takes only an uploaded JPEG, PNG or GIF here, not an emoji. The icon shows on the Workflows tab and beside each post, so it has to read at avatar size. The change applies at once, with no republish.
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
| 15-question form (pick-all ground, unknown depth, carriers): every label shows the correct answer | **Pass**, desktop (2026-12-12): `Ground: Icy, Postholing, Snow hiding brush or holes  \|  Depth: Unknown (snow over brush)` and `Carrier: Verizon, T-Mobile`. Not yet timed on a phone |
| Bold labels render as bold | **Pass** after replacing asterisks with Cmd+B (2026-12-11) |
| A workflow manager can feature it from the channel's Workflows tab | **Pass** (2026-12-11) |
| Feature or bookmark it from the Slack phone app | **Not found** (2026-12-11). Use a computer. From a phone, post the workflow link in the channel instead |
| Started from the link posted in the channel, it posts to that channel | **Pass** (2026-12-11) |
| The skill reads the posts into `conditions-log.md` | **Pass**, dry run on the test posts (2026-12-11) |
| End to end, one person: feature it from the doc steps, submit on a phone, process into a test mission folder | **Pass** (2026-12-11). About 3 minutes on the phone with the 13-question form (9:08 to 9:11 in the activity log). No photo came through the thread |
| Renaming the workflow changes the channel button at once, with no republish | **Pass** (2026-12-11). Posts made before the rename keep the old sender name |
| A non-manager submits it in a channel on the permission list | **Pass** (2026-12-11). About 2 minutes. Found the button from a one-line pointer. Posted no photo, and did not mark the post as a test |
| A responder knows the answers are public before submitting | **Fail** with hint text only (2026-12-11): the second-person tester missed both hints. Fixed by a required "I understand" checkbox as question 1 |
| Consent checkbox: a responder submits with it, and it stays out of the post | **Pass** (2026-12-11), second-person run. About 4 minutes (10:04 to 10:08 in the activity log) with real typed answers in three text fields |
| The skill finds a photo posted in the channel that day | **Pass** (2026-12-11). The only photo was posted by a different person before the debrief, so it was logged under the field day, not the responder. A responder posting photos after submitting is still untested |
| A responder understands the photo request | **Reworded** (2026-12-12) after the first real debrief: the submitter read "post 2 or 3 here now" as a form question they had missed. The ask now says where ("in this channel for the debrief") and softens the scale rule ("Ideally … a person or object"). Desktop post **Pass** (2026-12-12); not yet seen by a responder |
| A responder sees the photo request | **Fail** as a hint under the last question (2026-12-11): missed on desktop. Moved to the post's last line, bold, with an @mention: **Pass** on desktop (2026-12-11), "seemed obvious". About 3 minutes. Whether the mention notifies someone else, and the phone view, are untested |
| A member who is not the workflow's creator can start it | Not tested yet |
| A Slack guest account (for example a sheriff's coordinator) can start it | Not tested yet. Guests do not need to submit, so either result is fine. Record which. |
| A member can add the workflow to a new incident channel | Not tested yet. If only workflow managers can, the Duty Officer adds it to each mission channel. |

To time a run, open the workflow, select **Workflow Actions**, then **Activity log**, and open the run. It shows when the run started and when it posted, to the minute.

If the form ever runs over three minutes on a phone, make questions 4, 9, 10 and 11 optional.

## Use it on a mission

1. Check the permission once. Open the workflow, select **Workflow Actions**, then **Permissions**. "Who can find and use this workflow?" is set to **Everyone internal in** the workspace (set 2026-12-11), so any member can start it from any channel, and no channel needs adding. "Also include connected, external organizations" stays unticked. "Internal" may leave out guests, which is fine for now: guest submission is not needed. The other choice, **Workflow managers, plus specific people, channels, and workspaces**, needs each incident channel added by hand, and was used only for the first tests.
2. The evening before, bookmark the workflow in that day's channel; a bookmark does not change the message box. Feature it from the bookmark when the team says it is wrapping up or leaving Staging, not before (see "Add it to a channel"). Featuring replaces the message box for everyone in the channel, so an early feature puts the button in the way of the day's traffic. The button appearing is also the team's cue to debrief. [Duty Officer, 2026-12-11: feature it "until the team indicates they are wrapping up / leaving Staging."] If no workflow manager is free at that moment, post the workflow link in the channel instead; it posts to the same channel.
3. In the brief's timeline, keep the line on the hard-stop row: "Liaison posts the team's debrief in Slack before you leave."
4. The evening before each field day, post a reminder in that day's channel. Name the liaison, and say a **Submit Mission Debrief** button appears in the channel when the team starts to wrap up.
5. The same evening, the skill reads the debrief messages and the photo replies, and adds them to `conditions-log.md` (see `references/debrief.md`, "Reading a form debrief"). If they change the next day's brief, it makes a new version and a "What changed" note for the Duty Officer to post in the next day's channel.

If an automation creates your incident channels, adding the workflow automatically
belongs in that automation, not in this form. Raise it only after the form has proved
itself on a real mission.
