# Weekly Run Book

Two scheduled runs produce each week's district Legislative Update. Danny sends the finished versions to the districts himself first thing Friday morning. Never email or message a district.

| Run | When (Central) | Job |
| --- | --- | --- |
| Draft | Thursday afternoon | Research the week, write the master copy in a new Claude Doc, send Danny the link to review |
| Publish | Friday early morning | Build every district from the doc as Danny left it, publish, send Danny the links and email files |

The draft run starts at 4:14 PM Thursday. The Brief newsletter copy (created by the Brief run at 3:46 PM) may be used for context and source links, but it does not set this update's content: The Brief is mostly agency news, and this update is legislative. Step 2's bill work is always done. The Brief's own Mailchimp HTML build spec is in `source/BRIEF_EMAIL_BUILD.md`.

**Scope.** This is the newsletter districts send their stakeholders to follow the legislative session, so it stays essentially all legislative: bills, legislative hearings, interim charges, committee assignments, and legislative budget actions (LBB, spending limit). Most of each issue is the tracked bills filed since the last issue, organized by topic like the November 13 issue. SBOE, SBEC, TEA, or Comptroller items go in only when they are of general interest to the public (for example, the education savings account application window or a decision affecting teacher pay), briefly, inside the related topic section. Leave out district compliance deadlines, rule comment periods aimed at administrators, and agency operational guidance.

Issue date is the Friday. `week_label` is "Week of <that week's Monday>", for example issue 2026-12-04 is "Week of November 30, 2026".

## Setup for either run

1. `git clone https://github.com/drstockton-ntxec/ntxec-updates` (push access is available to this session). Work in the clone.
2. Read `source/README.md` (build system, customization, master-copy rules) and this file.
3. Read memory files `/topics/writing-voice.md`, `/areas/the-brief.md`, `/projects/*/areas/district-legislative-updates.md` and `/preferences.md` for Danny's voice and editorial rules.
4. `pip install markdown beautifulsoup4 --break-system-packages` if the build complains.

## Draft run (Thursday)

1. Find the last published issue: the newest `source/content/YYYY-MM-DD.md`. Read it for structure and so this week does not repeat it. Cover everything since that issue date (some weeks, such as holiday weeks, are skipped, so the window can be longer than seven days).
2. Bills. In USLege (90th Legislature, session 370), pull all twelve "(90)" Issue tracks: Property Taxes, Student Health, Safety, School Finance, Bonds, Governance, Accountability, Educator, Special Pops, Curriculum, School Choice, Operations. The total count of unique tracked bills is the education bill count. Bills filed since the last issue are the candidates for highlights. Pick highlights from those; do not re-screen every filed bill and do not list every tracked bill. Read the bill text (not just the caption) before describing a bill.
3. Other developments, within the Scope above and from primary sources only: committee hearings on education or school finance (cite the official broadcast; invited testimony only), committee assignments or interim charges from the Lt. Governor, Speaker or education chairs, and TEA or comptroller actions (cite the agency's own document). Leave out actions by a party or group of lawmakers acting alone unless they come from someone positioned to drive them.
4. Create a new Claude Doc titled `Legislative Update: Week of <Monday date>`. Layout, matching the November 13 issue:
   - A `**Preheader:**` line under 150 characters.
   - `## This Week at the Capitol`: two short paragraphs, including the total tracked count and how many are new since the last issue.
   - Topical `##` sections that fit the week (School Finance, Property Tax Relief, Education Savings Accounts, Governance, Accountability and Assessment, and so on). Bold lead-ins for subgroups, bullets only for lists of bills or figures.
   - `## What's Next`: a short closing on what comes next.
5. Writing rules: the current basic allotment is $6,205 per student (the $6,160 statutory base in Education Code §48.051 plus the guaranteed yield increment adjustment). Bill text and earlier issues cite $6,160; always state the current amount as $6,205 unless Danny updates this figure. Danny's voice from the memory file, but no "we" or "NTXEC" (districts send this under their own name), say "school districts", Oxford commas, the % sign, avoid dashes, neutral and nonpartisan, never single out a district negatively. Every bill number links to `https://capitol.texas.gov/BillLookup/History.aspx?LegSess=90R&Bill=<HB123>` with the author's last name in parentheses right after it, for example "[HB 376](...) (Bucy)". Paired bills share the author: "[HB 1075](...) and [HJR 71](...) (Mizani)".
6. Write `source/content/YYYY-MM-DD.doc.json` with `{"doc_id", "doc_url", "tab_id", "week_label", "issue_date"}`, commit, and push.
7. Send Danny one message: the doc link, the two or three headline items, anything you were unsure about, and that the Friday run will publish whatever is in the doc at that time (accepted text only).

## Publish run (Friday)

1. Read `source/content/YYYY-MM-DD.doc.json` for this Friday. If it is missing, the draft run did not happen: do the draft run now, then continue, and tell Danny clearly that this issue was not reviewed.
2. Read the doc. Note any open suggestions or unresolved comments; they are not applied. Export the tab as markdown.
3. Write `source/content/YYYY-MM-DD.md`: front matter `title: Legislative Update`, `issue_date`, `week_label`, `preheader` (from the Preheader line), then the body starting at `## This Week at the Capitol`. Drop the doc's title line, date and byline line, and Preheader line.
4. Build straight into the published folders, from the repo root:
   `UPDATES_DIST=$PWD python3 source/build.py source/content/YYYY-MM-DD.md`
   This builds every brand in `source/brands/` and refreshes each district's archive page. Per-district override files (`source/content/YYYY-MM-DD.<slug>.md`) apply automatically; review any `changes.txt`.
5. Check every district built, every page has its dashboard button, and every bill link points to TLO. Commit ("Publish legislative updates for the week of ...") and push. Retry the push for a few minutes if GitHub returns 503. Confirm with `git ls-remote origin main`. updates.ntxec.org may not be reachable from the session; say so rather than claiming the live pages were checked.
6. Send Danny (SendUserMessage, then SendUserFile): each district's web link, `https://updates.ntxec.org/<slug>/YYYY-MM-DD/`, and its `email.html` and `email.txt`, plus any open suggestions or comments that were left out. Send the email files as copies renamed with the district's name, `<District name> Legislative Update YYYY-MM-DD.html` and `.txt` (for example `Dallas ISD Legislative Update 2026-12-04.html`), made outside the repo. The published files keep the names `email.html` and `email.txt`.

## Districts

| District | Brand file | Dashboard |
| --- | --- | --- |
| Dallas ISD | `dallas-isd.json` | `https://dashboard.ntxec.org/?d=dallas` |
| Plano ISD | `plano-isd.json` | `https://dashboard.ntxec.org/?d=plano` |
| Richardson ISD | `richardson-isd.json` | `https://dashboard.ntxec.org/?d=richardson` |
| Denton ISD | `denton-isd.json` | `https://dashboard.ntxec.org/?d=denton` |

Adding a district: add `source/brands/<slug>.json` (see README) with its `dashboard_url`. The next publish run picks it up.
