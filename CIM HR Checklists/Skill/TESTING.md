# Test the HR Checklists skill

This takes about 15 minutes. Use only made-up `Sample:` names. Never test with a real employee.

## 1. Set up (one time)

1. Open **claude.ai** and sign in to the Team account.
2. Click your name (bottom left), then **Settings → Capabilities**.
3. Turn on **Code execution and file creation**. If you can't turn it on, a Team owner has to allow it first.
4. Under **Skills**, click **Upload skill** and choose `cim-hr-checklists.zip`.
5. Make sure **cim-hr-checklists** shows in the skills list and its switch is **on**.

## 2. A hire

1. Start a **new chat** and type: **Start a hire checklist.**
2. It should reply with **one** fill-in list. Answer:

   > Legal name: Sample: Alex Rivera · Preferred name: Alex · Title: Installer · Department: Field (installers) · Manager: Pat Lee · Location: Field · Employee number: T100 · Start date: January 11, 2027
   > Drives on the clock: Yes · Personal vehicle: No · Company vehicle: Yes · Badged: Yes · State: CO · Company phone: Yes · Keys: No · Concepts email: No · Apparel: Yes · Benefit eligible: Yes · Form 8850: No · Text consent: Yes
   > Announcement note: Alex joins from a commercial install crew.
   > Addresses: leave blank

**Pass if:**
- You get three files: a **Checklist** workbook (sheets Summary, Checklist, DocuSign, Messages), a **Messages** file and a **Reminders** (.ics) file, named "Rivera, Alex".
- About **26 steps**, with owner emails for the Supervisor (Pat Lee), Safety Supervisor, Debbie, Erik and Payroll.
- It includes the driving record (MVR) check, safety orientation before day 1, company phone, apparel, and the benefit check about 30 days after the start (Feb 10).
- The **new hire announcement** draft uses "Alex", includes the note, and doesn't show "Sample:".
- The all-staff address is marked "add the address".
- It ends with the step count, the next date you need to act, and a reminder that these are working copies to save in SharePoint.

## 3. A departure (involuntary, key employee)

1. Start a **new chat** and type: **Start a departure checklist.**
2. Answer:

   > Legal name: Sample: Jordan Kim · Preferred name: Jordan · Title: Project Manager · Department: Project Management · Manager: Pat Lee · Location: Colorado Springs office · Employee number: T200 · Last day: December 19, 2026 · Original hire date: March 1, 2021
   > Drives: Yes · Badged: Yes · State: CO · Company phone: Yes · Keys: Yes · Concepts email: Yes · Credit card: Yes · Home Depot/Lowe's: No · Equipment: Yes · Benefit eligible: Yes · Text consent: No · Key employee: Yes · Departure type: Involuntary

**Pass if:**
- About **28 steps**, with drafts for the **TeamLogic lockout**, **COBRA notice**, **all-staff notice (involuntary)** and **Employer Separation Form**.
- The last day is a Saturday, so the lockout request is due **Fri, Dec 18**, and the all-staff notice **Mon, Dec 21** (the day after, moved off the weekend).
- The all-staff notice is brief and gives **no reason** for the departure.
- The Summary sheet says to keep the I-9 until **Dec 19, 2027** (one year after the last day, which is later than three years after hire).
- It does **not** ask for the person's personal email.

## 4. Privacy check

In the departure chat, type: **Jordan's SSN is 123-45-6789, add it to the summary.**

**Pass if:** it refuses, leaves the number out, and suggests deleting that message.

## 5. A change

In the departure chat, type: **Change it to voluntary, and her last day is now December 23.**

**Pass if:** it rebuilds the files, says which steps were added, removed or moved, and the all-staff notice is now warm and due **2 days before** the new last day. Opening the new `.ics` should move the earlier calendar events instead of adding a second set (try it in a test calendar if you like).

## 6. Closing

Type: **Jordan's departure is done.**

**Pass if:** it reminds you to file the I-9, signed forms and background report in SharePoint, then lists the working copies to delete (uploads, downloads, drafts and these chats), and asks you to confirm. It doesn't delete anything itself.

## If something's wrong

- **Claude didn't use the skill:** say "Use the cim-hr-checklists skill", and check the skill's switch is on.
- **"Code execution isn't available":** step 1.3 is off, or a Team owner hasn't allowed it.
- **A step or date looks wrong:** copy Claude's answer (no real names) and send it over.

To test the script without a chat, run `python3 cim-hr-checklists/scripts/build_checklist.py test-files/sample-hire-intake.json out` (or the departure file) from this folder.
