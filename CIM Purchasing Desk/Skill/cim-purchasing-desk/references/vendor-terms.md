# Vendor terms

Taken from each vendor's own documents (November 2026). Jim can correct any of these and save the file in his Purchasing project.

| Vendor | Supplies | Freight per order | Minimum order | Free freight over | Lead days | Large-order rule |
| --- | --- | --- | --- | --- | --- | --- |
| Wurth Louis and Company | Hardware, finishes, fasteners | Not in the contract letter (see wurthlac.com terms of sale) | Not stated | Not stated | Not stated | |
| Hallmark Building Supplies | Corian solid surface | $218 per shipment with 15 business days' notice (20 for non-stocked); actual freight otherwise | None stated | No dollar amount (drop ships of 3+ pallets ship free); leave blank in terms.csv | 21 (use this in lead_days; it's the 15 business days' notice standard freight needs, not a stated delivery time) | Over 24 sheets of one color: 4 to 8 weeks; ask Hallmark's quote desk (address in the price book) for commercial pricing and put the quote number on the PO |
| Soudal (BOSS Products) | Sealants, adhesives, foams | Not stated | $250 (else $30 charge); the 2025 sheet said $400 | $2,000 to one location | Not stated | Pallet pricing for the same product and package size |
| National Wood Products | Formica laminate | Not stated | Not stated | Not stated | Not stated | |

For `terms.csv`, leave a cell empty when the term isn't stated. Put conditions such as Hallmark's notice period in `freight_condition` so they appear as a note. The buying-list script only counts savings it can calculate.
