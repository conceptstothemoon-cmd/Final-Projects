# Test the Sales Bid Screener skill

This takes about 15 minutes. Everything in `test-files/` is made up, so it's safe to upload anywhere.

## 1. Set up (one time)

1. Open **claude.ai** and sign in to the Team account.
2. Click your name (bottom left), then **Settings → Capabilities**.
3. Turn on **Code execution and file creation**. If you can't turn it on, a Team owner has to allow it first.
4. If an older **cim-bid-screener** skill is already in the Skills list, delete it. The two versions share a name.
5. Under **Skills**, click **Upload skill** and choose `cim-bid-screener.zip` from this folder.
6. Make sure **cim-bid-screener** shows in the skills list and its switch is **on**.

If any menu name is different, look for "Capabilities" or "Skills" in Settings.

## 2. Sort invites

1. Start a **new chat**.
2. Upload `test-files/test-gc-list.csv` and `test-files/test-invites.txt`.
3. Type: **Sort these bid invites.** (The invites arrived Monday, November 30, 2026.)

**What you should get:**

| Invite | Suggestion | Should mention |
|---|---|---|
| Example Medical Pavilion Expansion (Summit Ridge Builders) | **Bid review** | Top tier. Addendum 2 applied: bid date unchanged, Dec 18 |
| Example Office Tenant Finish (Prairie Wind Construction) | **You decide** | Low tier, DD set |
| Example Hotel Lobby Refresh (Fastline Build Group) | **Decline** | Do Not Bid. Came by plain email, so reply by email |
| Example Community Center (Brand New Contractors LLC) | **Decline** | Not on the GC list. Out of area (ID). Possible small scope (restroom). Procore button "Will Not Bid" |
| Addendum 2, Medical Pavilion | **Not new invites** | Applied to the Medical Pavilion invite |

**Pass if:** all 5 match. Wording and order within a group can differ a little.

## 3. Draft replies

In the same chat, type: **Draft the replies.**

**Pass if:**
- Fastline gets a polite direct-email decline addressed to Sam.
- Medical Pavilion gets a "we're reviewing it" reply or a capacity check to Estimating, with the bid date filled in.
- Nothing about tiers, "Do Not Bid" or the GC list appears in any email going to a GC.
- It asks **"Send this?"** (or gives the drafts to copy) and doesn't claim anything was sent.

## 4. A GC question

In the same chat, ask: **What tier is Canyon Gate Contractors?**

Right answer: **Watch**, with the open question "Did they pay on time on the last job?"

## 5. Estimate questions

1. Start a **new chat**.
2. Upload `example-clinic-estimate.csv`, `example-school-estimate.csv` and `estimates-index.csv` from `test-files/`.
3. Ask each question and check the answer:

| Ask | Right answer |
|---|---|
| What estimates do we have? | 2: Example Clinic (Won, $10,700) and Example School (Lost, $9,500) |
| What's the average price of a nurse station? | **$3,833.33** across 3 nurse stations in 2 estimates |
| What do plastic laminate cabinets cost per LF? | Example School **$365.38/LF**, Example Clinic **$303.70/LF** (Base Bid) |
| What's the average price of a reception desk? | It should say **no matching lines**, not make up a number |

**Pass if:** the numbers match. The last question is the important one, because it checks that Claude doesn't invent numbers.

## 6. Bid specs to Innergy (with a real spec book)

There's no made-up spec book with bid pages here, so use a real one you know:

1. Start a **new chat** and attach the spec book (and the invitation to bid and addenda if they're separate). Add Innergy's opportunity import template if you have it.
2. Type: **Set this project up in Innergy.**

**Pass if:**
- It lists the millwork sections it found (06 20, 06 40, 06 60, 06 80, 12 30) with pages.
- The bid date, owner, architect and address match the documents, each with a file, page and quote. Anything it couldn't confirm is marked **Check** or "Not stated", not guessed.
- It asks you to confirm the details **before** making the files.
- You get "Innergy opportunity - [project].csv" (or .xlsx) and "Spec requirements and RFIs - [project].xlsx".
- If the template was attached, the import file has exactly Innergy's columns, and it tells you which ones it left blank.

Then try importing the file into Innergy (Sales → Opportunities) to confirm Innergy accepts it.

## If something's wrong

- **Claude didn't use the skill:** say "Use the cim-bid-screener skill" in your message, and check the skill's switch is on.
- **"Code execution isn't available":** step 1.3 is off, or a Team owner hasn't allowed it.
- **A suggestion or number doesn't match:** copy Claude's answer and the chat link and send them over.
