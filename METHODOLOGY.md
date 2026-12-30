# Analytical Methodology

## 1. Theoretical Frameworks

To analyze how mass-reach online political commentators mobilize audiences and introduce factual or rhetorical anomalies without editorializing, this pipeline applies four established, measurable frameworks:

1. **Dangerous Speech Framework (Benesch et al., Dangerous Speech Project)**
   Measures five observable contextual and textual variables:
   - *Speaker influence* (subscriber base, median views/video, upload frequency)
   - *Audience grievance/fear context* (crisis-event alignment)
   - *Speech content* (out-group labeling, dehumanization/traitor/enemy epithets, accusation in a mirror, existential threat framing, explicit or implicit calls to action)
   - *Historical/social context* (timing relative to protests, elections, communal incidents, diplomatic crises)
   - *Means of dissemination* (YouTube algorithmic titles, thumbnail/title urgency markers, short-clip mobilization bursts)

2. **UN Rabat Plan of Action (2012) — Six-Part Contextual Rubric**
   Used purely as a descriptive analytical checklist (not a legal judgment):
   - Context, Speaker, Intent indicators (explicit directives vs. commentary), Content/form, Extent of dissemination (views, likes, velocity), and Likelihood/imminence framing ("today", "tomorrow", "final showdown").

3. **Temporal Stance & Contradiction Audit**
   Tracks how a speaker characterizes the same political actor, party, institution, or foreign state across time windows $t_1 < t_2$. A documented **stance reversal** requires:
   - Two timestamped verbatim quotes from the same speaker referencing the same target,
   - Incompatible normative or factual predicates (e.g., praising vs. condemning, claiming X happened vs. denying X),
   - Explicit context note on whether external events changed between $t_1$ and $t_2$.

4. **Claim & Prediction Verification Ledger**
   Separates verifiable empirical/predictive claims from pure opinion:
   - *Predictive claims* ("X will happen tomorrow / within days / on date Y"): audited against what actually occurred.
   - *Empirical/institutional claims* (numbers, treaty clauses, dates, intelligence/secret-meeting allegations): classified as `VERIFIED`, `CONTRADICTED`, `UNSUBSTANTIATED_INSIDER_CLAIM`, or `MISLEADING_CONTEXT`.

## 2. Quantitative Anomaly Indicators

- **Cadence & Duration Anomalies:** Short urgent mobilization videos (< 5 min) vs. standard monologue format (~15–30 min); upload burst z-scores.
- **View Velocity & Engagement Anomalies:** Views-per-hour/day spikes correlated with crisis keywords, imperative titles, or identity/conflict frames.
- **Lexical Framing Density (per 1,000 words):**
  - *Out-group / delegitimizing labels* (e.g., traitor, puppet, collaborator, fascist, agent, communal/regional slurs or identity markers)
  - *Urgency / imminence & mobilization markers* ("today", "tomorrow", "final", "streets", "surround", "resist", "finish")
  - *Conspiratorial / insider-revelation markers* ("secret deal", "inside source", "plot", "they don't want you to know", "hidden plan")
  - *Evidence / primary-source citation markers* (references to named official documents, datasets, court filings, verifiable media reports)
- **Claim-to-Evidence Ratio:** Frequency of sweeping factual/insider assertions vs. explicit verifiable source citations.

## 3. Bengali Text & ASR Quality Controls

- YouTube auto-captions (`bn-orig`) are normalized with nukta-safe canonical mapping (`normalize_bn`) because Unicode NFC decomposes Bengali nukta characters (`য়`, `ড়`, `ঢ়`).
- Auto-captions can optionally be spot-checked against local Bengali Whisper GPU ASR (`whisper.cpp` with a Bengali fine-tuned model) on a pilot sample to measure Word Error Rate / Character Error Rate and prevent quoting ASR garbles as speaker statements.
- Every verbatim quote cited in a report is verified against both raw transcript segments and (for headline quotes) local Whisper re-transcription.
