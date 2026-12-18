# Research run 2026-12-18-1

## Region: New Jersey

The maintainer asked for New Jersey sites. The catalogue already holds about 750 records within reach of the state: 615 from New Jersey's artificial reef layer, 63 NOAA AWOIS wrecks and 20 curated sites. So this run looked for what the registers miss: named offshore wrecks from Sandy Hook to Cape May, shore and inlet dives, and inland lakes and quarries. Four wrecks were added, and two more were researched and rejected. The shore and inland search found nothing usable, and many more wrecks are named by acceptable pages with no usable position, so they are listed below as leads.

## New entries (4)

Every position is one stated NOAA figure (the `stated` route). All four were approved by the maintainer.

| Site | Where | Position | Named by | Depth |
|---|---|---|---|---|
| Relief Lightship | Off Sandy Hook, near Ambrose Light | AWOIS 749, graded High | nps.gov (archived Gateway page), swimandscuba.com, gypsyblooddive.com | 100 to 110 ft |
| R.C. Mohawk | 10 to 12 miles south of the Rockaway inlets | AWOIS 1586, graded High | nps.gov, swimandscuba.com, gypsyblooddive.com | 100 ft |
| Robert J. Walker | Off Absecon Inlet, Atlantic City | NOAA's electronic chart layer, the named wreck point (2014) | noaa.gov (the Walker FAQ), scubaboard.com | 21.9 m to 85 ft |
| Northern Pacific | About 30 miles off Cape May | NOAA's 2013 wreck risk report | noaa.gov, downtoolong.com, gypsyblooddive.com | 145 to 150 ft |

Caveats, all in the entries' notes:

- NOAA says its Northern Pacific figure came from a diving website; the report quotes njscuba.net elsewhere, whose terms forbid reuse, so the figure probably came from there.
- The Relief's AWOIS record ends with a 2008 chart update at a position it does not give, so the point may be slightly out of date; its least depth is left out.
- The R.C. Mohawk's AWOIS depth field (78 ft) is contradicted by the record's own 2010 survey (about 89 ft), so its least depth is left out.
- The Walker's second naming page is a ScubaBoard post reposting a press item, not a trip report; the maintainer kept the entry on NOAA's FAQ, which says divers visit it.
- The Walker's older AWOIS figure (record 2480, an unnamed diver report fixed by LORAN about 400 m away) is set aside: the record does not name the Walker, and the NOAA report that links the two refused the harvester's requests.

The machine checks passed `in_water` and `copied_point` for every entry. `in_place` fails for each because an offshore wreck has no OpenStreetMap feature to check against, so none could take the auto tier.

A second pass re-read every cited page. It agreed with every position digit for digit, and its objections were fixed before approval: the two least depths above were dropped, Asfalto's place was rewritten to what the shop page says, a Gypsy Blood page that does not call Asfalto a wreck no longer supports its type, and the Walker lost its Stockton University source (below). It agreed with the Northern Pacific entry as written, which records that pass.

## A bug in the AWOIS import

The Relief Lightship and the R.C. Mohawk are graded High in AWOIS but missing from the catalogue. `pipeline/src_awois.py` drops a wreck when the end of its history matches "removed" or "delete", meant for salvaged wrecks. NOAA uses the same words for chart edits after a survey ("the 76 ft sounding was removed from the chart and a 74 ft sounding added"). Of the 87 High or Med wrecks dropped as removed, about 54 match a chart edit, 15 of them off New Jersey and New York, including the Sandy Hook pilot boat and Dryland. The maintainer chose research entries for this run; fixing the filter would bring the rest back as register records. If it is fixed, the two researched records above will sit on their AWOIS records and should be withdrawn as duplicates.

## Left out

