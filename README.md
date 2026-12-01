# Bid Screener as a Claude skill

This is the Bid Screener's screening rules and past-estimate questions, packaged as a skill for Claude (claude.ai, Team plan). It needs no Azure, no API key and no website. It runs on the Team seats CIM already pays for.

- `cim-bid-screener/` is the skill itself. `cim-bid-screener.zip` is the same folder zipped for upload.
- It uses the same rules as the web app. `scripts/screen.py` was checked against the web app's `screen()` and `flagsFor()` on 9 test invites, and every suggestion and warning matched.

## Set it up (about 10 minutes)

1. **Turn on code execution.** In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. **(Optional) Add the GC list now.** Fill in `cim-bid-screener/reference/gc-list.csv` (columns: GC name, Tier, Other names, Email domains, Notes, Open question) and zip the folder again. If you skip this, upload the GC list in each chat instead.
3. **Upload the skill.** Go to **Settings → Capabilities → Skills**, choose **Upload skill**, and pick `cim-bid-screener.zip`. To share it with everyone at CIM, a Team owner can add it for the organization.
4. **(Optional) Connect Microsoft 365.** Turn on the Microsoft 365 connector so Claude can open the GC list and estimates straight from SharePoint. A CIM Microsoft 365 admin approves this once.

## Use it

- **Screen invites:** start a chat and upload or paste today's invite emails (.eml, PDF or text) along with the GC list. Then ask, for example, "Screen these bid invites."
- **Past estimates:** upload Innergy estimate exports (.xlsx or .csv) and, if you have one, `estimates-index.csv` (columns: File, Project, Segment, Status, Date, GC, Notes). Then ask a question, for example "What's the average price of a nurse station?"
- **Past bids (what wins):** keep a spreadsheet of past bids using `cim-bid-screener/reference/bid-history-template.csv` (one row per bid: Project, GC, Segment, State, Award basis, Bid date, Our price, Outcome, Why). Add a row whenever a bid closes. When it's included, each screened invite gets a **History** line, for example "With Summit Ridge Builders: won 3 of 4 (75%)". This is context only: the suggestion still comes from the GC tier. You can also ask "What do our wins have in common?" or "Which GCs should change tier?"
- **Tip:** to avoid uploading the same files every time, create a Claude Project, add the GC list, bid history and estimates to it, and chat inside that project.

## What it doesn't do (still in the web app)

- Bid specs → Innergy (reading spec books)
- Bid review tracking
- The Accuracy tab
- Saving decisions: nothing is saved between chats

## Changing the rules

Edit `reference/settings.json` (home states, "due soon" days, which warnings show, and whether unlisted GCs are declined), zip the folder again, and re-upload. `reference/rules.md` explains each setting.
