# Supplier document types

How to recognize and read each kind of document Jim receives. The vendor notes come from real examples he shared in November 2026; layouts can change, so check each document rather than trusting these notes blindly.

## Contents
1. Contract price list
2. Distributor price book
3. Excel price sheet
4. Price increase notice
5. Rep email about an increase
6. Quote or invoice
7. Unit codes

---

## 1. Contract price list

**Recognize it:** a multi-page PDF addressed to CIM with a customer number, a list of part numbers with descriptions, prices and units, and wording like "supersede all previous quotations."

**Read it:** every line is a price. Extract part number, description, price and unit. Lines often begin with an asterisk; ignore it. A line can be split across a page break (a price and unit with no part number at the top of a page). Report those as unreadable instead of guessing the part.

**Decision for Jim:** use the whole list, or use it and ask about flagged prices. A full contract replaces earlier contract prices from that vendor.

**Wurth Louis and Company:** "Contract Letter for Customer [CIM's customer number], Concepts in Millwork," updated on the date in the header (Jul 20, 2026 in the example, 113 parts across 4 pages). Columns: PART NO., DESCRIPTION, PRICE, U/M. The sales rep is named in the opening paragraph. Finishes come in pairs such as `CHC436-5710-1` (gallon, GA) and `CHC436-5710-5` (5-gallon pail, PA), which is where container savings show up. Slide series like `HET5632-16B`, `-18B`, `-20B`, `-22B` are where size errors show up. The letter doesn't state freight terms; those are in Wurth's terms of sale.

## 2. Distributor price book

**Recognize it:** a printed price book "Printed For Concepts In Millwork" with terms and conditions pages, then price tables by product group.

**Read it:** prices are often by group, not by part. Record one row per group and size (for example, `Corian Group 2 1/2x30x144`) and keep the list of colors in each group so you can answer "what does Bisque cost?" Also read the terms pages: freight, lead times, order minimums and special-pricing rules matter for the buying list.

**Hallmark Building Supplies (Corian):** price book effective Jan 5, 2026, with CIM's account number. Besides 1/2" sheets it prices special thicknesses, wide sheets, sinks, lavs and joint adhesive (about 100 prices in all). The wide-sheet and sink/lav pages have several price columns side by side; read them with pdfplumber word positions, because `pdftotext -layout` can pair prices with the wrong color or model. Default warehouse Denver, scheduled ship day Friday. 1/2" sheets by color group 0 to 4, each in 30"×144" and 30"×72". Standard freight per shipment with 15 business days' notice for stocked items (20 for non-stocked); otherwise actual freight. More than 24 sheets of one color: plan 4 to 8 weeks, and commercial pricing may apply through Hallmark's quote desk (the address is in the price book); the Hallmark quote number must be on the PO. Special thicknesses and wide sheets are on later pages.

## 3. Excel price sheet

**Recognize it:** an .xlsx with sales policies at the top, then a header row and priced rows grouped under category headings.

**Read it:** open every sheet. Find the header row (it is often 15 to 20 rows down). Category headings are rows with only a name in the first column. Some sheets carry an older price list for comparison; use it as `old_price`, but confirm with Jim what an older column means if it's labeled ambiguously (for example "Proposed Pricing").

**Soudal / BOSS Products:** the example workbook has "Sheet4" (current prices, effective May 1, 2026: Part #, Product #, material group, UPC, description, color, package size, case qty, pallet qty, price each, pallet price) and "Sheet1" (the 2025 sheet, effective Jan 1, 2025). "Sheet2" holds BOSS's internal notes, not prices.
- The Brand column shows `#VALUE!` on every row; ignore it. One category heading also shows as `#VALUE!` and covers several hundred rows of mixed products, so use the description, not that heading, to say what an item is.
- Sheet1 has two possible "last year" prices: "Proposed Pricing" (column K) and "General Best Price" (column N). They give different results (about +15% versus +22% typical change). Ask Jim which one CIM actually paid, and say which you used.
- "Drum materials are priced per KG": use unit `KG` for drum rows.
- A few rows have no part number and a few part numbers appear twice; mention them so they don't cause mismatches in Innergy.
- Terms on the sheet: $250 minimum order or a $30 charge, freight prepaid at $2,000 to one location, pallet pricing for the same product and package size, 15% restocking on returns.

## 4. Price increase notice

**Recognize it:** a letter announcing an increase "effective with orders placed on and after" a date, with no item prices.

**Read it:** record each rule in `increases.csv`: what it applies to (finish codes, grades, product lines), whether it's a percentage or a per-square-foot adder, and the effective date. Convert per-square-foot adders into per-sheet amounts for Jim: 4×8 = 32 sq ft, 4×10 = 40, 5×12 = 60.

**Decision for Jim:** add the increase to his Innergy costs for those items, confirm it's already in Innergy, or ask the vendor for per-sheet prices. If the effective date has passed, ask whether Innergy was updated.

**National Wood Products (Formica):** notice dated Jan 2, effective Feb 2, 2026. +$0.10/sq ft on Base and Select finishes and on Premium finishes (HPL grades V4, V5, 10, 12, 20, and 180FX for Premium); +$0.20/sq ft on ColorCore2; +4% HardStop and IdealEdge; +5% DecoMetal and Compact; +7% Everform Solid Surface.

## 5. Rep email about an increase

**Recognize it:** an email from a sales rep, often forwarded, listing parts with a percentage increase and an effective date.

**Read it:** record each part and percentage in `increases.csv` and note anything the rep says about how CIM uses the parts. If the email gives an average for the whole line, mention it, but only apply per-part percentages that are listed.

**Sugatsune via Wurth:** part numbers wrap onto two lines (`SGESR-DC4513-` then the size). These slides are not on the Wurth contract list, so there may be no current price to apply the increase to. Email from CIM's Wurth Louis and Company rep, Jan 28, 2026, effective Jan 30: Sugatsune average +22%. The ESR stainless slides used in CIM's MRI rooms rise sharply: DC4513 sizes 10" to 28" +48% to +50%, the 8" pair +33%, and SC4513 sizes 16" to 28" +39%. Worth flagging for any hospital job priced with the old cost.

## 6. Quote or invoice

**Recognize it:** a quote has a quote number and a "valid until" date; an invoice has an invoice number and quantities shipped.

**Read it:** a quote is the current price until it expires. An invoice is the price actually paid. If an invoice is higher than that vendor's own current quote for the same part, flag it for Jim (billed above quote). Treat a quote as expired after the days in `my-rules.md` unless the quote states its own date.

## 7. Unit codes

| Code | Meaning |
| --- | --- |
| EA | each |
| PR | pair |
| ST | set |
| BX | box |
| PK | pack |
| HU | per hundred |
| CAS | case |
| GA | gallon |
| QT | quart |
| PA | 5-gallon pail |
| KG | kilogram (drum materials) |
| DR | drum (55 gallons) |
| SF | square foot |
