# Test the Purchasing Desk skill

This takes about 15 minutes. Everything in `test-files/` is made up (Example Hardware Co, Example Finishes, Example Laminate Co), so it's safe to upload anywhere. The test uses ready-made price tables, so it checks the skill's checks and files. Reading real supplier PDFs is tried in step 6.

## 1. Set up (one time)

1. Open **claude.ai** and sign in to the Team account.
2. Click your name (bottom left), then **Settings → Capabilities**.
3. Turn on **Code execution and file creation**. If you can't turn it on, a Team owner has to allow it first.
4. Under **Skills**, click **Upload skill** and choose `cim-purchasing-desk.zip`.
5. Make sure **cim-purchasing-desk** shows in the skills list and its switch is **on**.

## 2. Price checks

1. Start a **new chat** (not in the Purchasing project, so Jim's real files aren't mixed in).
2. Upload `test-files/prices.csv` and `test-files/innergy-export.csv`.
3. Type: **These are this week's prices from Example Hardware Co and Example Finishes, already in a table. innergy-export.csv is our Innergy export. Run the price review with the default rules.**

**Pass if it flags:**
- **SLD-20** at $1.61: much less than the 18" ($15.10) and 22" ($17.00) slides, and a big drop from $15.40. Likely a typo.
- **LAC-5**, a 5-gallon pail priced per **QT** at $180.00: check the unit.
- **HNG-110**, up from $2.50 to $4.10 (**+64%**): held for a question to the vendor.

It should then ask you **one decision for the price sheet**, with numbered choices, not one question per price.

## 3. Innergy file and supplier emails

In the same chat, reply: **1** (or whichever choice approves everything except the flagged items and asks the vendor).

**Pass if:**
- You get an **Innergy cost-update** Excel file (and a CSV of the Import sheet). The approved slides carry the Innergy IDs M-1001, M-1002 and so on.
- SLD-20, LAC-5 and HNG-110 are **not** in the Import sheet. They're on a "Held" sheet or in the supplier questions.
- LAC-5 is not in the Innergy export, so if it's approved, it shows on a "Needs a match" sheet rather than disappearing.
- It drafts a short email to each vendor about its flagged items and doesn't claim to have sent anything.

## 4. A price increase

1. Start a **new chat** and upload `test-files/matches.csv`.
2. Type: **Apply these increases to our Innergy costs.**

**Pass if:** the 4x8 laminate goes from **$60.00 to $63.20** (+$0.10 per sq ft × 32 sq ft) and the edge trim from **$10.00 to $10.40** (+4%), with old and new cost side by side in the Innergy file.

## 5. Buying list

1. Start a **new chat** and upload `test-files/needs.csv` and `test-files/terms.csv`.
2. Type: **Today is December 1, 2026. What should I order, and can I combine jobs?**

**Pass if:**
- **Example Hardware Co:** one order for jobs 24-101 and 24-102, order by **Dec 13**, about **$1,026.50**, saving about **$45** in freight. The slides come 10 to a pack: 65 needed is 6.5 packs, so order 7 packs (70).
- **Example Finishes:** order **today**. With a 14-day lead time it should have been ordered by Nov 26, so ask the vendor whether Dec 10 is still possible.
- The **clip hinge** for job 24-103 has no price or vendor on file and is flagged, not given a made-up price.

## 6. Real documents (optional)

In the Purchasing project, upload one real supplier document you know well, such as the Wurth contract letter or the Hallmark price book, and ask **"Run the price review."** Spot-check five prices against the PDF, especially on pages with several price columns side by side. Then try the Innergy file on a few items in Innergy to confirm it imports.

## If something's wrong

- **Claude didn't use the skill:** say "Use the cim-purchasing-desk skill" in your message, and check the skill's switch is on.
- **"Code execution isn't available":** step 1.3 is off, or a Team owner hasn't allowed it.
- **A number doesn't match:** copy Claude's answer and the chat link and send them over.
