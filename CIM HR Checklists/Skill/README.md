# HR Checklists as a Claude skill

Runs Concepts in Millwork's (CIM) hiring, promotion/transfer and departure checklists for HR. From a few facts about one person, it builds that person's checklist workbook, an email to each step owner, the email drafts and Outlook calendar reminders, all from CIM's own rules. It runs in claude.ai with no Azure, no API key and no website.

- `cim-hr-checklists/` is the skill itself. `cim-hr-checklists.zip` is the same folder zipped for upload.
- `test-files/` holds two made-up intakes (a hire and a departure). See [TESTING.md](TESTING.md).

## Nothing is stored in Claude

Each run takes a few facts, applies the rules and hands back files. Meheerah saves those files in the person's SharePoint folder. SharePoint and the Employee Master workbook are the record, not the chat.

The skill only collects names, titles, department, manager, location, dates and yes/no answers. It never asks for or keeps Social Security numbers, birthdates, home addresses, personal phone numbers or emails, pay rates, or medical, benefit-plan or self-ID information. If any of these are pasted in, it leaves them out and suggests deleting the message. The script stops if it sees anything shaped like a Social Security number. It never asks for the Employee Master workbook, I-9s, IDs, background reports or signed forms.

## What it does

| Event | Ask, for example | What you get |
|---|---|---|
| **Hire** | "Start a hire checklist." | The checklist (background checks, I-9 and E-Verify, W-4, DocuSign documents, equipment, apparel, safety orientation, payroll setup, benefit follow-up at 30 days) and the new hire announcement draft |
| **Promotion / transfer** | "Start a transfer for Alex, effective March 1." | The steps that change with the new role: wage, manager, driving, phone, keys, benefits, out-of-state work |
| **Departure** | "Start a departure checklist." | The IT lockout request, key and equipment returns, final pay and benefits steps, COBRA notice, the separation form, an all-staff notice for key employees, and the I-9 keep-until date |

It first asks one message of fill-in questions: names, title, department, manager, location, the date, and the yes/no questions that event's rules depend on (drives on the clock, badged role, company phone, keys, credit card, voluntary or involuntary, and so on). Anything left blank counts as No.

### The three files

1. **Checklist workbook** (`Checklist - Last, First - Event - date.xlsx`)
   - **Summary:** the facts and answers (and, for departures, the I-9 keep-until date)
   - **Checklist:** every step with its owner, due date and a Done column
   - **DocuSign:** the documents for one envelope
   - **Messages:** every draft and owner email
2. **Messages** (`.md`): the drafts filled in, ready to paste into Outlook, plus one email per owner listing their steps.
3. **Reminders** (`.ics`): open it in Outlook to put each step and email on the calendar on its day, with a 9:00 a.m. alert.

### Rules it applies

- **Due dates** are the person's date plus each step's offset.
- **Weekends:** steps before the date move back to Friday; steps after it move forward to Monday. Holidays are not moved.
- **Dates already past** move to today, and the workbook says so.
- **Key-employee departures** get an all-staff notice. Voluntary: 2 days before the last day, warm tone, with an optional line of thanks. Involuntary: the day after, brief, no reason given.
- **Spreadsheet updates** (payroll, directory, reviews, benefits, drivers) become one step: update the person's Employee Master row, since the other lists rebuild from it.

## Set it up (about 10 minutes)

1. **Turn on code execution.** In claude.ai, go to **Settings → Capabilities** and turn on **Code execution and file creation**. On a Team plan, an owner may need to allow this first.
2. **Upload the skill.** Under **Settings → Capabilities → Skills**, choose **Upload skill** and pick `cim-hr-checklists.zip`.
3. **Use CIM's Claude Team account.** These chats are about employees, so they belong on the company account, never a personal one.

## Use it

- **Start:** "Start a hire checklist" (or transfer or departure). Answer the fill-in list in one reply. You can also paste one row of the Employee Master's `Out - Hub` columns, and it only asks for what's missing.
- **Addresses:** if the all-staff, TeamLogic or COBRA addresses aren't given, it asks once. Blanks are marked "add the address". It never asks for a departing employee's personal email; add that in Outlook.
- **Save:** put the workbook in the person's SharePoint folder and open the `.ics` in Outlook.
- **Something changes** (a date, voluntary vs involuntary, an answer): say so. It rebuilds with the new facts, and the new `.ics` moves the existing calendar events instead of duplicating them. It tells you which steps were added, removed or moved.
- **Finished:** say the hire, transfer or departure is done. It lists any steps not marked Done (if you share the workbook), checks that the I-9, signed forms and background report are filed in SharePoint, and reminds you to delete the working copies: uploads, downloaded files, leftover drafts and the Claude conversations about that person. It never deletes anything itself.

## Changing the rules

The rules live in `cim-hr-checklists/data/`:

| File | Holds |
|---|---|
| `rules.json` | Every step: event, owner, when it applies (`drives = Yes AND state = AZ`), days from the date, kind |
| `messages.json` | Email wording. Placeholders like `{name}`, `{date}`, `{manager}`; text in `[[...]]` is dropped when a placeholder inside it is blank |
| `questions.json` | The yes/no intake questions |
| `departments.json` | Which departments are confidential, badged and get apparel |
| `settings.json` | Work locations and the review period (90 days) |

To change a step or an email's wording, edit the file, run one sample build (`python3 scripts/build_checklist.py test-files/sample-hire-intake.json out`), zip the `cim-hr-checklists` folder again as `cim-hr-checklists.zip`, delete the old skill in Claude's Settings, and upload the new zip. You can also ask Claude to make the edit; it hands back the updated folder to upload. A skill can't change itself in the middle of a chat.

**This repository is public.** Never put employee names, records or test runs with real people here. Use `Sample:` names for tests.
