# Drive sync: where missions live and how to move them

Mission folders live in a Google Drive folder the team shares, named in
`references/team.md`. Drive is the master copy. The scripts need local files, so
each session works in a local copy and pushes every change back. Use the **Google
Drive connector**, signed in with the Duty Officer's team account. Do not use Drive
for desktop paths (`~/Library/CloudStorage/...`): macOS blocks Claude from them.

## Where

```
<missions folder from team.md>/
  <YYYY-MM> <County> <Area>/
    mission.json  CHANGELOG.md  conditions-log.md
    photos/  briefings/  sources/  debriefs/
    _history/                    superseded copies, created when first needed
```

Find the missions folder by the folder ID in `references/team.md`. If the ID is
blank or no longer resolves, search for the folder by its name and confirm the path
with the Duty Officer. If the connector cannot see it, it is signed in to the wrong
account: ask the Duty Officer to reconnect it with their team account.

## Pull (start of every session)

1. Make a working folder inside this session's scratchpad (file uploads by
   reference only work from the session's own folders):
   `<scratchpad>/missions/<mission folder name>/` with the same subfolders.
2. `search_files` with `parentId = '<mission folder id>'`, then the same for each
   subfolder. Record each file's `id` and `etag`.
3. `download_file_content` for `mission.json`, `CHANGELOG.md`, `conditions-log.md`,
   every file in `photos/`, and the newest file in `sources/` and `debriefs/`. Skip
   old briefing PDFs unless you need one.
4. Each download is saved to a file under `tool-results/` with a random name. Copy
   it into the working folder under its Drive title.

Read `CHANGELOG.md` first. If its owner line names a different Duty Officer than
the person you are working with, stop and say so before changing anything.

## Push (after every change you keep)

Never delete or trash anything in the mission folder.

- **A new file** (a new version's PDFs, a conditions pull, a debrief, a photo):
  `create_file` in the right subfolder, `base64Content` as a file reference
  (`sha256:<hex>:<absolute path>`), `disableConversionToGoogleType: true`, and the
  real MIME type (`application/json`, `text/markdown`, `application/pdf`,
  `image/jpeg`).
- **A file that already exists in Drive** (`mission.json`, `CHANGELOG.md`,
  `conditions-log.md`, or a PDF rebuilt at a version that is not shared yet). The
  connector cannot replace a file's content, so:
  1. `update_file` on the Drive copy with `parentId` = the mission's `_history`
     folder (create it if missing), `title` = `<name> <YYYY-MM-DD HHMM>.<ext>`, and
     the `etag` you recorded at pull time.
  2. `create_file` the new copy in its usual place.

  If step 1 fails on the etag, someone changed the file since your pull. Stop,
  pull again, and show the Duty Officer both versions before you push.

After a push, list the folder again and check that each new file's `fileSize`
matches the local file. A 2xx alone is not proof the right bytes arrived.

## Why not overwrite

A shared briefing must never change under a team that already has it, and two
Duty Officers on one mission must be able to see what changed. `_history/` keeps
every superseded copy with its time, the same way briefing filenames keep every
version.
