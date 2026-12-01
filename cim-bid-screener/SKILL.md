---
name: cim-bid-screener
description: Screens bid invitations for Concepts in Millwork (CIM) and answers questions about CIM's past Innergy estimates. Use when someone shares or pastes a bid invite email, a BuildingConnected, SmartBid or Procore invite, or an invitation-to-bid PDF and asks whether to bid, to screen it or to sort today's invites. Also use for questions about past estimates or bids, such as the average price of nurse stations, cost per exam room, plastic laminate cabinet price per LF, what a GC's tier is, CIM's win rate with a GC, or what CIM's won bids have in common.
---

# CIM Bid Screener

Concepts in Millwork (CIM) is a commercial architectural millwork subcontractor in Colorado Springs, Colorado. This skill does two jobs:

1. **Screen bid invites.** Each invite gets a suggestion (Suggest bid review, You decide, Suggest decline, or Not a bid invite) based on the GC's tier, plus warnings worth a look.
2. **Answer questions from past estimates.** It uses Innergy estimate exports.

A person makes every decision. Never send, reply to or decline anything with a GC. Only suggest.

The rules live in `scripts/screen.py` and `reference/settings.json`. Always run the script and report what it says. Do not screen by judgment, and do not change a suggestion. If you think a suggestion is wrong, say so separately and say why.

## Where the data comes from

Look for these files in the conversation's uploads, usually `/mnt/user-data/uploads`. If the Microsoft 365 connector is on and the file is in SharePoint, fetch it from there and save it into the working folder.

- **GC list:** a .csv or .xlsx with the columns `GC name, Tier, Other names, Email domains, Notes, Open question`. Tiers are Top, Mid, Low, Watch and Do Not Bid. Other names are separated by `;`. If no GC list is uploaded, the script uses `reference/gc-list.csv` from this skill. If that file is empty too, every invite comes back "You decide", so ask for the GC list.
- **Estimates:** Innergy estimate exports (.xlsx or .csv, with Name and Grand Total Price columns). An optional `estimates-index.csv` (`File, Project, Segment, Status, Date, GC, Notes`) adds the project name, segment, status (Budget, Bid submitted, Won, Lost, Not bid) and date for each file.

- **Bid history (optional):** a .csv or .xlsx of past bids, one row per bid, with the columns `Project, GC, Segment, State, Award basis, Bid date, Our price, Outcome, Why` (template: `reference/bid-history-template.csv`). Outcome is Won, Lost, Declined or Pending. `estimates-index.csv` also works as a history file, because it has GC, Segment and Status.

If a file you need is missing, ask for it. Never make up a GC tier, a price or a date.

## Job 1: Screen bid invites

1. **Read each invite.** It might be pasted text, an .eml file, a PDF or a screenshot. Pull out these facts and nothing else. Do not decide whether to bid at this step. Never guess a date, address or dollar value: use `""` when the invite doesn't say.
   - The GC is the general contractor sending the invite, not the owner, architect or bid platform.
   - BuildingConnected emails read "Name from GC has invited you to bid". SmartBid emails read "GC is inviting you". Procore emails read "GC has invited you to bid".
   - If the GC is never named in a sentence, take it from the sender's company, email domain or signature.
   - Pick segment, award and bidType from the lists in `reference/settings.json`. "For Award" in a title means bidType Award.

   Write the invites to `invites.json` as a list of objects like this:

   ```json
   {"emailType":"New invite|Addendum|Date change|Reminder|Q&A|Award notice|Other",
    "project":"","gcText":"","platform":"BuildingConnected|SmartBid|Procore|Direct email|Other",
    "received":"YYYY-MM-DD","due":"YYYY-MM-DD","dueTime":"","location":"street, city, ST zip",
    "package":"","stage":"e.g. DD, 50% CD, 100% CD","trade":"","owner":"",
    "contactName":"","contactEmail":"","description":"one or two sentences, only what the invite says",
    "stated":0,"segment":"","award":"","bidType":"","hasRfpLink":true,
    "extraFlags":["short notes such as 'Description cut off' or 'Final bid round: possible rebid'"]}
   ```

   Use the two-letter state abbreviation in `location` (for example `Pueblo, CO 81003`). The out-of-area check needs it. Screen all of the day's invites in one run, because two checks compare invites with each other: same project from another GC, and too many bids due the same week.

