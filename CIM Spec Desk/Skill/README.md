# Spec Desk as a Claude skill

This is Spec Desk's method for construction documents, packaged as a skill for Claude (claude.ai or Claude Code). It needs no Azure, no API key and no website. It runs on the Claude seats CIM already has.

- `spec-desk/` is the skill itself. `spec-desk.zip` is the same folder zipped for upload.
- The scripts are ported from the Spec Desk page, so sections, paragraph numbers and checks come out the same. They were checked against the page on a 921-page spec book (177 sections, 19,731 paragraphs, about a minute to read).
- `test-files/` holds made-up test documents. See [TESTING.md](TESTING.md).

## What it does

| Ask for | What you get |
|---|---|
| **Open a spec book** | Every CSI section with its pages, plus problems in the book: scanned pages with no text, missing END OF SECTION, page numbers that jump |
| **Spec questions** ("What hinges does 06 41 16 require?") | A direct answer, with each point quoting the spec word for word and giving paragraph and page (06 41 16 2.2.A, p. 2) |
| **Section summary** | Everything needed to price, submit, build, test and warranty, grouped and cited |
| **Compare** a proposal, contract, scope letter, submittal or estimate against the spec | Every requirement marked match, conflict, gap, exclusion, unclear or extra, quoting both documents, in an Excel table |
| **Drawing sets** | Sheet list, references to sheets you don't have (5/A-502, RE: C4/A-458), duplicate sheets, finish and item tags. CAD plots get their sheet number from the plot stamp |
| **Estimate to room schedule or Microvellum** | Uses ITEM TO BE PRICED as the item number and DESCRIPTION as the product, leaves out Freight, Tax and Overhead (and says so), keeps $0 product lines, copies the columns of a file Microvellum already imports, converts sizes to decimal inches or mm |
| **Split big PDFs** | A spec book by section, a drawing set by sheet ("A-501 INTERIOR ELEVATIONS.pdf"), or any PDF into parts under a size limit |

## How it checks itself

After each answer it re-reads the source in rounds (up to 5) until a round changes nothing. A script checks every quote against the document. A correction is accepted only if the new value is actually in the document, and each item is corrected at most once; anything else is marked **needs a person** with the reason. It flags differences with evidence, and a person decides.

## Limits

- **File size in a chat:** files over about 30 MB won't upload to claude.ai. Split big files first (the skill or the Spec Desk page can), or use Claude Code, which reads files from disk.
- **Scanned pages** need OCR first (Bluebeam: Document → OCR). Otherwise they can only be read as pictures, and quotes can't be checked.
- **Big comparisons use a lot of your plan's usage.** Pick the sections you need.
- **Still in the Spec Desk page:** side-by-side shop vs architect drawing review with close-ups, scoring against redlines, the page coverage map, the Issues list, saved projects and SharePoint.

## Privacy

These are client and company documents. Use them on CIM's Claude Team or Enterprise account, not a personal one.

## Changing it

Edit the files in `spec-desk/` (`SKILL.md` for the method, `references/cim-conventions.md` for CIM's drawing and estimate conventions), zip the folder again as `spec-desk.zip`, and re-upload.
