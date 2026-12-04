# How to download the CIM Quality Control plugin

The plugin is a single file, `cim-quality-control.plugin`. You download it from GitHub, then add it to the Claude desktop app. You don't need to unzip it.

## Step 1: Download the file

1. Sign in to GitHub. This repository is private, so you need to be invited to it first.
2. Open `cim-quality-control.plugin` in this folder.
3. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM Quality Tracker/` and use the `cim-quality-control.plugin` there. Add only that one file to Claude, not the big zip.

## Step 2: Add it to Claude

1. Open the Claude desktop app.
2. Add the plugin by uploading `cim-quality-control.plugin` in the app's plugin settings. If your organization manages plugins, an admin may need to upload it for everyone.

Once it's added, the `/quality-issue` command works in all conversations.

## Step 3: Try it

Start a new chat and type `/quality-issue`, or say "log a quality issue". Claude asks two quick sets of questions (project, M number, category, description, then severity and departments) and saves the issue to the shared dashboard.

To change an issue later, say "update QI-1045" or "resolve QI-1045". For what the dashboard shows, see [README.md](README.md).
