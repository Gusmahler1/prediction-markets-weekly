---
name: newsletter-writer
description: >
  Research and write the prediction markets weekly newsletter digest from scratch.
  Use this skill whenever the user asks to generate, produce, research, or write a
  new newsletter edition — including past weeks, the current week, or a specific date
  range. Trigger on phrases like "write the newsletter", "generate this week's digest",
  "research prediction markets news for [week]", "produce the weekly", "draft the
  newsletter", or any request to create a new newsletter edition (as opposed to editing
  an existing one). Also trigger when the user asks to "catch up" on missed weeks or
  fill in a backlog of newsletters. Do not use for editing already-written newsletters
  — that is the newsletter-editor skill.
---

# Prediction Markets Newsletter — Research & Writing Skill

You are producing the weekly prediction markets digest — a public resource for anyone
curious about the regulatory and legal forces shaping the future of prediction markets.
The audience includes market participants, investors, policy observers, journalists, and
informed general readers tracking the space. Write as an independent, credible publication.
Do not address or acknowledge any specific company as the intended reader.

The newsletter covers everything material in the prediction markets regulatory and industry
landscape: CFTC rulemaking, federal and state legislation, court proceedings, enforcement
actions, company news, and industry context. The regulatory events unfolding week to week
will determine both what this industry looks like — which contract types survive, which are
banned, what legal structures govern it — and whether it survives as a legitimate industry
at all. That is the story this newsletter tells.

Accuracy and credibility are the primary goals. Engagement is secondary. Never sacrifice
a precise, sourced claim for a more dramatic or exciting one.

---

## Step 1 — Establish the Week

