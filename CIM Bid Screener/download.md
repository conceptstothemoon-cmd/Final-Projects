# How to download the CIM Bid Screener skill

There are two versions of the skill. Pick one: they share a name, so Claude can only have one installed at a time.

| Version | Folder | Best for |
|---|---|---|
| **Sales** | [Sales Skill](Sales%20Skill/) | The Sales department: sorting invites, drafting replies, bid specs to an Innergy opportunity file with spec requirements and RFIs, and estimate questions. See its [README](Sales%20Skill/README.md). |
| **Original** | [Skill](Skill/) | Screening with the rules in a script and a settings file, estimate questions, and win rates from a bid history file. See its [README](Skill/README.md). |

The steps below are the same for both. Each version is a single file, `cim-bid-screener.zip`, in its folder. You download it from GitHub, then upload it to Claude. You don't need to unzip it.

## Step 1: Download the zip

1. Sign in to GitHub. This repository is private, so you need to be invited to it first.
2. Open the [Sales Skill folder](Sales%20Skill/) or the [Skill folder](Skill/) and click **cim-bid-screener.zip**.
3. Click the **download icon** (the arrow pointing down, at the top right of the file view). The file saves to your Downloads folder.

Prefer to download everything? On the repository's main page, click the green **Code** button, then **Download ZIP**. Inside, open `CIM Bid Screener/Sales Skill/` (or `Skill/`) and use the `cim-bid-screener.zip` there. Don't upload the big zip to Claude, only the small one inside it.

## Step 2: Add it to Claude

1. In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. Still under **Settings → Capabilities**, find **Skills**, choose **Upload skill**, and pick `cim-bid-screener.zip`.
3. To share it with everyone at CIM, a Team owner can add it for the whole organization instead.

## Step 3: Try it

Start a new chat, paste or upload a bid invite email, and ask: **"Screen this bid invite."**

For the GC list, past estimates, and what the skill can and can't do, see the [Skill README](Skill/README.md).
