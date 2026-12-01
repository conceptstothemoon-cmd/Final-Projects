# How to download the CIM Spec Desk skill

The skill is a single file, `spec-desk.zip`. You download it from GitHub, then upload it to Claude. You don't need to unzip it.

## Step 1: Download the zip

1. Sign in to GitHub. This repository is private, so you need to be invited to it first.
2. Open the [Skill folder](Skill/) and click **spec-desk.zip**.
3. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM Spec Desk/Skill/` and use the `spec-desk.zip` there. Don't upload the big zip to Claude, only the small one inside it.

## Step 2: Add it to Claude

1. In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. Still under **Settings → Capabilities**, find **Skills**, choose **Upload skill**, and pick `spec-desk.zip`.
3. To share it with everyone at CIM, a Team owner can add it for the whole organization instead.

In Claude Code, unzip it into your skills folder instead: `unzip spec-desk.zip -d ~/.claude/skills/`

## Step 3: Try it

Start a new chat, upload a spec book and a proposal or contract, and ask: **"Compare section 06 41 16 against this proposal."**

For everything the skill can do, see the [Skill README](Skill/README.md). To check it works, follow [TESTING.md](Skill/TESTING.md).
