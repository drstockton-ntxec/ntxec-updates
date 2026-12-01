# The Brief: Mailchimp HTML Build

This is the build spec for The Brief's two Mailchimp emails. The Thursday Brief run (the "NTXEC Weekly District Alert Scan" scheduled task) drafts the newsletter copy in a Claude Doc. Use this file only after Danny returns to that session and says the copy is final. Never build before then.

Read the current copy doc with the Claude Docs tools and use its text and links exactly as he left them. The "Two editions" rules in the run's own instructions say what each edition includes.

The Mailchimp connector cannot build a single newsletter, so do not use its campaign planner or save tools. Instead build two self contained HTML email files, `the-brief-YYYY-MM-DD-member.html` and `the-brief-YYYY-MM-DD-public.html` (Friday's date), that Danny will paste into Mailchimp with "Code your own > Paste in code." Use the same structure and design every week so issues are consistent.

## Technical

600px wide centered table layout, all CSS inline (no external stylesheets, no JavaScript, no CSS grid or flexbox), bgcolor attributes on tables, images as absolute https URLs with width, height, alt text and display:block, works in Outlook and Gmail and on phones (a single media query for under 600px is fine). Fonts: Montserrat for headings and Lato for body via a Google Fonts link in the head, with Arial and Helvetica fallbacks. Include a hidden preheader line summarizing the top item.

## Colors

- NTXEC Blue #004AAD: section headings, links, callout panel
- NTXEC Coral #FF5757: numbered markers and exactly one call to action button; never for body text on white
- NTXEC Navy #0B2447: masthead band
- Signal Gold #FCD739: eyebrow labels on Navy or Blue only
- Slate #334155: body text
- Mist Gray #728093: footer and captions
- Rule Gray #DCE4ED: dividers
- Panel Tint #F5F8FC: note boxes and card backgrounds

## Layout, top to bottom

1. Logo header on white: NTXEC logo at 171px wide, https://static.wixstatic.com/media/23b45f_28503931ac2d4e8783a32b0c55ae6a1d~mv2.png , linked to https://www.ntxec.org .
2. Navy masthead band: Gold all caps letter spaced eyebrow "THE BRIEF", white Montserrat ExtraBold headline naming the week's lead story in sentence case (one key phrase may be Coral), and the date in white. Member edition only: under the date, a small Gold all caps letter spaced label "Member, subscriber and associate edition", and directly under the masthead a white row with a Rule Gray bottom border and one small italic Slate line: "This edition of The Brief is an exclusive for NTXEC members, subscribers and associates."
3. Feature image: full width under the masthead. Default to Danny's own Texas Capitol photo: https://mcusercontent.com/a8f1f5d4fc0d647cf498ee893/images/e60eb1c1-fe40-eb48-3795-5977adf80379.png (1200 x 675 file, displayed with width="600" height="338"; alt text "The Texas State Capitol in Austin"; Danny took it, so no credit line). Use a different image only if Danny provides one or the lead topic clearly calls for one; any other image must be his own or public domain or freely licensed with a verified direct https URL, with a small Mist Gray credit line when the license requires attribution. No images of identifiable private individuals or minors, no copyrighted news photos, no AI generated images.
4. "This week in brief" Blue callout panel: Gold eyebrow, white text, the 3 to 5 top line items as short bullets.
4a. "NTXEC at the Capitol" box (only when NTXEC testified that week): Panel Tint box with a 4px Gold left border, Blue heading, short summary, and the clip shown as a 560px wide thumbnail image (the clip's imageUrl from USLege list-clips) with a centered Coral play button overlay built in HTML, the whole image linked to the clip share URL, plus a "Watch the testimony" text link. Email clients do not play embedded video, so always use a linked thumbnail. Member edition only, when NTXEC submitted written testimony: a Blue (not Coral) bulletproof button "Read the written testimony" linked to the PDF; if the PDF link is not in the copy doc, ask Danny for it (he uploads it to Mailchimp Content Studio) and do not invent one.
5. "Action needed" section (member edition only): Blue heading, then each item as a Panel Tint card with a two digit Coral number (01, 02...), bold item title, a small deadline badge, the item's text from the copy doc (context, what districts need to do and who it affects), and a Blue text link labeled with the source's name and date (for example "TEA letter, Oct. 1", "Comptroller news release, Oct. 5" or "Senate Education hearing clip, Oct. 7"), never the bare word "Source".
6. "On the radar" section (the watch list) in the same numbered style, separated by thin Rule Gray lines.
7. "Also of note" (FYI) as short linked bullets.
8. "Upcoming dates" as a simple two column table (date | event) with Rule Gray borders and a Navy header row.
9. One Coral call to action button (bulletproof table button, white bold text) pointing to the most useful resource that week, such as an NTXEC report on ntxec.org, a hearing livestream, or a TEA comment page.
10. Note box (Panel Tint with a 4px Blue left border) with this nonpartisan statement: "NTXEC does not generally adopt positions on legislation. The Brief is a resource for district leaders and the public."
11. Footer on white with a Rule Gray top rule, Mist Gray text: the full color NTXEC logo (the same file as the header, https://static.wixstatic.com/media/23b45f_28503931ac2d4e8783a32b0c55ae6a1d~mv2.png) at 120px, linked to https://www.ntxec.org (do not use the white logo file, which is invisible on white); the line "North Texas Education Coalition"; (945) 248-3761; info@ntxec.org; www.ntxec.org; links to the newsletter archive https://www.ntxec.org/newsletter ; and the Mailchimp merge tags `*|UNSUB|*` (unsubscribe link), `*|UPDATE_PROFILE|*` (update preferences link), and `*|LIST:ADDRESSLINE|*`. Do not type the street address; `*|LIST:ADDRESSLINE|*` fills it in, so typing it would show it twice.

Never build the copy doc's "Notes for Danny" section into either email. Keep the newsletter scannable: a superintendent should get the essentials in under two minutes.

## Quality check

Render the HTML locally with a headless browser (Playwright or a Python tool in the workspace) at 600px and at 375px, take PNG screenshots, look at them, and fix any layout, contrast, or broken image problems. Confirm every link resolves and no dashes appear in the prose.

## Delivering

Send both newsletter HTML files with SendUserFile (display "attach") and the 600px preview screenshots of both (display "render"), then a short message reminding Danny to paste each HTML file into its Mailchimp campaign with "Code your own > Paste in code" and send a test before scheduling.

Never send any email, publish anything, or create or schedule anything in Mailchimp.