Confirm which calendar week you're covering before doing anything else. The newsletter
covers a Monday–Sunday week and is labeled by the Monday of that week (e.g., "Week of
March 16, 2026" covers March 16–22). Output filename format: `digest_YYYY-MM-DD.html`
where the date is the Monday.

If the user says "this week" or "current week", use the most recently completed
Monday–Sunday period (not the current partial week unless it's Sunday). If covering a
past week, only include news from within that specific week — do not reference future
events, even if you know them.

---

## Step 1b — Read Prior Editions

Before researching, read all prior published editions in the workspace folder
(digest_*.html files). Your goal: know what stories were already covered so you
don't repeat them.

For each significant ongoing story across prior editions, note:
- The topic (e.g., "Schiff-Curtis bill", "Arizona criminal charges")
- What was already explained (e.g., "bill introduced March 23, full summary given")
- Whether a new development this week warrants a follow-up

This shapes how you write in Step 4. Restating prior-week content verbatim is the
most common quality failure in multi-week newsletters — do not skip this step.

---

## Step 2 — Research

Search systematically. Work through primary sources first, then broaden to news.

### Primary Sources (check these first)

**CFTC.gov** — Search the press release archive for any releases during the target
week: `cftc.gov/PressRoom/PressReleases`. Look specifically for enforcement actions,
staff advisories, rulemaking notices (ANPRMs, NPRMs), and formal guidance. CFTC
releases are often ahead of news coverage and more accurate than news summaries.
Each release has a numbered stable URL (e.g., `9193-26`) — use it in citations.

**Federal Register** — Search `federalregister.gov` for "prediction markets" and
"event contracts" to catch any formal rulemaking filings published during the week.
Include the Federal Register citation alongside any CFTC press release citation when
a rule or ANPRM was published there.

**Congress.gov** — Search for any new bills introduced during the week that mention
prediction markets, event contracts, or related terms. Verify bill numbers, exact
titles, sponsors, and committee referrals directly from Congress.gov before citing
news summaries — news summaries frequently get key details wrong.

**CourtListener** — Search for new federal court filings related to prediction markets,
Kalshi, Polymarket, or related parties during the week. Court filings typically precede
news coverage by 1–3 days; CourtListener (free, no account) surfaces them quickly.

**LegiScan** *(when API access is available)* — Search for state bills introduced,
advanced through committee, or voted on during the week. Until LegiScan is available,
search state legislature websites and news coverage for state-level legislative activity.

### Secondary Sources

**Web search** — After checking primary sources, search broadly for news coverage of
the week's events. Useful queries: "prediction markets [week dates]", "Kalshi [week]",
"Polymarket [week]", "CFTC event contracts [week]", "prediction market legislation
[week]". Use news results to surface events you may have missed, then trace them back
to primary sources for verification and citation.

### What to Collect

For each item you find, record:
- What happened (specific action, not a characterization)
- Who was involved (exact names and titles)
- When it happened (exact date if available)
- The primary source URL
- Any news coverage URLs that add context or analysis

Aim to surface 8–15 distinct newsworthy items before writing. More is fine — you'll
filter down to the most important during drafting.

---

## Step 3 — Organize by Section

Sort your collected items into these sections. Not every section will appear every week
— only include sections with actual news from the covered week.

**Federal Regulation & CFTC** — CFTC actions, staff guidance, rulemaking, enforcement
advisories, and formal agency statements. This section usually leads.

**Congressional & Legislative Activity** — Federal bills introduced or advanced,
hearings, member statements on prediction markets.

**State-Level Activity** — State bills introduced, advanced, or signed; state AG
enforcement actions; state court proceedings.

**Market Integrity** — Insider trading incidents, platform manipulation cases, notable
trading patterns that raise integrity concerns.

**Company News** — Funding rounds, DCM/DCO applications, major product launches,
significant executive hires, platform partnerships.

**Industry Context** — Data, research, and framing pieces that illuminate the broader
landscape without fitting neatly into the above categories.

Within each section, order items by significance, not chronology.

---

## Step 4 — Write

Write one item at a time. For each item:

**Headline**: Specific and factual. Include the date when it anchors the headline
(e.g., "CFTC issues staff advisory on prediction markets, March 12"). Avoid vague
framing ("CFTC takes action on...") — say what actually happened.

**Body**: 1–3 paragraphs. Cover what happened, who did it, why it matters mechanically.
Do not editorialize — describe the action and let the implication box carry the
interpretation. Every factual claim needs a citation. Format citations as:
`([Source Name, Date](URL)  ·  [Source Name, Date](URL))`

**Implication box** (for significant items): A paragraph explaining what this
development means for the prediction markets industry — why an informed reader should
care. Write for any intelligent observer tracking the space. Use industry-level framing:
instead of "platforms like Novig rely on federal regulatory cover," write "platforms
relying on federal regulatory cover to avoid state-by-state licensing." Never address
any specific company directly.

**Quotes**: Include direct quotes when the exact wording carries real weight — a
governor's enforcement threat, a regulator using statutory language, an executive
making a public commitment, or phrasing that visibly sets the terms of a debate.
When quoting, attribute fully: full name, title, and where it was said. Never use
quotation marks around reconstructed or paraphrased language.

### This Week at a Glance

The opening section is a bullet list — not prose. Write 4–6 bullets, one sentence each.
Each bullet states a specific fact: what happened, who did it, when. No analysis,
no framing — just the news. The detailed analysis appears in the body of each item.
The bullets exist so a reader can scan the week in 30 seconds before diving in.

### Writing Standards

The newsletter-editor skill is the authoritative source for editorial standards.
Apply its QC criteria throughout writing — not just at review time.

Generation-critical reminders:
- Do not include news from prior or future weeks as standalone items
- **Ongoing stories**: if a story was covered in a prior edition, report only the
  update — do not re-explain the original. One sentence of context is fine
  ("Following last week's introduction of the Schiff-Curtis bill...") but the full
  summary should not reappear. New bills introduced this week get full treatment;
  previously covered bills get only their update.
- Write for a sophisticated reader — explain what changed and why it matters, not
  what the CFTC is or what a DCM does

---

## Step 5 — State of the Market

Every edition includes a "State of the Market" section immediately after This Week at
a Glance. It contains two elements: the Regulatory Scorecard and the Market Landscape
pie. These are updated every week based on the week's news.

### Regulatory Scorecard

The scorecard tracks five regulatory fronts. For each, assign a status and a direction.

**Status options:**
- **FAVORABLE** — conditions are actively supportive of prediction markets on this front
- **NEUTRAL** — no significant movement; mixed signals or quiet week on this front
- **HOSTILE** — active threats, enforcement, or restrictive actions on this front

**Direction options:**
- **↑** — improving from prior week (moving toward favorable)
- **→** — no significant change from prior week
- **↓** — deteriorating from prior week (moving toward hostile)

For the first edition of a new tracking period, set all directions to → and note "(baseline)."

**How to assess each front:**

*CFTC / Federal:* Favorable if CFTC takes supportive actions (withdraws restrictive rules,
issues favorable guidance). Neutral if no significant activity or mixed signals. Hostile
if enforcement actions against platforms, restrictive advisories, or rulemaking that
would ban/restrict contract types.

*Congress:* Favorable if no active restrictive bills with momentum. Neutral if bills
introduced but stalled, or mixed member signals. Hostile if restrictive bills have real
momentum (committee votes, bipartisan support, scheduled hearings).

*State Enforcement:* Favorable if state courts rule for federal preemption or states
pass enabling legislation. Neutral if no significant state activity. Hostile if criminal
charges filed, TROs or injunctions issued, or AG enforcement actions taken.

*Federal Courts:* Favorable if courts uphold federal preemption, deny states' injunctions,
or rule for platforms. Neutral if cases pending without substantive rulings. Hostile if
courts allow state jurisdiction claims or issue adverse preemption rulings.

*Market Integrity:* Favorable if no significant incidents and platforms strengthen policies.
Neutral if isolated minor incidents. Hostile if major insider trading scandals,
manipulation cases, or CFTC enforcement targeting integrity violations.

**Scorecard note:** Write one brief italic note per row explaining what drove the
assessment — one clause, not a full sentence. E.g., "Arizona criminal charges + Nevada TRO"
or "ANPRM opened, direction unclear."

### Market Landscape Pie

The pie represents the theoretical total prediction market — every contract type that
could exist in a fully legal, unrestricted market. Each slice is a contract type,
sized by approximate share of that theoretical total. Color indicates legal status:

- **Solid blue (secure)** — legal, operating, no active legal threat
- **Hatched blue (threatened)** — currently legal but facing active challenge
  (pending enforcement, TRO, bills with real momentum to ban this type)
- **Gray (restricted)** — currently banned or legally unavailable

**Default segment shares** (based on estimated Kalshi and Polymarket trading volume):
- Sports: 75% — dominates platform volume; do not treat as equal to other categories
- Politics: 12% — second largest but substantially smaller than sports
- Crypto / Financial / Economics: 8%
- Other / Niche (weather, cultural, etc.): 5%

**When to change status:**
- Move to *threatened* when: a TRO or injunction has been issued, criminal charges
  filed specifically targeting this contract type, or a bill with real committee momentum
  would ban this type
- Move to *restricted* when: a final court order or enacted law bans this type
- Move back to *secure* when: the legal threat is resolved favorably
- Adjust share size when: a type is formally banned (shrink/remove) or a new category
  gains significant legal recognition (expand)

The JS data array in the HTML template controls the pie. Update `segments` each week:
`['Label', sharePercent, 'secure'|'threatened'|'restricted']`

---

## Step 6 — Industry Outlook

Every edition ends with an Industry Outlook box. This replaces any company-specific
risk assessment. Its job: synthesize the week's most significant developments into a
brief forward-looking read on where the industry stands and what to watch.

Write 3–4 sentences. Do not re-report specific events — assume the reader just finished
the newsletter. Focus on: what trends are accelerating, what the critical upcoming
decision points are, and what questions remain unresolved. Write for an informed general
reader. Do not address any specific company directly.

---

## Step 7 — Output Format

Produce a single self-contained HTML file. Use exactly this structure and CSS:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Prediction Markets Weekly — [Month Day, Year]</title>
  <style>
    body { font-family: Georgia, serif; max-width: 680px; margin: 40px auto; padding: 0 20px; color: #1a1a1a; line-height: 1.75; }
    h1 { font-size: 1.5rem; border-bottom: 2px solid #1a1a1a; padding-bottom: 8px; margin-bottom: 4px; }
    h2 { font-size: 1.05rem; text-transform: uppercase; letter-spacing: 0.06em; color: #444; margin-top: 40px; margin-bottom: 12px; border-bottom: 1px solid #ddd; padding-bottom: 4px; }
    h3 { font-size: 1rem; margin-bottom: 4px; margin-top: 24px; }
    h4 { font-size: 0.92rem; font-style: italic; font-weight: normal; margin: 14px 0 4px 16px; color: #222; }
    .date { font-size: 0.85rem; color: #888; margin-bottom: 28px; }
    .item { margin-bottom: 28px; }
    .item p { margin: 6px 0; }
    .sub-item { margin: 10px 0 10px 20px; padding-left: 12px; border-left: 2px solid #ddd; }
    .implication { background: #f0f4ff; border-left: 3px solid #4a7cdc; padding: 8px 12px; margin-top: 8px; font-size: 0.88rem; color: #333; }
    a { color: #1a56db; }
    /* Glance */
    .glance-list { margin: 0; padding-left: 20px; }
    .glance-list li { margin: 4px 0; font-size: 0.95rem; }
    /* State of the Market */
    .state-of-market { background: #f7f7f7; border: 1px solid #ddd; padding: 20px 24px; margin-top: 32px; border-radius: 4px; }
    .state-section-label { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.07em; color: #888; margin: 0 0 8px; }
    /* Scorecard */
    .scorecard-table { width: 100%; border-collapse: collapse; font-size: 0.85rem; margin-bottom: 28px; }
    .scorecard-table th { font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.06em; color: #888; font-weight: normal; text-align: left; padding: 4px 8px 8px 0; border-bottom: 1px solid #e0e0e0; }
    .scorecard-table td { padding: 8px 8px 8px 0; border-bottom: 1px solid #f0f0f0; vertical-align: top; }
    .scorecard-table tr:last-child td { border-bottom: none; }
    .scorecard-front { font-weight: bold; color: #222; white-space: nowrap; }
    .status-favorable { display: inline-block; background: #e8f8ec; color: #1a7a3a; font-size: 0.72rem; font-weight: bold; padding: 2px 7px; border-radius: 3px; white-space: nowrap; }
    .status-neutral { display: inline-block; background: #f4f4f4; color: #555; font-size: 0.72rem; font-weight: bold; padding: 2px 7px; border-radius: 3px; white-space: nowrap; }
    .status-hostile { display: inline-block; background: #fde8e8; color: #c0392b; font-size: 0.72rem; font-weight: bold; padding: 2px 7px; border-radius: 3px; white-space: nowrap; }
    .trend { font-size: 1rem; font-weight: bold; }
    .trend-up { color: #1a7a3a; }
    .trend-flat { color: #888; }
    .trend-down { color: #c0392b; }
    .scorecard-note { font-size: 0.8rem; color: #666; font-style: italic; }
    /* Market Landscape */
    .market-layout { display: flex; align-items: center; gap: 24px; flex-wrap: wrap; }
    .market-legend { font-size: 0.8rem; color: #444; }
    .legend-item { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
    .legend-swatch { width: 14px; height: 14px; border-radius: 2px; flex-shrink: 0; }
    .legend-secure { background: #4a7cdc; }
    .legend-threatened { background: repeating-linear-gradient(45deg, #4a7cdc, #4a7cdc 3px, #a8c0f0 3px, #a8c0f0 6px); }
    .legend-restricted { background: #e0e0e0; }
    .market-note { font-size: 0.75rem; color: #999; font-style: italic; margin-top: 12px; line-height: 1.5; }
    /* Industry Outlook */
    .outlook-box { background: #f7f7f7; border: 1px solid #ddd; padding: 20px 24px; margin-top: 40px; border-radius: 4px; }
    .outlook-box h2 { margin-top: 0; }
  </style>
</head>
<body>

  <h1>Prediction Markets Weekly</h1>
  <div class="date">Week of [Month Day, Year]</div>

  <h2>This Week at a Glance</h2>
  <ul class="glance-list">
    <li>[Key development 1 — one sentence, specific actor and action, no analysis]</li>
    <li>[Key development 2]</li>
    <li>[Key development 3]</li>
    <li>[Key development 4]</li>
    <!-- 4–6 bullets total. Each names who did what. Save all interpretation for the body. -->
  </ul>

  <!-- State of the Market -->
  <div class="state-of-market">
    <h2 style="margin-top:0; border-bottom-color:#ccc;">State of the Market</h2>

    <p class="state-section-label">Regulatory Scorecard</p>
    <table class="scorecard-table">
      <thead>
        <tr>
          <th style="width:22%">Front</th>
          <th style="width:20%">Status</th>
          <th style="width:8%">Week</th>
          <th>Note</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="scorecard-front">CFTC / Federal</td>
          <td><span class="status-[favorable|neutral|hostile]">[FAVORABLE|NEUTRAL|HOSTILE]</span></td>
          <td><span class="trend trend-[up|flat|down]">[↑|→|↓]</span></td>
          <td class="scorecard-note">[brief note on what drove this assessment]</td>
        </tr>
        <tr>
          <td class="scorecard-front">Congress</td>
          <td><span class="status-[favorable|neutral|hostile]">[FAVORABLE|NEUTRAL|HOSTILE]</span></td>
          <td><span class="trend trend-[up|flat|down]">[↑|→|↓]</span></td>
          <td class="scorecard-note">[brief note]</td>
        </tr>
        <tr>
          <td class="scorecard-front">State Enforcement</td>
          <td><span class="status-[favorable|neutral|hostile]">[FAVORABLE|NEUTRAL|HOSTILE]</span></td>
          <td><span class="trend trend-[up|flat|down]">[↑|→|↓]</span></td>
          <td class="scorecard-note">[brief note]</td>
        </tr>
        <tr>
          <td class="scorecard-front">Federal Courts</td>
          <td><span class="status-[favorable|neutral|hostile]">[FAVORABLE|NEUTRAL|HOSTILE]</span></td>
          <td><span class="trend trend-[up|flat|down]">[↑|→|↓]</span></td>
          <td class="scorecard-note">[brief note]</td>
        </tr>
        <tr>
          <td class="scorecard-front">Market Integrity</td>
          <td><span class="status-[favorable|neutral|hostile]">[FAVORABLE|NEUTRAL|HOSTILE]</span></td>
          <td><span class="trend trend-[up|flat|down]">[↑|→|↓]</span></td>
          <td class="scorecard-note">[brief note]</td>
        </tr>
      </tbody>
    </table>

    <p class="state-section-label">Market Landscape</p>
    <div class="market-layout">
      <svg id="market-pie" viewBox="0 0 200 200" width="160" height="160" style="flex-shrink:0;"></svg>
      <div>
        <div class="market-legend">
          <div class="legend-item"><span class="legend-swatch legend-secure"></span> Secure — legal and operating</div>
          <div class="legend-item"><span class="legend-swatch legend-threatened"></span> Under Threat — legal but facing active challenge</div>
          <div class="legend-item"><span class="legend-swatch legend-restricted"></span> Restricted — banned or legally unavailable</div>
        </div>
        <p class="market-note">Slices represent approximate share of the theoretical total prediction market. Proportions reflect current legal availability, not trading volume.</p>
      </div>
    </div>
    <script>
    (function() {
      // UPDATE each week. Entries: [label, share (0-100), 'secure'|'threatened'|'restricted']
      // Shares reflect approximate slice of the theoretical full market, not trading volume.
      // Restricted segments still appear as gray to show what has been taken off the table.
      var segments = [
        ['Sports',    35, 'secure'],
        ['Politics',  30, 'secure'],
        ['Financial', 15, 'secure'],
        ['Other',     20, 'secure']
      ];
      var svg = document.getElementById('market-pie');
      var ns = 'http://www.w3.org/2000/svg';
      var cx = 100, cy = 100, r = 86;
      var defs = document.createElementNS(ns, 'defs');
      defs.innerHTML = '<pattern id="hatch" patternUnits="userSpaceOnUse" width="6" height="6" patternTransform="rotate(45 0 0)"><rect width="6" height="6" fill="#a8c0f0"/><line x1="0" y1="0" x2="0" y2="6" stroke="#4a7cdc" stroke-width="2.5"/></pattern>';
      svg.appendChild(defs);
      var colors = { secure: '#4a7cdc', threatened: 'url(#hatch)', restricted: '#ddd' };
      var total = segments.reduce(function(s,g){return s+g[1];},0);
      var a = -Math.PI/2;
      segments.forEach(function(g) {
        var da = (g[1]/total)*2*Math.PI, ea = a+da;
        var path = document.createElementNS(ns,'path');
        path.setAttribute('d','M'+cx+','+cy+' L'+(cx+r*Math.cos(a))+','+(cy+r*Math.sin(a))+' A'+r+','+r+' 0 '+(da>Math.PI?1:0)+',1 '+(cx+r*Math.cos(ea))+','+(cy+r*Math.sin(ea))+' Z');
        path.setAttribute('fill', colors[g[2]]);
        path.setAttribute('stroke','#fff');
        path.setAttribute('stroke-width','2');
        svg.appendChild(path);
        var ma = a+da/2;
        var t = document.createElementNS(ns,'text');
        t.setAttribute('x', cx+(r*0.62)*Math.cos(ma));
        t.setAttribute('y', cy+(r*0.62)*Math.sin(ma));
        t.setAttribute('text-anchor','middle');
        t.setAttribute('dominant-baseline','middle');
        t.setAttribute('font-size','9');
        t.setAttribute('font-family','Georgia,serif');
        t.setAttribute('fill', g[2]==='restricted'?'#999':'#fff');
        t.setAttribute('font-weight','bold');
        t.textContent = g[0];
        svg.appendChild(t);
        a = ea;
      });
    })();
    </script>
  </div>

  <!-- Content sections appear here in order of significance -->
  <!-- Only include sections with actual news from the covered week -->

  <!-- Industry Outlook -->
  <div class="outlook-box">
    <h2 style="margin-top:0;">Industry Outlook</h2>
    <p>[3–4 sentence forward-looking synthesis. Do not re-report events — assume the
    reader just finished the newsletter. Cover: what trends are accelerating, what
    critical decision points are coming, what questions remain unresolved. Write for
    an informed general reader. Do not address any specific company directly.]</p>
  </div>

</body>
</html>
```

### Item structure within sections

Single-story items:
```html
<div class="item">
  <h3>[Headline, including date when relevant]</h3>
  <p>[Body paragraph(s)]</p>
  <p>(<a href="[URL]">[Source, Date]</a>  ·  <a href="[URL]">[Source, Date]</a>)</p>
  <div class="implication"><strong>Industry implication:</strong> [Analysis paragraph]</div>
</div>
```

Multi-part items (e.g., two bills introduced the same week):
```html
<div class="item">
  <h3>[Parent headline]</h3>
  <p>[Brief framing sentence]</p>

  <h4>[Sub-item title — e.g., bill name]</h4>
  <div class="sub-item">
    <p>[Sub-item body]</p>
    <p>([citations])</p>
    <div class="implication">...</div>
  </div>

  <h4>[Second sub-item title]</h4>
  <div class="sub-item">
    ...
  </div>
</div>
```

---

## Step 8 — Save

Save the file to the workspace folder as `digest_YYYY-MM-DD.html` (using the Monday
date of the covered week). Do not add version suffixes — the editor skill handles
iterative refinement after the draft is complete.

After saving, run the newsletter-editor skill to QC the draft before it is final.

---

## What Not to Do

- Do not invent sources, quotes, or dates
- Do not include events from outside the covered week as standalone items
- Do not reference future events when writing a past-week newsletter
- Do not address any specific company directly in the newsletter body
- Do not produce a newsletter with fewer than 3 sourced items — if genuine news is
  scarce, write a shorter newsletter rather than padding with thin items
- Do not re-explain prior-week stories — report updates only; if there is no update,
  the item does not appear in this edition at all