- Asfalto (about 18 miles south-east of Rockaway Inlet): AWOIS 1554 places a wreck found by a multibeam survey, but that wreck's least depth (about 91 ft) is deeper than the 90 ft seabed the two operators give for the Asfalto, the record's original 1932 position was good only to a mile, and it ties the same LORAN reading to another wreck. The point may mark a different wreck. The maintainer approved it, then rejected it after the code review raised this; it stays in `research/sites.json` as rejected.
- India Arrow: NOAA's 2013 report says its point is based on fishing websites, answers "unknown" to whether a wreck lies there, and quotes the downtoolong log that was its second naming page; AWOIS puts the 1943 fix within a mile. The maintainer rejected it; it stays in `research/sites.json` as a rejected entry with that reason, so a later run does not research it again blind.
- Sandy Hook pilot boat: only the National Park Service page names it as a dive; the other pages are njscuba.net (terms forbid reuse) and a news article that refused the harvester's requests.
- Dryland: no counting page names it.
- Round Valley Reservoir: closed to scuba in 2024, 2025 and 2026.

## Domain rulings (maintainer, 2026-12-18)

- Counting: `noaa.gov` and `nps.gov` (official, federal works in the public domain), `swimandscuba.com` and `gypsyblooddive.com` (operators), `downtoolong.com` (other, a first-hand dive log).
- Never: `stockton.edu`. The agents first read a bare copyright line, but the second pass found the university's website terms claim copyright in all its information, reserve all rights and require permission to reproduce material.

## Leads: named, but no counting position

No point is placed from words alone. The richest New Jersey sources, njscuba.net, scubadelphia.com, diveseekers.com and atlanticdivers.com, all forbid reuse, and the state's DEP pages refuse automated requests. A later run needs a counting figure for each, for example from the charters that dive them, or the US Coast Guard's 1967 sunken tanker report, which refused the harvester's requests.

| Site | Where | Named by (not directories) | Missing |
|---|---|---|---|
| R.P. Resor | About 30 miles off Barnegat | scubaboard.com, downtoolong.com | A position (one only on a fishing paper) |
| Great Isaac | Off Barnegat | southjerseyscuba.com, scubaboard.com | A position |
| Chaparra | Off Barnegat | southjerseyscuba.com, scubaboard.com, mikesdivelog.blogspot.com | A position |
| San Saba ("Magnolia") | Off Barnegat | scubaboard.com, southjerseyscuba.com | A position and a page tying the two names |
| City of Athens | About 20 miles east of Hereford Inlet | mikesdivelog.blogspot.com, scubaboard.com | A position |
| Delaware | Off Bay Head | downtoolong.com, scubaboard.com | A position (AWOIS is graded Poor) |
| SS Carolina | Offshore, about 240 ft | downtoolong.com, scubaboard.com | A position |
| U-869 | About 60 miles off New Jersey | downtoolong.com, scubaboard.com | A position; a sunken military craft |
| USS S-5 | Off Cape May | noaa.gov (Ocean Explorer), downtoolong.com | A usable position (AWOIS graded Low); a sunken military craft |
| Maurice Tracy | Off Manasquan | scubaboard.com, downtoolong.com | A position |
| Kennebec ("Gloria") | Out of Atlantic City | scubaboard.com, downtoolong.com | A position |
| Northeast Sailor | Off Manasquan | diverstwo.com, an operator blog | A position; neither domain is ruled |
| Shrewsbury Rocks | Off Monmouth Beach | scubaboard.com, an operator blog | A second ruled domain; USGS GNIS holds a point |
| Maclearie Park | Shark River back bay, Belmar | scubaboard.com, a shop event on meetup.com | meetup.com's terms could not be read; a position |

Single-domain names for a later run: Cadet (the John H. Winstead), Klondike Rocks, the "120" wreck, Sea Girt wreck, Spring Lake Sailor, Manasquan Ridge, Riggy, Brunette, Long Branch Rocks, Vizcaya, Yellow Flag, Persephone, Moonstone, Bidevind and Cayru offshore; Manasquan River railroad bridge, Allenhurst jetty, Holgate jetty (closed April to August), SS Atlantus and Spruce Run inshore. Monksville Reservoir (scuba not permitted) and Sunfish Pond (no swimming) are out.

The state's dive rules for the inlets the catalogue already holds (N.J.A.C. 13:82-3.17) limit diving at Shark River, Manasquan and Barnegat inlets to near the jetties and keep divers out at set summer hours.
