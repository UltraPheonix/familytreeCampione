# Family History Starter

Start with one relative, a place and a rough decade. This blank kit gives a research assistant a **four-hour plan**, a place to keep the evidence, and a private family tree you can open in a browser.

**On GitHub choose Code → Download ZIP** · [First research prompt](PROMPT.txt) · [Resume prompt](RESUME.txt)

## Start in five minutes

1. **Download and unzip** in a private folder on your computer. Keep the public repository empty of personal information. Do not add your family to a fork, issue, discussion or pull request.
2. Open **START HERE.html** locally. Fill in **Family notes.txt** with what you know. Uncertain spellings and family stories are welcome. Use initials for living people.
3. Drop copies of photos, records, interviews or an existing tree into **Inbox**. You can also start with notes alone.
4. Open the extracted folder as a project in Codex. Choose persistent mode if available, paste **PROMPT.txt** in a new chat and start the run. No code setup is needed on your part. The prompt requests up to four hours. Availability, tool access and usage limits depend on the session.
5. Open **Results/Family tree.html** and **Results/Findings.md** after the run. For another session, open the same folder and paste **RESUME.txt**.

## What you get

| Part | Purpose |
| --- | --- |
| Tree | Select a person to follow their ancestors or inspect their parents, partners, children and evidence. |
| Timeline and places | Browse events by date or location. |
| Sources | Follow a claim to a page, interview timestamp, local file or public archive. |
| Leads and questions | Keep possible connections out of the working tree until there is enough evidence. |
| Research | Track the sources reviewed, failed searches, decisions and the next specific step for each branch. |

The viewer starts empty. A research session fills the [five tables](Tables/Guide.md). You can edit them yourself and rebuild the viewer from the project folder with `python3 Tools/build.py` or `py -3 Tools/build.py` on Windows. The builder uses Python 3.9+ with no extra packages. A failed validation leaves the last successful viewer intact. Keep the folder together to preserve local links.

## Keep your family private

The viewer runs offline and makes no automatic requests. Public source links open only when clicked. The research assistant may process the files you give it and use online search. Include only material you are comfortable using that way. The prompt limits web activity to read-only public research. It forbids outreach, new accounts, payment and publication.

**Never publish your working folder or the filled viewer.** Hidden leads, notes and living people are still in the generated HTML. The ignore file can help with new files but cannot protect edits to already tracked files. Work in a downloaded ZIP copy outside source control. Share only a separate copy you have reviewed and redacted.
