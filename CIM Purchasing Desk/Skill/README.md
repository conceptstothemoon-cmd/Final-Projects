# Purchasing Desk as a Claude skill

A weekly purchasing assistant for Jim in Purchasing at Concepts in Millwork (CIM). It reads supplier price documents, checks them, asks Jim one decision per document, and builds an Innergy cost-update file and supplier question emails. It also looks up prices and builds a buying list that combines jobs. It runs in claude.ai with no Azure, no API key and no website.

- `cim-purchasing-desk/` is the skill itself. `cim-purchasing-desk.zip` is the same folder zipped for upload.
- `test-files/` holds made-up prices, an Innergy export, job needs and vendor terms. See [TESTING.md](TESTING.md).
- **This copy is cleaned for a public repository:** CIM's supplier account numbers, supplier rep names, a supplier email address and Jim's last name were removed. Supplier terms and the notes on each vendor's documents are still in it.

## What it does

| Ask, for example | What you get |
|---|---|
| **"Run the price review"** with this week's supplier documents | A two-line summary, one decision per document with numbered choices, then an **Innergy cost-update file** (Excel, plus the same Import sheet as a CSV), supplier question emails for anything flagged or held, and this week's approved prices to keep as next week's baseline |
| **"What's Wurth charging for the Cliptop 110 hinge?"** | The price, unit, vendor, document and date, compared with Innergy's cost when an export is available. Several vendors or dates are listed newest first |
| **"Here's what the next jobs need. What should I order?"** | A **buying list** by vendor: what to order, by when, and what combining jobs saves in freight and minimum-order charges. It also flags late orders and partial boxes |

### Documents it reads

Contract price lists, distributor price books, Excel price sheets, price increase notices, rep emails, quotes and invoices. `references/document-types.md` describes each kind and the layouts of CIM's regular vendors: Wurth Louis and Company, Hallmark Building Supplies (Corian), Soudal / BOSS Products, National Wood Products (Formica), and Sugatsune through Wurth.

### What the checks catch

- A size priced far below the next smaller size, a common sign of a typo (a $1.61 slide between $15 ones)
- A unit that doesn't fit the item, such as a 5-gallon pail priced per quart
- Bigger containers that cost less per gallon
- Changes against Innergy or earlier documents: under the auto-approve limit, between the limits, over the hold limit, and decreases
- Big drops that may be a unit change, prices with no unit, part numbers listed twice

### Increase notices

For notices that give percentages or per-square-foot adders (Formica, Sugatsune), it works out new costs from the current Innergy costs and shows old and new side by side. This needs an Innergy materials export. Without one, it lists which items the increase applies to and asks for the export.

## Ground rules built in

- It never invents a price, discount, freight charge or part number, and says which document and date every price came from.
- It never sends an email, places an order or changes Innergy. It drafts; Jim sends and uploads.
- It asks instead of guessing when a document is unclear.
- One decision per document, not one per price, so a week's review takes about 10 minutes.

## Set it up (about 15 minutes)

1. **Turn on code execution.** In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this first.
2. **Upload the skill.** Under **Settings → Capabilities → Skills**, choose **Upload skill** and pick `cim-purchasing-desk.zip`.
3. **Make a Claude Project called "Purchasing"** and add these files to it:

   | File | What it holds | If it's missing |
   |---|---|---|
   | `my-rules.md` | Jim's limits (auto-approve under 5%, hold over 50%), trusted vendors, preferred vendors, never-buy rules | The skill uses the defaults in `references/my-rules-template.md` and offers Jim a copy to edit |
   | `vendor-terms.md` | Freight, minimum orders, free-freight thresholds, lead times | The skill uses `references/vendor-terms.md` |
   | An Innergy materials export (Excel or CSV) | Current Innergy costs and IDs, the baseline for comparing prices | Prices are compared with older documents from the same vendor, or reported with no comparison |
   | Last week's approved prices | The baseline for next week | Same as above |
   | Innergy's material import template (when available) | The exact columns Innergy imports | The first Innergy file may need its column names adjusted |

Project files can't be changed from a chat. When the skill makes something worth keeping (updated rules, this week's approved prices), it hands Jim the file and says to add it to the Purchasing project.

## Use it

- **Every week:** in the Purchasing project, upload the new supplier documents and say "Run the price review." Answer with the choice numbers. Upload the Innergy file it makes, send the supplier emails, and add the approved prices file to the project.
- **Quick lookups:** "What does Hallmark charge for Group 2 Corian, 30 by 144?"
- **Ordering:** paste the upcoming jobs' materials (or attach an Innergy job materials export) and ask "What should I order this week?"
- **Changing a rule:** say it in the chat ("trust Soudal from now on"). The skill follows it for that chat and gives Jim an updated `my-rules.md` to save in the project.

## Limits

- Files over about 30 MB won't upload to claude.ai.
- Scanned PDFs need OCR first (Bluebeam: Document → OCR, or Acrobat).
- Price tables with several columns side by side (colors across, sizes down) are the easiest to misread. The skill reads those pages by word position, but spot-check a few prices.
- The Innergy file's columns are a starting guess until Innergy's own import template is added to the project. Try the first upload on a few items.
- These are supplier contracts and CIM's costs: use CIM's Claude Team account, not a personal one.

## Changing it

Edit the files in `cim-purchasing-desk/` (`SKILL.md` for the steps, `references/` for vendor notes, terms and default rules), zip the folder again as `cim-purchasing-desk.zip`, delete the old skill in Claude's Settings and upload the new zip. Don't put account numbers, rep names or contract prices into files here: this repository is public.
