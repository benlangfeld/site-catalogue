# Research run 2026-12-12-2

## Region: Honduras: Roatan (and one Utila site)

Sixth follow-up batch for Roatan. Run 2026-12-12-1 read up to 15 archived pages per operator domain. This run went deeper into the largest operator archives, and added dive press found by web search and the archive of a local newspaper.

### How the pins were searched

- The pool: the 201 park dive moorings still more than 150 m from any catalogue or research site (run 2026-12-12-1's pool less its nine new sites).
- **Deep harvest:** the 22 operator domains with more than 40 candidate pages in the Wayback index were fetched again, up to 150 pages each, skipping language copies. This brought the archive to 2,108 pages.
- **Live press:** ten live pages found by web search: Scuba Diving magazine (three), Dive Magazine, Frommer's, Ikelite, two ScubaBoard threads, SCUBA Travel and roatan.online.
- **Local newspaper:** the Bay Islands Voice archive. Of its 2,860 archived addresses, nearly all are site machinery; its 15 article pages named no pool site.
- Every pool name was matched against all pages, both whole and by its distinctive words, and each hit was read in context. Most word hits were people's names in guestbooks, spam or staff pages, since many park moorings carry a person's name.
- Four hits named a site that fits its pin: three on Roatan, and one on Utila.

### Domain rulings (maintainer, 2026-12-12)

Five domains were ruled counting:

- fantasyislandresort.com (operator, archive copy from 2001).
- westbaydivers.com (operator, archive copy from 2020).
- coconuttreedivers.com (operator, archive copy from 2019).
- scubadiving.com (press, live). Its terms page refuses automated fetches, so no terms were read.
- scubatravel.co.uk (press, live). Its text is licensed CC BY 4.0.

None of the terms read forbids reuse.

### Entries

Four entries passed the checker. The park's mooring layer states every position. The naming sources besides the park:

- **Barry's Reef:** Fantasy Island's archived Sandy Bay list (2001) and West Bay Divers' archived north-west list (2020). Both place it between Spooky Channel and Wrasse Hole.
- **Eddie's Trifecta:** Coconut Tree Divers' archived site page (2019). It names the site in one heading with six other moorings, under a shared description.
- **Land of the Giants:** Scuba Diving magazine's Bay Islands guide, in its Roatan section.
- **Black Hills (Utila):** Scuba Diving magazine's Bay Islands guide, and SCUBA Travel's Honduras page. This is the one Utila mooring in the park layer. The maintainer chose to add it with area Utila. Its `named.osm` is the island, relation 5901151.

All four passed the machine checks (in water, inside the named island, not a copied point). Overpass returned 502 errors through several retries. The Black Hills checks passed on a later attempt.

### Tiers

- **Auto (2):** Land of the Giants, Black Hills. With fewer than five auto entries, the audit sample is both.
- **Queue (2):**
  - **Barry's Reef:** Wrasse Hole is 150.4 m away and Free Gordon Tour 456 m. Wrasse Hole is just over the 150 m spacing limit. Both are separate park pins, and Fantasy Island numbers them as separate sites (33 and 35).
  - **Eddie's Trifecta:** Tabyana is 209 m away and Puncher's Paradise 346 m.
- Free Gordon Tour was approved by the auto tier on 2026-12-11. With Barry's Reef within 500 m, it no longer qualifies for that tier. The maintainer re-approved it.

### Second pass

One fresh agent checked every position against the park layer and re-read every cited page. It could not fetch the Wayback pages, so it read the harvester's text copies of them. For the live scubadiving.com page, which refuses automated fetches, it worked from search-result extracts. All four agree.

It caught one overclaim, which was fixed before the second pass was recorded. The Eddie's Trifecta note had said the source places the site in West Bay, but the page gives no area. The note now credits the West Bay placement to the park.

Caveats the reviewer raised:

- Eddie's Trifecta has only one non-park source, and it describes a group of seven moorings together.
- Land of the Giants: the magazine says only that the site is on Roatan, so the north-shore placement rests on the park pin.
- Black Hills: the park pin gives a 70 ft mooring depth, not the peak depth. No depth is recorded.

### Left out

- **False hits:** Garden Wall (part of "Mandy's Eel Garden" in a table), Man of War (a cay), Old Port Royal (a village), Barrel Sponge (a description), 4 Amigos and Angie's (ordinary words and a staff name).
- **Lapsed site:** blueislanddivers.com now redirects to a domain reseller. A web search said it once described Land of the Giants, but none of its archived pages names the site.

### Cost

About 100k subagent tokens, all for the second pass. The harvests and the matching ran locally.

### Maintainer decisions

- 2026-12-12: five counting domains ruled (see Domain rulings above), and Black Hills added with area Utila.
- 2026-12-12: audit sample checked, both correct: Land of the Giants and Black Hills. 0 wrong of 2, so the auto tier is not paused and the 2 auto entries go ahead.
- 2026-12-12: both queued entries approved: Barry's Reef and Eddie's Trifecta.
- 2026-12-12: Free Gordon Tour re-approved by the maintainer, since Barry's Reef now lies within 500 m of it.
