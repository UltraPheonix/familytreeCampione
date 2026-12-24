# Campione family tree

Six generations are supported by family testimony and records, back to **Gaetano Campione and Vincenza Mugavero of Valguarnera Caropepe, Sicily**. Two more, back to about 1800, are leads still being checked.

This repository is public, so living people and anyone not confirmed deceased appear as initials only.

```mermaid
flowchart TD
  P28["Gaetano Campione<br/>died 1841"]:::lead -.-> P26
  P29["Gaetana Ferrera<br/>1798–1847"]:::lead -.-> P26
  P26["Giuseppe Campione<br/>born about 1815"]:::lead -.-> P10
  P27["Concetta Sottile<br/>born about 1830"]:::lead -.-> P10
  P10["Gaetano Campione<br/>Valguarnera"] --> P8
  P11["Vincenza Mugavero<br/>Valguarnera"] --> P8
  P10 --> SIB["Siblings of Giuseppe:<br/>Ambrogio, Concetta, Filippo,<br/>Josepha, Rosa"]
  P11 --> SIB
  P19["Angelo Lauria"] --> P9
  P20["Josepha Libona"] --> P9
  P8["<b>Giuseppe Angelo Campione</b><br/>Valguarnera 1875 – Rochester 1945"]:::main --> P6
  P9["<b>Caterina Lauria</b><br/>about 1884 – Rochester 1962"]:::main --> P6
  P24["Alfred Interlicchio"] --> P7
  P25["Rose Interlicchio"] --> P7
  P6["<b>Angelo Campione</b><br/>Rochester 1922 – 2020"]:::main --> P4
  P7["<b>Michaelina Interlicchio</b><br/>Brooklyn 1922 – 2013"]:::main --> P4
  P4["J. A. C."] --> P2
  P5["M. C. C.<br/>Caldwell line"] --> P2
  P2["C. C."] --> P1
  P3["M. S. C.<br/>Smith line"] --> P1
  P1["J. C."]
  classDef main stroke-width:3px
  classDef lead stroke-dasharray: 5 5
```

Solid boxes are supported by records or family testimony. **Dashed boxes are leads** taken from another researcher's shared tree.

## Explore

- **Interactive tree:** download this repository and open `Results/Family tree.html` in a browser. GitHub shows only its source code.
- [Findings](Results/Findings.md): the story so far, and what is not proved
- [Search log](Research/Search%20log.md): what was searched, including dead ends
- [Tables](Tables): every person, link, event and source

The layout follows [family-history-starter](https://github.com/IsaacGemal/family-history-starter). To rebuild after editing the tables, run `python3 Tools/build.py`.
