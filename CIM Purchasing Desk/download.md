# How to download the CIM Purchasing Desk skill

The skill is a single file, `cim-purchasing-desk.zip`. You download it from GitHub, then upload it to Claude. You don't need to unzip it.

## Step 1: Download the zip

1. Open the [Skill folder](Skill/) and click **cim-purchasing-desk.zip**. This repository is public, so you don't need to sign in.
2. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM Purchasing Desk/Skill/` and use the `cim-purchasing-desk.zip` there. Don't upload the big zip to Claude, only the small one inside it.

**About this copy:** because the repository is public, CIM's supplier account numbers, supplier rep names, a supplier email address and Jim's last name were taken out of it. The skill works the same without them. If you have the original `cim-purchasing-desk.skill` file, you can upload that instead. Keep it off GitHub.

## Step 2: Add it to Claude

1. In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. Still under **Settings → Capabilities**, find **Skills**, choose **Upload skill**, and pick `cim-purchasing-desk.zip`.
3. Make a Claude Project called **Purchasing** and add Jim's rules, vendor terms and an Innergy materials export to it. The [Skill README](Skill/README.md) explains each file.

## Step 3: Try it

Start a new chat in the Purchasing project, upload this week's supplier price documents, and ask: **"Run the price review."**

To check it works first, follow [TESTING.md](Skill/TESTING.md).
