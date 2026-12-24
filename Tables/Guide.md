# How to keep the tree reproducible

The five CSVs start with headers only. Use UTF-8 and a standard CSV writer. Keep column order. Quote fields containing commas, quotes or line breaks. Assign unique permanent IDs with a capital letter followed by digits. Start the tree with the first non-lead person. Leave unknown fields empty. Do not create fictional people for missing parents.

## Evidence rules

- **supported** means the evidence ties this identity, event or link to the right people. Explain the match. Prefer a direct record and independent corroboration where possible. An image and an index of the same record count once.
- **family** means the owner or another identified relative reports it. Cite the account. This appears in the working tree with a label.
- **lead** means a possible match or disputed claim. It appears separately. A documented person can still have a speculative relationship. If either person is a lead, mark the connecting relationship and any event involving the candidate as a lead.
- Repeated research can change a status. Keep the original reading, alternative and reason for the change in a source note. A tree from the web can point to a collection, but copying its claim does not prove it.

## Tables in entry order

1. **Sources.csv** (S001). Give each record a title, kind, citation and locator. Examples of kinds include interview, original, scan, index, book and family account. A locator can be a page, line, question, timestamp or dated conversation. Put a public http or https link in url when available. For local files give a project-relative path with forward slashes and real spaces, such as Family notes.txt or Inbox/Records/scan.pdf. A named oral account can be cited without a file. Use accessed for the access date. Explain what the source can and cannot establish in notes.
2. **People.csv** (P001). Name is the preferred display name. Keep variants, original scripts and former names in aliases. Privacy must be living, deceased or unknown. Use deceased only with evidence. Notes should explain identity and cite individual claims if sources differ. Put dated facts in Events.
3. **Relationships.csv** (R001). Enter one row per link. From_id is the parent and to_id the child for parent, biological_parent, adoptive_parent or step_parent. Use parent when the type is unspecified. Use partner, spouse, former_spouse, sibling or half_sibling for symmetric links. Record remarriages separately. Never infer parenthood from marriage. Use the most specific known relationship only once per pair. For siblings with an established common parent, the viewer can derive the shared connection. Use an explicit sibling link when it adds evidence. Do not guess which parent is shared.
4. **Events.csv** (E001). Use person_ids for participants. Event is a brief label, such as Birth, Arrival or Marriage. Put the date as known in date_text, including ranges or uncertainty. Optional sort_year is a whole year for ordering. An unknown year belongs at the end. Place is as written or a careful normalized label. Record historical variants in notes.
5. **Questions.csv** (Q001). Status is open, blocked or resolved. Give a specific question and a next_search or resolution in notes. Person_ids and source_ids are optional here.

Use source_ids on every person, relationship and event. Separate multiple IDs with a vertical bar like S001|S002 or P001|P002. Use exact source locators for the individual claims. Record a separate source row or give a pinpoint in notes if a file has several pages. The viewer displays notes and citations exactly as entered, so keep sensitive material out.

## Building

Run `python3 Tools/build.py` from the project folder. Windows users can run `py -3 Tools/build.py`. Use Python 3.9 or newer. If validation fails, correct the named rows and run again. Open Results/Family tree.html after a successful build. Keep it in the folder so links to local records still work. Never email a populated workspace or generated HTML as a public edition.
