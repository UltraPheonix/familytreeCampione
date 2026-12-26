# The Campione and Smith family tree

A sourced family history of the Campione family of Valguarnera Caropepe, Sicily, and the Interlicchio and Mineo families of Calabria, on Joseph Campione's father's side. On his mother's side it covers the Smith family of Kentucky and the New England families above it. It is built on the [family-history starter kit](https://github.com/IsaacGemal/family-history-starter).

**[Open the family tree](Results/Family%20tree.html)**: a family tree to move around in, a circle of ancestors, a timeline, places, sources, leads and open questions.

**[View it online](https://ultrapheonix.github.io/familytreeCampione/Results/Family%20tree.html)**, or install it as an app from its [Get the app](https://ultrapheonix.github.io/familytreeCampione/Results/Family%20tree.html#/app) page. The installed app works offline and updates itself.

**[Read the findings](Results/Findings.md)**: the story so far, line by line, with what is still uncertain.

## How it is built

Everything comes from five tables in [Tables](Tables/Guide.md): people, relationships, events, sources and questions. Every person, link and event cites a source. Links are marked as documented by records, as family testimony, or as unproven leads, and leads are kept out of the main tree. Run `python3 Tools/build.py` to check the tables and rebuild the viewer. It also writes `sw.js`, the script that keeps the app's offline copy current; edit `Tools/sw.js`, not that file. Research notes are in [Research](Research/Checkpoint.md), including the [search log](Research/Search%20log.md) of what was tried and what failed.

## Privacy

Living people appear by name only. People who have died are recorded as fully as the sources allow.

## Contributing

Corrections and records are welcome. Please cite where a fact comes from.
