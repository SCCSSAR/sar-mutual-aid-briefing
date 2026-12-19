# Writing the briefing

What goes on the page, section by section, and why. Built from a SAR Duty Officer's edits on the
briefings for a December 2026 mutual aid search (v1 draft through v7 and the close-out).
Team-specific values (team name, meet point, member numbers) come from
`references/team.md`; examples below say "the meet point" where the original named it. Every rule below came
from a specific correction; the bracketed note says which, so a later session can
tell a judgment call from a hard rule.

## Who reads it, and when

A searcher at the meet point at 0245, some of them on their first search or first mutual aid
search, many of them newly graduated from the academy. They read it once the night
before and glance at it in the truck. So:

- **Cut context the reader can't act on.** Prior teams' feedback arrives full of
  backstory (how the truck was assigned, who said what, why). Keep the fact, drop
  the story. [Duty Officer, 12-11: "The feedback has a lot of extraneous context that isn't
  necessary for this audience and vehicle."]
- **Cut the obvious.** "Other counties' teams work alongside us; the host county's IC
  runs the show" was cut as unnecessary. [v2]
- **Say what's different today, loudly.** Anything a reader would get wrong by
  assuming it's like yesterday gets a yellow highlight (`<span class="hl">`).
  Example: Sunday needed both trucks because two members lodging at staging ride
  home with the team; at 3 AM a reader assumes one truck. [Duty Officer, 12-11] A
  fact the reader needs but does not act on stays plain or bold, even when it is
  new. [12-17: highlights removed from a confirmed radios line and "No new snow or
  rain since Dec 13"]
- **Write action items as what to do, STE-tight.** "Radios were in the truck: one
  each" became "Pack 5 radios, extra batteries." Space on the page is the limit.
  [Duty Officer, 12-16]
- **Label inference as inference.** A line you reasoned to, not one a source states,
  says so ("Melt possible"). Drop the label once a team confirms it. [12-14, 12-17]
- **Write a per-day line where the days differ, a shared line where they don't.**
  Who rides up together, who lodges, who meets the team at the ICP, how many
  trucks. Check each day's line against that day's roster, not the other day's.
  [v2: Saturday's line wrongly said lodgers would "meet you at the ICP" when they
  rode up from the meet point with the team.] Trucks, radios and lodging are
  per-day facts in `vars`: confirm each with Logistics, and never carry one over
  from the day before. [12-13: the brief said both trucks while one sat at the ICP
  with the radios]
- **House style**: bottom line first, no em dashes, specific figures, every number
  with its unit, 24-hour times. Plain words; no "leverage", "robust", "seamless".

## Bottom line

Lead with **conditions and exertion**, then the day's numbers. The first mission's: strenuous,
slow, off-trail; ~7 hours of steep bushwhacking; what the last team actually covered
by the hard stop; briefing and midday temps; "you'll sweat moving and chill fast when
stopped"; total day length (**19-hour day**). [Duty Officer asked for conditions and exertion
first.]

Use what prior teams *did*, not what they planned. The Dec 8 team's pace ("one small
area quickly, then half of a much larger one by 1600") replaced an estimate.

## Timeline

Real clock times, one row each: meet point, wheels roll, arrive ICP, briefing,
on trail, hard stop, depart, home. Put gear checks on the meet-point row (radios: "one
per searcher"). End with **"home safe" on Slack with your member number** [v2]. Put the debrief ask
on the hard-stop or depart row ("Liaison posts the team's debrief in Slack before you
leave"), so the liaison expects it (`references/debrief.md`).

Work the times backward from the ICP briefing using the *real* drive time plus a
weather margin (fog, ice). The first mission moved from 0315/0330 to 0245/0300 for forecast fog.

## Weather

Four numbers in boxes: briefing, midday, hard stop, valley. Then sky, then ground
(snow depth, crust vs slush and when it turns), then new precipitation of any form
since the last field day ("No new snow or rain since Dec 13"): it changes
searchability and PoD, so every brief states it. [Duty Officer, 12-16] Then the bold line
**"Check the forecast <night before> night before you pack; forecasts change"**
with the weather.gov search term.

Cite a source only when the reader needs it to trust the line: the forecast's issue
date, a Caltrans advisory. Drop it where a reliable source is implied or adds
nothing. [Duty Officer, 12-16: struck a snow-sensor citation and "(park ranger)"]

`fetch_conditions.py` gives the hourly temps at the briefing's clock times. Re-pull
the night before a day goes out; the forecaster discussion can reverse a fog call
within hours (it did on 12-11: dense fog forecast in the morning, "decreased chances"
by noon). That reversal was a softer call than the brief, so no update went out:
over-prepared beats a stream of corrections that may reverse again. Raise only a
change that leaves the brief under-preparing the team. [Duty Officer, 12-11]

## The drive

Header carries both directions, from real returns ("4 to 4.5 hours up, 5 back").
Real times beat the router in both directions: the Dec 8 team's "ETA 8:45pm" became
10:03 pm, while the Dec 7 team drove up faster than the router's free-flow 4.5 h.

Standard bullets, kept short:
- Fog: where it starts and ends, from searcher reports and the forecaster discussion.
- Black ice: the ICP temp at arrival; shaded curves, bridges, the ICP lot.
- **Caravan rule: more than 5 searchers means two trucks.** A truck carries 5 at most,
  and 4 is the rule of thumb. Stay in sight, regroup, leave the ICP together.
  [Duty Officer, 12-09; seat count 12-11]
- The truck: what's aboard (radios, inflator, jump starter), fuel card in each glove
  box, chains and chain controls with source and date. Keep it to what the reader
  uses; "normally the UAS team's truck, newer, excellent lights" was cut. [v2] Say
  where trucks and gear are, never how to operate a truck: that is SOP and training.
  [Duty Officer, 12-14: cut a battery-switch line]
- Rotate drivers; the front passenger stays awake.

## Conditions in the field

From prior teams, with the dates: terrain, vegetation, footing, water (first mission: none),
wildlife, how easy it is to bail to a road. Point to the photo page. Include one
action line: **"If the footing feels wrong, say so and bail."**

## Wear, pack, leave home

Four groups: **Wear / Day pack / Leave at home / Vehicle bag.**
- Name team-issue clothing (the team shirt or hoody) and say "Think layers." [v2]
- Water: how much, and whether there's any at the ICP.
- "Leave at home" is as useful as "pack": the first mission's field snow was crunchy, not icy,
  so microspikes stayed home and Yaktrax were only for the icy lot. [Dec 7 team]
- The **24-hour pack stays in the truck**, for an emergency at the ICP or on the
  road. [Dec 7 team]
- Vehicle bag: full change of clothes, trash bag for wet gear, charger, dinner if
  none is served.

## The callout box

Title: **"FIRST SEARCH, OR FIRST MUTUAL AID SEARCH?"** Then, in one paragraph:
- The team line. The Duty Officer's wording, use it as written. The liaison's name comes from
  Slack or from the Duty Officer, never from a guess (see SKILL.md step 1):
  "**<Name> is our team liaison for this event.** <Who is lodging, where, which
  night; whether they ride up with you or meet you at the ICP>. If this is a first
  search or a first mutual aid search: **stay together as one <team short name> team or
  paired** unless IC needs otherwise."
  Do not label members "tenured" or rank them. [v2, Duty Officer struck it]
- Food at the ICP and in the field. Radio channel last used, "confirm at briefing".
  Sleep: "you're up around <time>; get to bed early the night before." Check in on
  Slack when you roll, arrive, leave, get home. **"Any change to people or trucks:
  call the Duty Officer."** A Slack thread post is not a call. [Duty Officer, 12-13:
  a truck held over at the ICP never reached Overhead, and the next team drove down
  with no radios]
- **Subject**: the description the requesting agency gave (age, sex, height, weight,
  hair, eyes, missing since). **Never the subject's name.**
- **Map**: on mutual aid the host county hands out the CalTopo map on scene; teams
  rarely get it ahead. Say to **download offline map layers** (Forest Service and
  topo) around the ICP coordinates before losing coverage. State what coverage
  exists (first mission: spotty Starlink at the ICP, none in the field). [Duty Officer, 12-10]

Then a separate line for **TYPE 1 (TECHNICAL RESCUE) MEMBERS**: the IC may pull you
onto a team with other counties' Type 1 members; bring Type 1 personal gear if you
choose. Say plainly which team technical kit is Type 1 only and optional.
[Duty Officer, 12-09]

## Photo page (page 2, optional to print)

Nine square tiles, 3 x 3. Pick shots that show **scale** (a searcher in frame) and
**context**; a close-up of a rock with nothing around it was replaced. [12-10]
Captions stay at two lines or the last row hits the footer. Each carries its date.
Banner: "CONDITIONS CHANGE: these photos are from <dates>... picture the work, not
plan a route." Footer credits the people who shared them, by name, with dates.

Keep photos about 800 px on the long side. The page shows each one as a centered
square, so crop a square yourself when the subject isn't centered or is small.

## Footer

"**Version N**, issued <date>. Prepared by <name>, SAR Duty Officer, with AI assistance, from the
<dates> team reports." Right side: "Questions: incident Slack channel".

## Fit

Page 1 is one page, no exceptions. When it runs over, cut words, never type size
(the team's print style). Usual cuts, in order: a sentence that repeats another
section ("pack snacks" when snacks are in the day pack), backstory, qualifiers
("extra following distance"), a duplicate source citation.

## Privacy and handling

- No phone numbers. Incident channels list them; they stay in Slack.
- First names for members, full names only in photo credits.
- Subject: description only, never the name.
- The PDF carries the team's branding and subject details: deliver it as a local file
  (SendUserFile). Never publish it as a hosted artifact or web page.
- Coordinates of the ICP are fine to send to weather and routing services; nothing
  about the subject or members is.

## Versions

Whole numbers only (v1, v2, ...). [Duty Officer, 12-11: "no minor revs, simplify things"]
Edits before the Duty Officer shares a version stay at that version. Once they say
it's shared,
the next edit bumps the version, so a shared PDF is never overwritten (filenames
carry the version). Log each round in the mission's `CHANGELOG.md`.
