# Newsletter Corrections Log

This file tracks recurring edits made by the editor after AI drafting.
The newsletter-writer skill reads this before every draft to avoid known patterns.
Corrections are extracted by diffing the AI-generated baseline against the editor's saved version.

---

## How This Works

After Gus saves his edits each week (via the "Save Edits" button in the newsletter),
Claude diffs the baseline file (digest_YYYY-MM-DD_baseline.html) against the
downloaded edited file, extracts patterns, and appends them here.

Patterns that appear more than once become permanent rules in the newsletter-writer
and newsletter-editor skills.

---

## Active Corrections (applied to all future drafts)

### Scope discipline
- Never include prior-week news as a standalone glance item or section item.
  Prior-week events may appear as one sentence of context inside a current-week item only.
- Bills introduced before the newsletter's Monday start date are prior-week news,
  even if they remain active. Frame them as "bills active in Congress" with a note
  on when they were introduced.
- **Date verification (added after week of March 30 error):** Before finalizing any draft,
  explicitly list every cited source date and confirm it falls within the target Monday–Sunday
  window. Sources outside the window must be cut or demoted to context only. The newsletter-editor
  must also run this check as a mandatory first step before QC.
- **Week identification:** Confirm the target week by checking today's date. The newsletter covers
  the most recently completed Monday–Sunday period. If today is Sunday, the completed week ends today.
  Never draft content from the current partial week unless today is Sunday and the week is complete.

### Pie chart
- Pie slices represent estimated trading volume share per segment, based on Kalshi and Polymarket data.
  Do not describe them as "theoretical total prediction market" or reference "legal availability."
- The market note reads: "Slices represent estimated trading volume share per segment, based on Kalshi and Polymarket data."
- Default segment sizes reflect actual platform volume distribution: Sports ~75%, Politics ~12%,
  Crypto/Financial ~8%, Other/Niche ~5%. Do not use equal or balanced splits — sports dominates.

### Scorecard direction arrows
- Do not assign ↑ (improving) to Federal Courts unless a court has issued a ruling
  favorable to platforms. Filing a lawsuit = → (flat) until a ruling is issued.
- Do not assign ↓ (deteriorating) to Congress unless bills have advanced to committee
  votes or floor votes this week. Bill introductions alone = → (flat).

### Unsupported superlatives
- Never use "first major," "unprecedented," or "historic" without a cited source
  that explicitly uses that language.

### Jargon
- Always explain the "Eddie Murphy rule" on first use:
  '(informally called the "Eddie Murphy rule," a reference to the 1983 film Trading Places
  in which commodity market insider trading drives the plot)'
- "Iowa Electronic Markets" should be glossed on first use:
  "(a pioneering academic prediction market at the University of Iowa)"

### Title & branding
- The newsletter title is always: <h1>Prediction Markets Weekly</h1>
- Immediately followed by: <div class="subtitle">The Regulatory Battle</div>

---

### Headlines
- Do not include specific dates in section headlines. Dates belong in the body paragraph only.
  Wrong: "CFTC Launches Innovation Task Force, March 24"
  Right: "CFTC Launches Innovation Task Force with Prediction Markets as Explicit Focus"
- Do not include descriptors like "Backed by Industry CEOs" or "in One Week" in headlines —
  these read as editorializing. Let the body carry the details.
- For the State-Level Activity section, use the official's name without the full title in the headline
  when context makes the role clear: "Newsom Issues..." not "California Governor Newsom Issues..."

### Glance bullets
- No dates at the end of glance bullets. Bullets state the news only; dates appear in body paragraphs.
  Wrong: "CFTC launches Innovation Task Force, March 24."
  Right: "CFTC Chairman Selig launches Innovation Task Force with prediction markets as explicit focus."

### Date field format
- Use "Month D-D" format (e.g., "March 23-29"), not "Week of Month D, Year".

### Scorecard notes
- Do not include "(baseline)" in scorecard notes. If it is the first edition, the direction arrows
  (all →) convey that implicitly.

### Implication boxes — length discipline
- Cut implication boxes when they re-state what the body already makes clear. The final
  sentence or two of an implication box is often redundant — trim aggressively.
- Avoid naming both specific companies and the industry in the same implication box.
  Choose one frame and stick to it.

---

## Weekly Edit Log

### Week of March 30, 2026 (first tracked edition)

Pre-publication QC corrections (AI self-identified and applied before user review):
- Kalshi $1B raise (March 19) and 5(c) Capital (March 23) incorrectly included as
  current-week standalone items → removed, demoted to context.
- STOP Corrupt Bets Act (March 26), Schiff-Curtis bill (March 27), PREDICT Act (March 25)
  framed as current-week introductions → reframed as "active in Congress."
- Federal Courts scorecard direction incorrectly set to ↑ on lawsuit filing → changed to →.
- "First major federal enforcement action" was unsupported superlative → removed.
- "Proportions reflect current legal availability, not trading volume" deleted per editor preference.
- "Ethically superior" characterization of Kalshi → softened to factual positioning language.

Post-user-edit diff:
*(Newsletter was redrafted for wrong week — see March 23 entry below.)*

### Week of March 23, 2026

Post-user-edit diff (applied to digest_2026-03-23.html):
- Date field: "Week of March 23, 2026" → "March 23-29"
- All glance bullets: specific dates removed from end of each bullet
- All section headlines: dates stripped (e.g. ", March 24" removed); "in One Week" removed from Congressional headline; "Backed by Industry CEOs" removed from 5(c) Capital headline; "California Governor" dropped from Newsom headline
- Scorecard: "(baseline)" removed from all five row notes
- CFTC section: trailing ANPRM sentence cut from second paragraph
- Congressional implication: last two sentences trimmed
- Market Integrity implication: tightened, removed "gap" framing
- 5(c) Capital implication: shortened; removed "not a regulatory flash-in-the-pan" framing
