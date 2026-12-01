# Bid Screener rules

These are the same rules as the Bid Screener web app. Change the numbers and on/off switches in `settings.json`.

## Suggestion (from the GC's tier)

| GC on the list as | Suggestion |
|---|---|
| Top or Mid | Suggest bid review |
| Low | You decide (add only if scope and schedule align) |
| Watch | You decide |
| On the list, no tier | You decide |
| Do Not Bid | Suggest decline |
| Not on the list | Suggest decline (`unlisted: "decline"`), or You decide (`unlisted: "look"`) |
| Addendum, reminder, date change, Q&A, award notice | Not a bid invite |

A GC matches by full name or any "Other name". Punctuation, "The", and endings such as Inc, LLC, Construction, Builders and Contractors are ignored. It also matches when the contact's email domain is in the GC's "Email domains".

## History (context only)

When a bid history file is given, each new invite also gets a History line. It shows CIM's win rate with that GC, and win rates for the invite's segment, award basis and state. It never changes the suggestion. Groups with fewer than 3 won-or-lost bids are marked "small sample".

## Warnings

Each warning can be turned off under `flags` in `settings.json`.

| Flag | Shows when |
|---|---|
| dueSoon | The bid is due within `dueSoonDays` (7) of the day it was received |
| outOfArea | The project's state is not in `homeStates` (CO, WY, NE, KS, OK, NM, UT) |
| dd | The stage (or the title) says DD: pricing may be budget-level |
| hardBid | The award basis is Hard Bid |
| noLink | There's no RFP or plans link |
| watch | The GC is on the Watch list |
| check | The GC's "Open question" ends with "?" |
| award | The text says for award, award round, GMP, final pricing or rebid |
| sameProject | Another GC invited the same project |
| busy | `busyCount` (4) or more other listed-GC bids are due within `busyDays` (3) days |
| smallScope | The text mentions a `smallScopeWords` word (restroom, countertop, solid surface) |
| offPlatform | The invite came by direct email, not a bid platform |
| pastDue | The bid date has passed |