2. **Run the rules:**

   ```bash
   python3 scripts/screen.py invites.json --gcs <GC list file> [--history <bid history file>]
   ```

   Whenever a bid history file is available, add `--history`. Add `--json` if you need the raw results.

3. **Report the results.** Group invites by suggestion: bid review first, then You decide, then decline, then not an invite. For each invite, show the project, the GC and tier, the bid due date, the suggestion with its "why", the warnings, and the History line when there is one. Keep it short. Then list anything that needs a person, such as GCs not on the list and open questions.

   History is **context only**. Never change or soften a suggestion because of it, for example "declined, but you've won with them, so maybe bid." Report the suggestion as the script gave it and the history beside it. Repeat "small sample" whenever the script says it.

### What the rules are

These are summarized here so you can explain them. The script is what decides.

- Top or Mid tier: suggest bid review.
- Low, Watch, or on the list without a tier: You decide.
- Do Not Bid: suggest decline.
- Not on the GC list: suggest decline. This is set by `unlisted` in `settings.json`; set it to `look` to make these "You decide" instead.
- Anything other than a new invite (addendum, reminder, date change): Not a bid invite.
- Warnings are listed in `reference/rules.md`.

## Job 2: Questions about past estimates

Use `scripts/estimates.py` and answer only from what it returns. Start with `list` so you know which estimates are loaded.

```bash
python3 scripts/estimates.py list <files or folder> [--index estimates-index.csv]
python3 scripts/estimates.py rooms <files> --room-type "NURSE STATION"
python3 scripts/estimates.py summarize <files> --family "Plastic laminate" --category "Cabinets and casework" --uom LF
python3 scripts/estimates.py summarize <files> --status Won --group-by category
```

- Item names look like "PL-1 Base cabinet with 2 doors". PL is plastic laminate, SS is solid surface, QZ is quartz, MB is metal, WD is wood, WV is wood veneer and GL is glass.
- Rooms are the estimate's Location column, for example "263 EXAM". `--room-type` ignores the room number.
- Per-unit prices only make sense within one unit. If the results mix LF, SF and EA, filter with `--uom`.
- When the question asks for an average, start the answer with the average from the script, then give the median and the range (min to max).
- In every answer, say how many estimates and lines the figure is based on, and which projects. Say so when the sample is small (fewer than 3 estimates).
- If no lines match, say so and suggest a broader filter. Never estimate a number yourself.

## Job 3: What wins for CIM (bid history)

Use this for questions like "What do our wins have in common?", "What's our win rate with Summit Ridge?", "Do we win hard bids?" or "Which GCs should change tier?"

```bash
python3 scripts/history.py summary <bid history file> --gcs <GC list file> --by gc
python3 scripts/history.py summary <bid history file> --by segment    # or: state, award, size, year
```

- Win rate is won / (won + lost). Declined bids are counted separately.
- For "what do our wins have in common", run `--by` for gc, segment, award and size. Report the clearest differences, such as the highest and lowest win rates with at least 3 decided bids. Also summarize the `why_notes` in a sentence or two.
- `tier_hints` lists GCs whose results don't fit their tier. Present them as things to review, for example "Prairie Wind is Low but CIM won 3 of 4: consider a higher tier." Never change the GC list yourself.
- Groups marked `small_sample` have fewer than 3 won-or-lost bids. Say so, and don't draw conclusions from them.
- When someone wants to add a bid to the history, write out the new row (in the template's columns) and give them the updated file to download. Remind them to save it where they keep the history (the Claude Project or SharePoint), because nothing is kept between chats otherwise.

## Questions about GCs

Read the GC list and answer from it: tier, other names, notes and open question. If a GC isn't on the list, say so.

## Not covered

- Reading spec books for Innergy, bid review tracking and the Accuracy tab stay in the Bid Screener web app.
- Nothing is saved between conversations except the files people upload. To change a tier, update the GC list file.
