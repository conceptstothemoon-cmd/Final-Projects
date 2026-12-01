# How to download the CIM HR Checklists skill

The skill is a single file, `cim-hr-checklists.zip`. You download it from GitHub, then upload it to Claude. You don't need to unzip it.

## Step 1: Download the zip

1. Open the [Skill folder](Skill/) and click **cim-hr-checklists.zip**. This repository is public, so you don't need to sign in.
2. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM HR Checklists/Skill/` and use the `cim-hr-checklists.zip` there. Don't upload the big zip to Claude, only the small one inside it.

**About this copy:** because the repository is public, one staff member's last name was shortened to a first name ("Erik") in the step owners. The skill works the same. No employee records are in this repository, and none should ever be added.

## Step 2: Add it to Claude

1. In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. Still under **Settings → Capabilities**, find **Skills**, choose **Upload skill**, and pick `cim-hr-checklists.zip`.

## Step 3: Try it

Start a new chat and say: **"Start a hire checklist."** Use a made-up `Sample:` name the first time.

To check it works first, follow [TESTING.md](Skill/TESTING.md). For what it does and how to change its rules, see the [Skill README](Skill/README.md).
