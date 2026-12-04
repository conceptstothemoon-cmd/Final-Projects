# How to download and use the CIM Quality Issue skill

The skill is a single file, `quality-issue.zip`. You download it from GitHub, then upload it to Claude. You don't need to unzip it.

## Step 1: Download the zip

1. Sign in to GitHub. This repository is private, so you need to be invited to it first.
2. Open `quality-issue.zip` in this folder.
3. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM Quality Tracker/` and use the `quality-issue.zip` there. Upload only that small zip to Claude, not the big one.

## Step 2: Add it to Claude

1. In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. Still under **Settings → Capabilities**, find **Skills**, choose **Upload skill**, and pick `quality-issue.zip`.
3. **To share it with everyone at Concepts in Millwork,** a Team owner adds the skill for the organization instead of each person uploading it.

## Step 3: Make sure people can open the dashboard

The skill saves issues to the shared QC dashboard (the link is in `skills/quality-issue/references/dashboard-info.md`). Whoever owns that dashboard must share it with the whole organization, or other people's issues won't save. This is a one-time step.

## Step 4: Use it

Start a new chat and say **"log a quality issue"** (or `/quality-issue`). Claude asks two quick sets of questions (project, M number, category, description, then severity and departments), then saves the issue to the dashboard with the next ID, like QI-1001.

To change an issue later, say "update QI-1045" or "resolve QI-1045".

For what the dashboard shows, see [README.md](README.md). The original Claude desktop plugin version is also here as `cim-quality-control.plugin`.
