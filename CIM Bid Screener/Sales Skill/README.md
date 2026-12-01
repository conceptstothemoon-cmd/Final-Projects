# Bid Screener skill for Sales

This is the Sales department's version of the Bid Screener, packaged as a skill for Claude (claude.ai, Team plan). It replaces the Bid Screener web app for day-to-day use: everything happens in a Claude conversation, and nothing is stored on SharePoint, GitHub or any outside service. It needs no Azure, no API key and no website.

- `cim-bid-screener/` is the skill itself: one file, `SKILL.md`, with the instructions and the helper code Claude uses.
- `cim-bid-screener.zip` is the same folder zipped for upload.
- `test-files/` holds made-up invites, a GC list and estimates. See [TESTING.md](TESTING.md).

## What it does

| Job | Ask, for example | What you get |
|---|---|---|
| **1. Sort invites** | "Sort today's bid invites." | Each invite grouped as **We suggest declining**, **We suggest bid review**, **You decide** or **Not new invites**, with the GC's tier, the reason and warnings. For declines on a bid platform, it names the button to click. |
| **2. Draft replies** | "Draft the replies." | Emails ready to send or copy: decline, "we're reviewing it", ask for plans, a capacity check to Estimating, and RFIs to the architect. |
| **3. Bid specs to Innergy** | "Here's the spec book and ITB. Set this up in Innergy." | An **Innergy opportunity import file** (name, address, bid date and time, RFI date, pre-bid meeting, owner, architect, basis of award, bid notes) and a **Spec requirements and RFIs** workbook. Every value comes with the file, page and an exact quote, checked against the PDF. |
| **4. Answer questions** | "What's the average price of a nurse station?" "What tier is FRC?" | A direct answer from the invites, GC list, bid documents or Innergy estimate exports, saying what it's based on. Figures are computed from the files, never estimated. |

### How it sorts invites

| GC tier | Suggestion |
|---|---|
| Top or Mid | Bid review |
| Do Not Bid | Decline |
| Low, Watch, or on the list with no tier | You decide |
| Not on the GC list | Decline (say "new GCs should get a look" to make these "You decide") |
| Could be more than one GC, or no GC list | You decide |

Warnings point things out without changing the suggestion: due within 7 days, out of area (outside CO, WY, NE, KS, OK, NM, UT), a busy week (4 or more other bids due within 3 days), possible small scope (restroom, countertop, solid surface), Watch list, an open question about the GC, the same project from more than one GC, award round or final pricing, DD set, hard bid, no link to plans, a plain email instead of a bid platform, a bid date that has passed, or a cut-off description.

### Ground rules built in

- It never sends an email without a clear "yes", and never declines anything itself: a person clicks every decline.
- It never prices a job: Innergy prices.
- It never guesses: anything the documents don't say is "Not stated" (a blank cell in import files).
- Company information (GC list, tiers, estimate figures) stays out of emails to outside parties.

## Set it up (about 10 minutes)

1. **Turn on code execution.** In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this for the organization first.
2. **Upload the skill.** Under **Settings → Capabilities → Skills**, choose **Upload skill** and pick `cim-bid-screener.zip`. To share it with everyone in Sales, a Team owner can add it for the organization.
3. **Make a Claude Project for bids** and add these files to it so you don't upload them every time:
   - **The GC list** (.xlsx or .csv) with the columns **GC name**, **Tier** (Top, Mid, Low, Watch, Do Not Bid), and optionally **Other names** (separated by `;`), **Email domains** and **Notes**. To flag an open question about a GC, end its note with a question mark, for example "Did they pay on time on the last job?"
   - **Innergy's opportunity import template** (recommended): a blank copy of the file Innergy imports. With it, the import file matches Innergy's columns exactly. Without it, the skill uses general column names.
   - **Innergy estimate exports** (optional), for questions about past jobs.
4. **(Optional) Connect Outlook.** With the Microsoft 365 connector on, Claude can search the bid inbox (the last 2 business days unless you say otherwise). Otherwise paste the emails or attach them (.eml, .msg or PDF).

## Use it

- **Every morning:** in the bids Project, paste or attach the new invite emails and ask "Sort these invites." Then "Draft the replies" if you want them.
- **For a bid review project:** attach the spec book, invitation to bid, bid form and addenda, and ask "Set this up in Innergy." Check the details it lists, correct anything marked **Check**, then it makes the files. In Innergy, import the opportunity file in **Sales → Opportunities**, then attach the requirements file to the new opportunity.
- **Running list:** ask for a bid log and it makes a simple Excel file (Project, GC, Tier, Bid due, Suggestion, Decision, Bid review step, Notes). Keep it and attach it next time.
- **Changing a rule** (for example "give new GCs a look"): say it in the chat and it follows your version for that conversation. To make it stick, add it to the Project's instructions.

## How this compares with the other Bid Screener versions

| | This skill (Sales) | [`Skill/`](../Skill/) | [`Web App/`](../Web%20App/) |
|---|---|---|---|
| Sort invites by GC tier | Yes | Yes (rules in a script, matched to the web app on 9 test invites) | Yes |
| Draft replies | Yes | No | No |
| Bid specs to Innergy import file, requirements and RFIs | Yes | No | Yes |
| Past estimate questions | Yes | Yes | Yes |
| Win rates from a bid history file | No | Yes | No |
| Rules kept in a settings file | No (Project instructions) | Yes (`settings.json`) | Yes (Rules screen) |
| Saved decisions, bid review tracking, Accuracy tab | No (an Excel bid log instead) | No | Yes |

Both skills are named `cim-bid-screener`, so Claude can only have one of them installed at a time. Delete the old one in Settings before uploading the other.

## Limits

- Files over about 30 MB won't upload to claude.ai. Split a big spec book first, or attach just the bid and Division 06 / 12 sections.
- Scanned PDFs need OCR first (Bluebeam: Document → OCR). Without a text layer, the skill can't read or check the spec.
- Nothing is saved between chats except what you keep in the Project and the bid log.
- These are company documents: use CIM's Claude Team account, not a personal one.

## Changing it

Edit `cim-bid-screener/SKILL.md` (the instructions are at the top, the helper code at the bottom), zip the `cim-bid-screener` folder again as `cim-bid-screener.zip`, delete the old skill in Claude's Settings and upload the new zip.
