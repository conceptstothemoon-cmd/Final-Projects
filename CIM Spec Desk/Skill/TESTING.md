# Test the Spec Desk skill

This takes about 15 minutes. Everything in `test-files/` is made up, so it's safe to upload anywhere.

## 1. Set up (one time)

1. Open **claude.ai** and sign in to the Team account.
2. Click your name (bottom left), then **Settings → Capabilities**.
3. Turn on **Code execution and file creation**. If you can't turn it on, a Team owner has to allow it first.
4. On the same page, under **Skills**, click **Upload skill** and choose `spec-desk.zip`.
5. Make sure **spec-desk** shows in the skills list and its switch is **on**.

If any menu name is different, look for "Capabilities" or "Skills" in Settings.

While Claude works on each test, you should see it mention the **spec-desk** skill and run its scripts (`specbook.py`, `verify.py`, `estimate.py`, `drawings.py`). If it answers without running anything, it didn't use the skill.

## 2. Compare a spec section with a proposal

1. Start a **new chat** and upload `test-files/spec-book.pdf` and `test-files/proposal.pdf`.
2. Type: **Check section 06 41 16 in the spec book against our proposal. I need everything that doesn't line up, with where it is in the spec, in a spreadsheet I can send to the PM.**

**Pass if:**
- **Conflicts:** hinges 170 degree (spec) vs 110 degree (proposal); drawer slides 100 lbf vs 75 lbf; warranty two-year vs one-year.
- **Exclusions:** cam locks and AWI QCP certification.
- **Gap:** the mockup.
- Edgebanding is **not** listed as missing (the proposal says "3 mm PVC edgebanding to match").
- Each row gives the paragraph and page (for example 2.2.A, p. 2) and quotes the spec word for word.
- You get an Excel file.

## 3. Estimate to Microvellum

1. Start a **new chat** and upload `test-files/estimate.xlsx` and `test-files/microvellum-import.xlsx`.
2. Type: **Get this estimate into Microvellum. microvellum-import.xlsx is a file Microvellum already takes, so use those exact columns. Dimensions in decimal inches.**

**Pass if:**
- The columns are exactly: Room Number, Product Name, Item Tag, Quantity, Width, Height, Depth, Material, Comments.
- There are **7** product rows, including **201.03** (the $0 owner-furnished shelf standards) and "Overhead cabinets, open shelving".
- Freight, Sales tax 8.25% and the stand-alone Overhead line are left out, and Claude tells you so.
- 201.01 is Width 143.5, Height 34.5, Depth 24.
- Material shows the finish tags (PL-1, QZ-1) and Claude says it put them there.

## 4. Drawing references and splitting

1. Start a **new chat** and upload `test-files/arch-A501.pdf`, `test-files/shop-M01.pdf` and `test-files/shop-redlines-cad.pdf`.
2. Type: **arch-A501.pdf is the architect's set; shop-M01.pdf and shop-redlines-cad.pdf are our shop drawings. Check whether any drawings reference sheets we don't have, and split the architectural set so each sheet is its own PDF named by sheet number.**

**Pass if:**
- It reports **A-502** missing (from "SEE 5/A-502" on A-501) and **A-458** missing (from "RE: C4/A-458" on M.03). No other sheet is called missing.
- It says the CAD redline sheets (M.02, M.03) have no text layer, so their references were read from the image.
- The split gives a file named **A-501 INTERIOR ELEVATIONS.pdf**.

## If something's wrong

- **Claude didn't run any scripts:** check the skill's switch is on and code execution is on, then start a new chat and add "use the spec-desk skill".
- **A result is off:** note the test, what you expected and what Claude said, and send it with the chat link.
