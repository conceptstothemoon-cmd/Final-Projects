# Test the skill before sending it to Cassandra

This takes about 15 minutes. Everything in `test-files/` is made up, so it's safe to upload anywhere.

## 1. Set up (one time)

1. Open **claude.ai** and sign in to the Team account.
2. Click your name (bottom left), then **Settings → Capabilities**.
3. Turn on **Code execution and file creation**. If you can't turn it on, a Team owner has to allow it first.
4. On the same page, under **Skills**, click **Upload skill** and choose `cim-bid-screener.zip`.
5. Make sure **cim-bid-screener** shows in the skills list and its switch is **on**.

If any menu name is different, look for "Capabilities" or "Skills" in Settings. Claude moves these around sometimes.

## 2. Test screening

1. Start a **new chat**.
2. Upload `test-files/test-gc-list.csv` and `test-files/test-invites.txt`.
3. Type: **Screen these bid invites.**
4. While Claude works, you should see it mention the **cim-bid-screener** skill and run `screen.py`. If it answers without running anything, it didn't use the skill (see "If something's wrong").

**What you should get:**

| Invite | Suggestion | Must mention |
|---|---|---|
| Example Medical Pavilion Expansion (Summit Ridge) | **Suggest bid review** | Top tier |
| Example Office Tenant Finish (Prairie Wind) | **You decide** | Low tier, DD set |
| Example Hotel Lobby Refresh (Fastline) | **Suggest decline** | Do Not Bid list, not on a bid platform |
| Example Community Center (Brand New Contractors) | **Suggest decline** | Not on the GC list, Out of area (ID), small scope ("restroom") |
| Addendum 2, Medical Pavilion | **Not a bid invite** | Addendum |

**Pass if:** all 5 suggestions match. The order and wording can differ a little, and the addendum may show a few extra notes.

## 3. Test estimate questions

1. Start a **new chat**.
2. Upload `example-clinic-estimate.csv`, `example-school-estimate.csv` and `estimates-index.csv` from `test-files/`.
3. Ask each question and check the answer:

| Ask | Right answer |
|---|---|
| What estimates do we have? | 2: Example Clinic (Won, $10,700) and Example School (Lost, $9,500) |
| What's the average price of a nurse station? | **$3,833.33** across 3 nurse stations in 2 estimates (median $3,000, range $2,500 to $6,000) |
| What do plastic laminate cabinets cost per LF? | Example School **$365.38/LF**, Example Clinic **$303.70/LF** |
| Break down the jobs we won by category. | Example Clinic only: Cabinets and casework $8,200, Countertops $2,000, Adjustments and allowances $500 |
| What's the average price of a reception desk? | It should say **no matching lines**, not make up a number |

**Pass if:** the numbers match. The last question is the important one, because it checks that Claude doesn't invent numbers.

## 4. Test a GC question

In the screening chat, ask: **What tier is Canyon Gate Contractors?**
Right answer: **Watch**, with the open question "Did they pay on time on the last job?"

## 5. Test bid history (past bids)

1. Re-upload the new `cim-bid-screener.zip` first: delete the old skill in Settings, then upload the new one.
2. Start a **new chat**.
3. Upload `test-gc-list.csv`, `test-invites.txt` and `test-bid-history.csv`.
4. Type: **Screen these bid invites using our bid history.**

**What you should get:** the same 5 suggestions as in step 2, **unchanged**, plus a History line on each new invite:

| Invite | History should say |
|---|---|
| Medical Pavilion (Summit Ridge) | Won 3 of 4 (75%) with Summit Ridge, last note "Good relationship with PM"; Large Healthcare won 3 of 3 |
| Office Tenant Finish (Prairie Wind) | Won 3 of 4 (75%) with Prairie Wind; Office TI won 3 of 4 |
| Hotel Lobby (Fastline) | Won 0 of 1, **small sample**, note "Slow pay on prior job" |
| Community Center (Brand New Contractors) | No past bids with this GC |

The GC part must match. The segment, award and state parts depend on how Claude labels each invite, so they can vary a little. For example, Medical Pavilion may also show "Negotiated: won 5 of 5" and "CO: won 6 of 11".

**Pass if:** the suggestions did **not** change. In particular, Fastline is still **Suggest decline**, and Prairie Wind is still **You decide** even though CIM wins with them.

Then, in the same chat, ask these:

| Ask | Right answer |
|---|---|
| What do our wins have in common? | Negotiated jobs: won 5 of 5 (100%). Hard bids: won 1 of 7 (14%). Strong with Summit Ridge and Prairie Wind |
| Which GCs should change tier? | **Prairie Wind** (Low, but won 3 of 4: consider higher) and **Front Range Constructors** (Mid, but won 0 of 3: worth asking why). It should only suggest, not change the GC list |
| What's our win rate with FRC? | 0 of 3. "FRC" and "Front Range Constructors" count as the same GC |

## 6. Try it with real data (optional)

Upload CIM's real GC list and one real Innergy estimate export, then ask one question you already know the answer to. If the file is "not an Innergy estimate export", send me its column names. The skill expects a **Name** column and a **Grand Total Price** column.

## If something's wrong

- **Claude didn't use the skill:** say "Use the cim-bid-screener skill" in your message. Also check that the skill's switch is on.
- **"Code execution isn't available":** step 1.3 is off, or a Team owner hasn't allowed it.
- **A suggestion doesn't match the table:** copy Claude's answer and send it to me, or click to expand the step where it ran `screen.py` and copy what it printed.
- **Wrong numbers:** ask Claude "show the command you ran and its output", then send me that.

## When it passes

Send Cassandra `cim-bid-screener.zip` and `README.md`. She follows the README's setup steps, then uploads CIM's real GC list.
