# The Architecture of Manufactured Outrage: An Empirical Audit of Identity-Based Political Mobilization on YouTube

### Case Study: `@PinakiBhattacharya` (1,203 Videos · 1.04 Billion Views · 250,503 Audited Bengali Words) Through the Lens of Amartya Sen's *Identity and Violence* (2006)

> **Research Scope & Standards:** This repository is a reproducible, empirical political-discourse and media-forensics study examining *how* high-reach online political commentators mobilize mass audiences, construct singular out-group identities, escalate rhetoric while maintaining plausible deniability, and sustain engagement through rolling crises. Every quantitative metric, video ID, timestamp (`t=<sec>`), and verbatim Bengali transcript excerpt below is deterministically verified against the local SQLite transcript corpus via [`scripts/06_verify_quotes.py`](scripts/06_verify_quotes.py). Analysis follows established academic and international frameworks—Amartya Sen's *Identity and Violence: The Illusion of Destiny* (2006), Susan Benesch's Dangerous Speech framework, and the UN Rabat Plan of Action (2012)—without editorial invective, psychiatric labeling, or unverified assertions.

---

## Executive Summary

In ***Identity and Violence: The Illusion of Destiny*** (W. W. Norton, 2006), Amartya Sen rejects the view that identity-based conflict erupts spontaneously from fixed, primordial divisions. Instead, Sen argues that violence and mass hostility are **deliberately cultivated** through what he terms the **solitarist illusion**: the systematic **miniaturization of human beings**—who in reality hold rich, overlapping, plural affiliations (citizenship, profession, language, region, constitutional values, class, faith, personal ethics)—into a single, overarching, belligerent identity box. Once plural individuals are compressed into one binary camp ("us" vs. "them"), reasoned choice (*Chapter 2: Making Sense of Identity*; *Chapter 9: Freedom to Think*) gives way to an engineered sense of existential destiny.

This study tests Sen's theoretical architecture empirically in the era of algorithmic mass video, auditing the complete public catalog of Bangladeshi exile political commentator **Pinaki Bhattacharya** (`@PinakiBhattacharya`, `UCUbtdbJRpaXiUI_IlBOvPpA`, **4.44 million subscribers**) as of **2026-12-29**:

| Corpus Metric | Verified Value |
|---|---:|
| Full channel catalog audited | **1,203 videos** |
| Videos with public view counts (`view_count IS NOT NULL`) | **1,098 videos** (105 null/unlisted-count entries) |
| Cumulative channel views | **1,040,622,189** (~1.041 billion) |
| Median / Mean views (view-reported videos) | **831,000** / **947,743** |
| Videos ≥ 1,000,000 views | **423** (**38.5%** of view-reported; **35.2%** of all 1,203) |
| Videos ≥ 3,000,000 views (Max) | **23** (**6,200,000**) |
| Clean Bengali-script transcripts analyzed (stratified sample) | **94 videos** (**250,503 words**, 5,762 timestamped segments) |
| Temporal coverage of transcribed corpus | Late 2022 – **2026-12-29** (catalog rows 1–905) |
| Deterministic quote/citation verification (`06_verify_quotes.py`) | **100% PASS (0 errors)** |

### Six Core Empirical Findings

1. **Solitarist Miniaturization at Scale (Sen, Ch. 1–2):** Across 250,503 audited Bengali words, routine disagreements over foreign policy, constitutional procedure, policing, or historiography are systematically compressed into one binary loyalty test—authentic/majority/July "us" vs. foreign-agent/traitor/fascist "them" (`খুনি` 92x, `ফ্যাসিস্ট` 91x, `বাঙ্গু` 58x, `এজেন্ট` 38x, `দালাল` 33x, `বাকশালী` 33x, `গোলাম` 23x). Framing, mobilization, conspiracy, and prediction markers outnumber epistemic source citations by **9.13:1** on average (median **5.07:1**).
2. **Self-Defined Coded Violence Euphemisms + The "Disclaimer Sandwich":** The speaker explicitly defines the inverted slang phrase `"জয় বাংলা"` on-air as *"destruction, looting, vandalism"* ([`rTcprWQhJEY` @ 12:24](https://youtu.be/rTcprWQhJEY?t=744)) and uses `"জয় বাংলা হইয়া গেছিল"` to describe the 1975 killing of Maj. Gen. Khaled Mosharraf ([`jfl4rSFwuwA` @ 08:22](https://youtu.be/jfl4rSFwuwA?t=502))—then **16 minutes later in the exact same broadcast** instructs viewers to `"জয় বাংলা করে দেবেন। কোনো পারমিশনের অপেক্ষা করবেন না"` anyone attempting an "elite settlement" ([`jfl4rSFwuwA` @ 25:00](https://youtu.be/jfl4rSFwuwA?t=1500)). Short tactical clips (`<= 5 min`) exhibit a **7.6x spike** in mobilization-urgency density (`23.07` vs. `3.05` hits per 1,000 words), pairing 115 seconds of religious-majority mobilization (*Pharaoh, Nimrod, Qawmi brothers, Ababil, Takbir*) with a 19-second moderation-safety caveat ([`VZiG9PYXifI`](https://youtu.be/VZiG9PYXifI?t=96)).
3. **Reactive Civilizational Partitioning & Cultural Erasure (Sen, Ch. 3, 5, 6):** Exemplifying Sen's critique of *civilizational confinement* and *reactive anti-Western/anti-Other identity*, the channel splices fringe Indian extremist clips to manufacture existential dread, titles an India-Pakistan clash *"Ghazwatul Hind has begun"* ([`3AD4cqkD8QU`](https://youtu.be/3AD4cqkD8QU?t=62), 1.2M views), deploys anti-Hindu communal tropes (`গোমুত্র`/`গোবর`) against a named Dhaka University student ([`0F8eR-VHQ-Y`](https://youtu.be/0F8eR-VHQ-Y?t=0), 1.4M views), and demands purging shared linguistic and cultural symbols—including the term `"মুক্তিযুদ্ধ"` (Liberation War, [`4nR_Nb-CgFs`](https://youtu.be/4nR_Nb-CgFs?t=18)) and the national anthem ([`rDDnrhWREtI`](https://youtu.be/rDDnrhWREtI?t=1335)).
4. **The Rolling Imminent Deadline & Unfalsifiable Conspiracy Loop:** Across 7 weeks (2026-11-11 to 2026-12-29), **10 consecutive videos** totaling **16,312,172 views** cycled through mutually incompatible headlines about Sheikh Hasina (*"Returning in December"* → *"Is she dead?"* → *"Plan Leaked: Meherpur border"* → *"Alternative route"* → *"Held captive in India?"* → *"Coming in two days!!??"* → *"Final showdown today"*). When the predicted Dec 16 Meherpur crossing failed to occur, the speaker claimed credit for border deployments and launched "Plan B"—converting falsification into self-validation.
5. **Permanent Enemy Rotation (2024 → 2026 Stance Reversals):** Nearly every domestic political actor—**BNP/Tarique Rahman**, **Prof. Muhammad Yunus's Interim Government**, **Army Chief Gen. Waker-uz-Zaman**, and **1971/Six-Point historiography**—rotated from defended or acknowledged status in August 2024 into "compromised / Delhi-aligned / fraudulent" status once they diverged from the speaker's line.
6. **Verifiable Factual & Historical Distortions:** Documented primary-source errors include mocking critics for never reading Jinnah's 1948 Dhaka speeches while getting the Curzon Hall date wrong (`"26শে মার্চ"` instead of **March 24, 1948**, [`0F8eR-VHQ-Y` @ 06:12](https://youtu.be/0F8eR-VHQ-Y?t=372)) and contradicting the video's own title in the same sentence, as well as dismissing documented pre-1971 East-West Pakistan economic disparity as a *"fake narrative"* ([`iKSzYN6pY8Q` @ 19:35](https://youtu.be/iKSzYN6pY8Q?t=1175)).

---

## 1. Theoretical Framework: Amartya Sen's *Identity and Violence* Meets Algorithmic Video

Amartya Sen's central insight in *Identity and Violence* (2006) is that identity-driven hostility is not an anthropological accident; it is a **cognitive and rhetorical technology**. Mapping Sen's chapters directly onto observable YouTube mechanics explains *why* every anomaly in this corpus fits together as a single operational system:

```mermaid
flowchart LR
    A["1. Algorithmic Crisis Hook<br/>38.8% '?' rumor titles<br/>Rolling deadlines"] --> B["2. Mirror-Outrage Splicing<br/>External extremist clips<br/>(Sen Ch. 5: Reactive Identity)"]
    B --> C["3. Solitarist Miniaturization<br/>Plural citizens -> binary camps<br/>(Sen Ch. 1-2: Illusion of Destiny)"]
    C --> D["4. Coded Escalation + Shield<br/>Self-defined violent slang + 7.6x short clips<br/>+ 19s moderation caveat"]
    D --> E["5. Unfalsifiable Prophecy Loop<br/>Happens = 'I leaked it'<br/>Fails = 'My video foiled it'"]
    E --> F["6. Permanent Enemy Rotation<br/>Yunus / BNP / Army / 1971<br/>Suppresses plural reason (Sen Ch. 9)"]
    F --> A
```

| Sen (2006) Concept & Chapter | Theoretical Mechanism | Observed Empirical Signature in `@PinakiBhattacharya` |
|---|---|---|
| **Solitarist Illusion & Miniaturization** (Ch. 1: *The Violence of Illusion*) | Compresses multi-dimensional individuals into a single, rigid allegiance box so out-group hostility feels natural and obligatory. | Political, diplomatic, and legal differences reduced to binary treason/identity labels (`ফ্যাসিস্ট`, `বাঙ্গু`, `দিল্লিদাস`, `এজেন্ট`, `দালাল`); gendered/familial labeling (`বাকশালী বধু দিল্লিদাসি`, `VOZY4lWVsVg`, `9.66` out-group hits/1k words). |
| **Illusion of Destiny vs. Reasoned Choice** (Ch. 2: *Making Sense of Identity*) | Treats identity as an inescapable fate to be "discovered" and obeyed rather than an affiliation weighed by critical reason. | Constitutionalists and skeptics framed as enemies of destiny (`"সংবিধানের পথে যারা হাঁটাচ্ছে তারা বিপ্লবের শত্রু"`, `mSDOAAvLqYk`); majority identity invoked as absolute moral warrant (`"আমরাই এই দেশের সংখ্যাগরিষ্ঠ জনগণ"`, `VZiG9PYXifI`). |
| **Civilizational Confinement** (Ch. 3) & **Culture as Captivity** (Ch. 6) | Forces plural, syncretic societies into hermetically sealed religious/civilizational blocks, purging shared cultural heritage. | Reclassifying `"মুক্তিযুদ্ধ"` (Liberation War) as `"ভারতের ধর্মীয় ব্যাকরণ"` / `"ভাষাগত প্রতারণা"` (`4nR_Nb-CgFs`); demanding removal of `"আমার সোনার বাংলা"` (`rDDnrhWREtI`); reversing 1971 and Six-Point historiography (`L3A7_ELcaE4` → `iKSzYN6pY8Q`). |
| **Reactive Self-Definition** (Ch. 5: *West and Anti-West*) | Allows an external adversary's hostility to dictate domestic identity—creating a mirror-image extremism that feeds on external provocation. | Splicing fringe Indian extremist threats ("turn Bangladesh into Gaza", `VOZY4lWVsVg`) and Hindutva coercion clips (`-ZtzPxFvrJw`) directly into attacks on Bangladeshi ministers, parties, and domestic intellectuals; invoking `"Ghazwatul Hind"` (`3AD4cqkD8QU`). |
| **Cultivation of Violence by Artisans of Identity** (Ch. 1 & Ch. 9: *Freedom to Think*) | Violence requires active organizational and rhetorical entrepreneurship that keeps fear hot and suppresses plural civic reasoning. | Self-defined violent euphemism (`জয় বাংলা করে দেবেন`) + explicit physical instructions (`বাঁশ হাতে রাইখেন`, `IaTK3nSCmDo`) + `<5m` urgency bursts (**7.6x** mobilization density) + perpetual enemy rotation so no domestic institution stabilizes. |

---

## 2. Channel-Wide Quantitative Profile (N = 1,203 Uploads; 94 Transcribed)

### 2.1 Full Catalog Title & Engagement Anatomy (1,203 Videos, 1.041 Billion Views)

Every upload on `@PinakiBhattacharya/videos` was indexed via [`scripts/01_fetch_catalog.py`](scripts/01_fetch_catalog.py). Analyzing title framing across all 1,203 videos reveals the economic incentive structure driving escalation:

| Title Signal / Target Frame | Videos | Share of 1,203 | Mean Views | vs. Channel Median (831K) |
|---|---:|---:|---:|---:|
| Yunus / Interim Government | 50 | 4.2% | **1,649,018** | **+98.4%** |
| Army / Gen. Waker / Coup | 38 | 3.2% | **1,530,453** | **+84.2%** |
| BNP / Tarique / Khaleda | 132 | 11.0% | **1,196,003** | **+43.9%** |
| Secret / leak / inside plot (`ফাঁস`, `গোপন`, `চক্রান্ত`) | 22 | 1.8% | **1,186,514** | **+42.8%** |
| Imminence / collapse / death / final showdown | 68 | 5.7% | **1,001,742** | **+20.5%** |
| Double punctuation sensationalism (`!!` / `??`) | 27 | 2.2% | **1,001,074** | **+20.5%** |
| Rhetorical question / rumor hook (`?`) | **467** | **38.8%** | 866,124 | +4.2% |
| Hasina / Awami League / Bakshal / Fascist | 341 | 28.3% | 856,810 | +3.1% |
| India / Delhi / Modi / RAW / Petrapole | 171 | 14.2% | 832,449 | +0.2% |
| Identity slur / communal / religious / 1971 frame | 61 | 5.1% | 534,550 | -35.7% |

**Incentive finding:** Attacking Bangladesh's **own stabilizing domestic institutions** (Interim Government, Army leadership, BNP) and packaging speculation as **"leaked secrets"** or **"imminent collapse"** generates **43% to 98% higher reach** than baseline anti-Hasina/anti-India videos. Meanwhile, nearly **four in ten uploads (38.8%)** use a question-mark title (`?`)—enabling maximum viral speculation (*"Is Hasina dead?"*, *"Is Hasina coming the day after tomorrow!!??"*, *"Does Gen. Waker want a Sisi-style government?"*) with automatic rhetorical deniability.

### 2.2 Transcript Lexical Density & Format Bifurcation (94 Videos, 250,503 Words)

Using nukta-safe, word-boundary-checked Bengali lexicon matching ([`discourse_audit/text_bn.py`](discourse_audit/text_bn.py)), we measured framing density per 1,000 spoken Bengali words across the 94 clean Bengali transcripts:

| Discourse Dimension (per 1,000 Bengali words) | Corpus Mean | Corpus Median | Corpus Max | Short Clips ≤5m (n=2) | Standard >5m (n=92) | Short / Standard |
|---|---:|---:|---:|---:|---:|---:|
| Out-group delegitimization | 1.80 | 1.19 | 9.66 | 2.98 | 1.78 | **1.7x** |
| Mobilization & urgency | 3.48 | 2.38 | 31.14 | **23.07** | 3.05 | **7.6x** |
| Conspiratorial / insider framing | 0.62 | 0.32 | 6.11 | 0.00 | 0.63 | — |
| Prediction / deadline markers | 1.39 | 1.05 | — | **4.71** | 1.32 | **3.6x** |
| Epistemic / source citation markers | 1.96 | 1.30 | — | 1.25 | 1.98 | **0.6x** |
| **Claim-to-citation ratio** | **9.13** | **5.07** | — | — | — | — |

**Format bifurcation:** Standard 15–30 minute monologues build worldviews through storytelling, spliced clips, and historical reframing. Short sub-5-minute uploads (`ChkLGU_WR6A` 116s, `VZiG9PYXifI` 177s) drop exposition almost entirely to operate as **pure tactical mobilization pulses**, running **7.6x higher mobilization-urgency density** and **3.6x higher deadline/prediction density** with minimal or zero documentary sourcing.

---

## 3. Forensic Evidence: Five Verified Mechanisms of Instigation & Anomaly

Every Bengali quote below is tagged (`<!-- verify:VID -->`) and verified byte-for-byte against `corpus.db` by `scripts/06_verify_quotes.py`.

### 3.1 Mechanism A — Self-Defined Coded Violence Euphemism & the "Disclaimer Sandwich"

Under the **Benesch Dangerous Speech** and **UN Rabat Plan of Action** rubrics, the hardest-to-moderate mobilization rhetoric avoids explicit calls to murder while equipping listeners with an unmistakable **in-group code phrase**. In this corpus, the speaker **explicitly defines his own violent euphemism on-air**, then directs it at live targets:

1. **On-air semantic inversion of `"জয় বাংলা"` (`Joy Bangla`) into destruction/looting** ([`rTcprWQhJEY` @ 12:24](https://youtu.be/rTcprWQhJEY?t=744), 2.2M views):
<!-- verify:rTcprWQhJEY -->
> আমি একটা এক্সাম্পল দেহি যেহেতু এটা আমার সাথে রিলেটেড জয় বাংলা, তাই না? এটা আছিল ছিল আওয়ামী লীগের রণধ্বনি, তার আদর্শ স্লোগান, 71 এর কন্ঠ, ক্ষমতার কন্ঠ। আমরা ওই শব্দের অর্থ উল্টায় দিছি। এখন জয় বাংলা মানে ধ্বংস, লুট, পাংচুর।
*(English: "Let me give an example related to me: 'Joy Bangla', right? It was the Awami League's battle cry, ideological slogan, voice of 71, voice of power. We inverted the meaning of that word. Now 'Joy Bangla' means destruction, looting, vandalism.")*

2. **Explicit killing usage inside the same broadcast as an action directive** ([`jfl4rSFwuwA` @ 08:22](https://youtu.be/jfl4rSFwuwA?t=502), 2026-12-29, 910K views):
<!-- verify:jfl4rSFwuwA -->
> খালেদ মোশাররফ ইন্ডিয়ার দালাল এই ট্যাগ খাইয়া 75 এর 7ই নভেম্বর সিপাহী জনতার হাতে জয় বাংলা হইয়া গেছিল
*(English: "Khaled Mosharraf, tagged as an Indian agent, got 'Joy Bangla'd' [killed] at the hands of soldiers and people on 7 November 1975.")*

3. **Direct instruction using the exact same phrase 16 minutes later in the same video** ([`jfl4rSFwuwA` @ 25:00](https://youtu.be/jfl4rSFwuwA?t=1500), 2026-12-29, 910K views):
<!-- verify:jfl4rSFwuwA -->
> কোনো এলিট সেটেলমেন্ট যেই করতে আসবে তারাই জয় বাংলা করে দেবেন। কোনো পারমিশনের অপেক্ষা করবেন না।
*(English: "Whoever comes to make any elite settlement, 'Joy Bangla' them. Do not wait for any permission.")*

4. **Same coded threat directed at the Army Chief, property, and rivals:**
   - **To Army Chief Gen. Waker-uz-Zaman** ([`PK_4rjv2zYw` @ 08:09](https://youtu.be/PK_4rjv2zYw?t=489), Aug 2024, 3.9M views):
<!-- verify:PK_4rjv2zYw -->
> মুহূর্তের মধ্যে কিন্তু খালেদ মোশারফের মত জয় বাংলা হয়ে যাবেন
   - **Claiming collective credit for Dhanmondi 32 demolition** ([`pgOLLX07s0s` @ 09:10](https://youtu.be/pgOLLX07s0s?t=550), 2.7M views):
<!-- verify:pgOLLX07s0s -->
> আমরা যারা ফ্যাসিবাদের আতুরঘড় ধানমন্ডি 32 নাম্বার ‘জয় বাংলা’ করে দিছিলাম, আপনাদের মনে আছে?

5. **Explicit physical-assault directives, mob-beating praise, and spliced threats outside the euphemism:**
   - **Instructing border activists on bamboo-stick assault** ([`IaTK3nSCmDo` @ 10:56](https://youtu.be/IaTK3nSCmDo?t=656), 2026-12-13, **3.1M views**):
<!-- verify:IaTK3nSCmDo -->
> জামাত নাকি তার কর্মীদের কইছে সীমান্তে পাহারারে রাখবে ১৬ই ডিসেম্বর থেইকা। তো মেহেরপুরে রাইখেন কিছু। আর হ্যাঁ ওই যে বাঁশটা আছে না বাঁশ ওইটা হাতে রাইখেন। কেউ ঢুকলে এক্কেরে হান্দায় দিবেন তেল ছাড়া।
   - **Laughing and endorsing mob violence against two workers in West Bengal** ([`jfl4rSFwuwA` @ 17:33](https://youtu.be/jfl4rSFwuwA?t=1053), 2026-12-29, 910K views):
<!-- verify:jfl4rSFwuwA -->
> এলাকার লোক আর বিজেপির কর্মীরা আইসা এমন মাইর দিছে, মাইরের [সশব্দ হাসি] উপরে মাইর! [হাঁফ] ভালো কাজ করিছেন।
   - **Pairing a call to `"জুলাইয়ের জিহাদী জোশ"` ("July's jihadi zeal") with a spliced profane violence clip** ([`bGnZ7tw_SYc` @ 22:16](https://youtu.be/bGnZ7tw_SYc?t=1336) & [@ 22:35](https://youtu.be/bGnZ7tw_SYc?t=1355), 2026-11-17, **2.84M views**):
<!-- verify:bGnZ7tw_SYc -->
> জুলাইয়ের জিহাদী জোশ নিয়া আমরা আবার মাঠে নামবো
<!-- verify:bGnZ7tw_SYc -->
> আগামী 36 ঘন্টায় অ্যাকশন দেখবো অ্যাকশন শাল্লা মামুর ছিঁড়ে ফেলাইতে হবে খানকি রে >> শুনেছেন তৈরি থাকেন ওই লড়াইয়ের জন্যে ইনকিলাব জিন্দাবাদ
   - **Threatening mass street unrest over a VAT policy dispute** ([`1jIWH-IqBoU` @ 13:52](https://youtu.be/1jIWH-IqBoU?t=832), 2.9M views):
<!-- verify:1jIWH-IqBoU -->
> আমি কলে আগুন জ্বালায় দিব জান কালা কালা কইরা দিব আপনার আমি প্যারিসের থাকলে ঢাকার রাস্তায় আমি লাখো জনতা নামাইতে পারবো

6. **The "Disclaimer Sandwich" (`VZiG9PYXifI`, 2026-12-28, 177s, 734K views):**
   - **Seconds `00:00–01:55` (Peak solitarist religious-majority mobilization):** Invokes Pharaoh, Nimrod, Shapla (2013), calls `"আমার কওমি ভাইয়েরা"` ("my Qawmi brothers"), invokes majority dominion (`"আমরাই এই দেশের সংখ্যাগরিষ্ঠ জনগণ"`), Quranic *Ababil* (`"সাহসের আবাবিল হইয়া"`), and *Takbir!* ([`VZiG9PYXifI` @ 01:36](https://youtu.be/VZiG9PYXifI?t=96)):
<!-- verify:VZiG9PYXifI -->
> প্রত্যেক শহরে, প্রত্যেক মহল্লায়, প্রত্যেক রাজপথে আসেন কাতারে কাতারে, আসেন লাখে লাখে, আসেন জুলাইয়ের মত সাহসের আবাবিল হইয়া।
   - **Seconds `01:55–02:14` (19-second moderation & legal shield):** Immediately inserts a peace/minority-protection disclaimer ([`VZiG9PYXifI` @ 01:55](https://youtu.be/VZiG9PYXifI?t=115)):
<!-- verify:VZiG9PYXifI -->
> ওরা উস্কানি দিব পা দিবেন না হামলাকারী ধরা পড়লে আইনের হাতে তুলে দেবেন নিজের হাতে বিচার করবেন না বাচ্চাদের ঘরে রাখবেন আমাদের হিন্দু ভাই বোনদের ঘর মন্দির দোকান আপনাদের কাছে আমানত

This pairing illustrates how modern digital instigators optimize across two conflicting constraints simultaneously: maximizing emotional arousal and in-group solidarity while keeping automated YouTube moderation and foreign-jurisdiction legal exposure at bay.

---

### 3.2 Mechanism B — The Rolling Imminent Deadline & Unfalsifiable Conspiracy Loop

Sen notes that solitarist solidarity decays rapidly once ordinary plural life resumes; sustained mobilization requires **continuous existential imminence**. Between **2026-11-11 and 2026-12-29** (7 weeks), **10 consecutive broadcasts totaling 16,312,172 views** cycled through mutually incompatible headlines about Sheikh Hasina:

| # | Date / Bracket | Video ID | Views | Duration | Headline Premise | Inside Transcript Reality / Contradiction |
|---:|---|---|---:|---:|---|---|
| 1 | 2026-11-11 | [`iS5dRkTaPJE`](https://youtu.be/iS5dRkTaPJE?t=331) | 2,123,172 | 20m 35s | *"হাসিনা ডিসেম্বরে ফিরবে, কিন্তু তারপর কী হবে?"* | At `05:31–05:50`, explains why India has abundant legal grounds **not** to extradite her. |
| 2 | ~Nov–Dec 2026 | [`rTcprWQhJEY`](https://youtu.be/rTcprWQhJEY?t=81) | 2,200,000 | 17m 57s | *"Is Hasina dead?"* | Clickbait death rumor; at `01:21`, concedes she is alive and pivots to narrative analysis. |
| 3 | 2026-12-13 | [`IaTK3nSCmDo`](https://youtu.be/IaTK3nSCmDo?t=468) | 3,100,000 | 11m 20s | *"হাসিনা কোন সীমান্ত দিয়া চট করে ঢুকবে: প্ল্যান ফাঁস"* | Title claims a **"leaked plan"** (`প্ল্যান ফাঁস`); at `01:01` admits it is newspaper dot-connecting, naming **Meherpur/Mujibnagar** and **Dec 16**. |
| 4 | 2026-12-16 | [`2wwg9OrkjdE`](https://youtu.be/2wwg9OrkjdE?t=40) | 1,100,000 | 23m 05s | *"হাসিনার দেশে ঢুকার বিকল্প রুট"* | No Meherpur crossing occurs on Dec 16; claims credit for 4 BGB platoons deployed after his video, demands border snipers, pivots to "Alternative Route." |
| 5 | 2026-12-21 | [`7EEmryRH8JQ`](https://youtu.be/7EEmryRH8JQ?t=41) | 1,500,000 | 22m 33s | *"হাসিনা কি ভারতে বন্দি?"* | Reverses premise via *The Economist* article framing her as effectively captive in Delhi. |
| 6 | 2026-12-26 | [`puHHqNQAswM`](https://youtu.be/puHHqNQAswM?t=27) | 2,100,000 | 23m 59s | *"পরশুদিন শেখ হাসিনা আসছে !!??"* | Resets countdown to "day after tomorrow!!??" |
| 7 | 2026-12-27 | [`ChkLGU_WR6A`](https://youtu.be/ChkLGU_WR6A?t=76) | 745,000 | 1m 56s | *"কালকেই আওয়ামী আস্ফালন বন্ধ হবে"* | Zero-citation urgency clip: `"গ্যারান্টি দিলাম কালকে সব থাইমা যাবে"`. |
| 8 | 2026-12-28 | [`VZiG9PYXifI`](https://youtu.be/VZiG9PYXifI?t=96) | 734,000 | 2m 57s | *"ফ্যাসিস্টদের সাথে চুড়ান্ত ফয়সালা হোক আজ"* | Mass street mobilization call ("final showdown today"). |
| 9 | 2026-12-28 | [`sY5fkxXQvoI`](https://youtu.be/sY5fkxXQvoI?t=22) | 1,800,000 | 7m 28s | *"হাসিনার পেট্রোপল নাটক: ঢাকার করণীয় কী?"* | Reframes brief border-gate clip into diplomatic confrontation demand. |
| 10 | 2026-12-29 | [`jfl4rSFwuwA`](https://youtu.be/jfl4rSFwuwA?t=26) | 910,000 | 25m 39s | *"পেট্রোপোলে হাসিনা : ইন্ডিয়ার আসল চাল কি ?"* | Launches next conspiracy arc + `"জয় বাংলা করে দেবেন"` instruction at `25:00`. |

**Verbatim proof of the unfalsifiable loop:**
- **Prediction packaged as a leak** ([`IaTK3nSCmDo` @ 07:48](https://youtu.be/IaTK3nSCmDo?t=468), 2026-12-13):
<!-- verify:IaTK3nSCmDo -->
> এ আওয়ামীলীগের আসল নজর হইতেছে মেহেরপুর, মুজিবনগর। এটাই হইতেছে কেন্দ্রবিন্দু। ওই দিক দিয়া ঢুকবি হাসিনা।
- **Non-occurrence converted into self-credit three days later** ([`2wwg9OrkjdE` @ 00:40](https://youtu.be/2wwg9OrkjdE?t=40), 2026-12-16):
<!-- verify:2wwg9OrkjdE -->
> তো হাসিনা যে মেহেরপুর দিয়ে ঢুকবে, সে ভিডিও করার পরে মেহেরপুরে আজকে দেখতেছি চারটা প্লাটুন বিজিবি দিছে। ভালো করছেন, আরো দেন। চার প্লাটুনে হবে না, আরো লাগান আর প্রত্যেক সীমান্তে স্নাইপার বসান।

**Historical falsified countdown (Nov–Dec 2022):** In [`rg31w98H8fA` @ 07:51](https://youtu.be/rg31w98H8fA?t=471) (2.8M views), he declared:
<!-- verify:rg31w98H8fA -->
> আমি হাসুপুরে দুই মাস সময় দিছিলাম যে দুই মাস থাকতে পারে ক্ষমতায় তার মধ্যে চারদিন কিন্তু গেছে খা হাতে আছে 56 দিন
*(Empirical outcome: Sheikh Hasina remained in office for another ~21 months until August 5, 2024—more than 10x the stated 56-day countdown.)*

---

### 3.3 Mechanism C — Permanent Enemy Rotation (Verified 2024 → 2026 Stance Reversals)

In Sen's framework (*Chapter 9: Freedom to Think*), plural democratic institutions—courts, parties, civil bureaucracy, diplomacy, independent journalism—are the natural antidote to solitarist mobilization. Consequently, a speaker whose authority depends on perpetual existential crisis cannot allow any domestic institution to stabilize independently. Tracking four major actors/themes across our 2024–2026 transcripts documents a uniform **Ally → Ultimatum → "Compromised / Delhi Asset"** cycle:

| Target Actor / Theme | Earlier Verified Position (2024) | Later Verified Reversal (Late 2024 – 2026) |
|---|---|---|
| **BNP & Tarique Rahman** | **Aug 2024 ([`xOIMHBQ3OLs` @ 27:17](https://youtu.be/xOIMHBQ3OLs?t=1637), 3.3M views):** Defends BNP/Tarique at length against corruption/21-Aug cases and declares opposing BNP is India's line: *"বিএনপি জামাতকে ক্ষমতায় আসতে দেওয়া যাবে না এটা ইন্ডিয়ান লাইন এটা বিজেপি কংগ্রেস সবার লাইন"*. | **Late 2026 ([`pgOLLX07s0s`](https://youtu.be/pgOLLX07s0s?t=550), 2.7M; [`2wwg9OrkjdE` @ 22:23](https://youtu.be/2wwg9OrkjdE?t=1343), 1.1M; [`VOZY4lWVsVg`](https://youtu.be/VOZY4lWVsVg?t=697), 1.1M):** Brands BNP `"জাউড়া... মুনাফিক"`, alleges covert ISKCON alignment (*"বিএনপির তলে তলে ইসকনের টেম্পু চলে"*), mocks Tarique as `"দুধভাত"`, and labels FM Shama Obaed `"বাকশালী বধু দিল্লিদাসি"`. |
| **Prof. Muhammad Yunus & Interim Govt** | **Early Aug 2024 ([`DR-mZMKwwNE` @ 17:00](https://youtu.be/DR-mZMKwwNE?t=1020), 4.3M views):** *"আপনাদের শুভকামনা করি আপনাদের বিজয় কামনা করি এবং আপনাদের নেতৃত্বেই আমরা আছি"*. Days later ([`mSDOAAvLqYk` @ 13:36](https://youtu.be/mSDOAAvLqYk?t=816), 2.7M): Urges Yunus to discard the constitution and take full presidential power. | **Sep–Oct 2024 ([`jy8i0QHoQTE` @ 29:35](https://youtu.be/jy8i0QHoQTE?t=1775), 3.9M; `OIrKcEECobU`, 2.4M) → Dec 2026 (`jfl4rSFwuwA`):** Declares *"এই সরকার বিপ্লবের আকাঙ্ক্ষাকে ধারণ করতে পারে না সরকারও পরিচালনা করতে পারে না"*, titles broadcast *"ইউনুসের বাকশালি পুনর্বাসন কর্মসূচি"*, and warns against any future *"ইউনুস কিজিমের সরকার"*. |
| **Bangladesh Army & Gen. Waker** | **July 2024 ([`jk6Y0il5k0Y` @ 01:24](https://youtu.be/jk6Y0il5k0Y?t=84), 6.2M):** Acknowledges prior soft stance (*"আমি আর্মি সম্পর্কে একটা খুব সফট অবস্থা নিতাম"*). **Aug 2024 (`PK_4rjv2zYw`, 3.9M):** Urges young officers toward a nuclear-armed state while warning Waker of Khaled Mosharraf's fate. | **2025–2026 ([`S8T6BkArtaM` @ 00:41 & 28:01](https://youtu.be/S8T6BkArtaM?t=1681), 956K; `bGnZ7tw_SYc`, 2.84M):** Labels Waker `"মুখোশধারী এক হিমশীতল ধূর্ত কালকেউটে"` ("masked, ice-cold cunning black cobra"), brands him and two generals `"দিল্লি দাস"`, and demands an internal military purge (*"সামরিক বাহিনীর ভিতরে শুদ্ধি অভিযান চালাইতে হবে"*). |
| **1971 & Six-Point Movement** | **Aug 2024 ([`L3A7_ELcaE4` @ 01:00–01:20](https://youtu.be/L3A7_ELcaE4?t=80), 2.4M):** Calls 1971 *"আমাদের দ্বিতীয় স্বাধীনতা"* and affirms the Six Points' democratic demand (*"এটা ঠিক যে তিনি ছয় দফার আন্দোলন করছিলেন তার প্রথম দফাতেই ছিল একটা গণতান্ত্রিক শাসন পদ্ধতির প্রবর্তন দাবি করা"*). | **Later ([`iKSzYN6pY8Q` @ 19:35 & 54:40](https://youtu.be/iKSzYN6pY8Q?t=1175), 409K; [`4nR_Nb-CgFs` @ 00:18](https://youtu.be/4nR_Nb-CgFs?t=18), 617K):** Calls Six Points an Indian agent plot, calls Pakistan's economic exploitation a *"fake narrative"* (`বুয়া বয়ান`), says Awami League and India must apologize before Pakistan for 1971, and brands `"মুক্তিযুদ্ধ"` Bangladesh's *"biggest linguistic fraud."* |

**Selected verified reversal pairs:**
<!-- verify:xOIMHBQ3OLs -->
> বিএনপি জামাতকে ক্ষমতায় আসতে দেওয়া যাবে না এটা ইন্ডিয়ান লাইন এটা বিজেপি কংগ্রেস সবার লাইন কারণ বিএনপি জামাত ক্ষমতায় থাকলে ইন্ডিয়ার বাংলাদেশে ভাত নাই
<!-- verify:2wwg9OrkjdE -->
> কলেমা তাইবা একটা আইওয়াশ বিএনপির তলে তলে ইসকনের টেম্পু চলে আর উপরে বলে হরতাল বিএনপিকে ইসকনের সাথে সম্পর্কের জবাব দিতে হবে
<!-- verify:L3A7_ELcaE4 -->
> এটা ঠিক যে তিনি ছয় দফার আন্দোলন করছিলেন তার প্রথম দফাতেই ছিল একটা গণতান্ত্রিক শাসন পদ্ধতির প্রবর্তন দাবি করা
<!-- verify:iKSzYN6pY8Q -->
> ছয় দফা এবং এর মধ্যে পাকিস্তানের অর্থনৈতিক শোষণের বুয়া বয়ানকে আমাদের আগের এপিসোডে আমরা বিস্তারিত আলোচনা করে সে বয়ানকে জয় বাংলা দিছি না ভারতীয় এজেন্টরা আগে থেকেই প্রস্তুত ছিল
<!-- verify:iKSzYN6pY8Q -->
> ক্ষমা যদি চাওয়াই লাগে সেটা সর্বপ্রথম চাবে আওয়ামী লীগ আর ইন্ডিয়া।
<!-- verify:S8T6BkArtaM -->
> সামরিক বাহিনীর ভিতরে শুদ্ধি অভিযান চালাইতে হবে। দিল্লি দাস এই দুই জেনারেলকে এবং জেনারেল ওয়াকরুজ্জামানকে সেনাবাহিনী থেকে অপসরণ নয়। এদের অপরাধের জন্য বিচারের কাঠগড়ায় দাঁড় করাইতে হবে।

---

### 3.4 Mechanism D — Cultural Captivity, Communal Caricature & Targeted Stigmatization (Sen, Ch. 3 & 6)

Sen warns in *Chapter 3 (Civilizational Confinement)* and *Chapter 6 (Culture and Captivity)* that identity entrepreneurs systematically attack **syncretic, cross-cutting cultural heritage** because shared language, literature, and history remind citizens that they belong to multiple overlapping communities. Three verified broadcasts show this exact dynamic:

1. **Attacking the vocabulary of 1971 (`"মুক্তিযুদ্ধ"`) as an alien religious intrusion** ([`4nR_Nb-CgFs` @ 00:18](https://youtu.be/4nR_Nb-CgFs?t=18), 617K views):
<!-- verify:4nR_Nb-CgFs -->
> এই শব্দটা হইল মুক্তিযুদ্ধ। হ্যা আজ আমি বলব এই নামটাই বাংলাদেশের সবচেয়ে বড় ভাষাগত প্রতারণা।
   *(Inside `@ 11:26`, he argues that `"মুক্তি"` encroaches on Islamic `"নাজাত"` and frames `"মুক্তিযুদ্ধ"` as an Indian/Hindu cultural imposition that must be broken.)*

2. **Anti-Hindu communal caricature aimed at a named Dhaka University student** ([`0F8eR-VHQ-Y` @ 00:00](https://youtu.be/0F8eR-VHQ-Y?t=0), 1.4M views): Opens with a scripted dialogue putting cow-urine (`গোমুত্র`) and cow-dung (`গোবর`) tropes into Jinnah's mouth to mock a named student (identifying his full name, department, admission batch, and 10-vote tally at `01:01–01:23`):
<!-- verify:0F8eR-VHQ-Y -->
> এটা চা নয় এটা হচ্ছে >> গোমুত্র আমি যদি সেই সময় হিন্দু জমিদার প্রথা বিলুপ্ত [মিউজিক] না করতাম আর দেশ ভাগ না করতাম তাহলে আজ সকাল বিকাল তোমাকে দুধ না খেয়ে সমুদ্র তোমাকেচা চা মনে করে [মিউজিক] খেতে হতো। হুম। গরুর মাংস না খেয়ে গরুর >> খোবর খাওয়া লাগতো।

3. **Pejorative ethno-cultural labeling (`বাঙ্গু`, 58 occurrences across 94 videos):** Used systematically to caricature secular, progressive, or cultural Bengalis as alien/ridiculous—including a dedicated December Victory-Month broadcast ([`PNzbGuxcCMQ`](https://youtu.be/PNzbGuxcCMQ?t=1213), 2026-12-18, 1.0M views) and a campaign to replace the national anthem ([`rDDnrhWREtI`](https://youtu.be/rDDnrhWREtI?t=1335), 687K views). *(Methodological control: automated lexical matches of `শয়তান` in `aWeTiGXp6AU` were manually audited and excluded because they referred to the ghost in Shakespeare's Hamlet.)*

---

### 3.5 Mechanism E — Verifiable Factual Errors & Epistemic Asymmetry

1. **Wrong Date & Self-Contradicted Title on Jinnah's 1948 Curzon Hall Speech (`0F8eR-VHQ-Y`, 1.4M views):**
   - The title asserts *"Jinnah Never Spoke Against the Bengali Language."* At [`05:54`](https://youtu.be/0F8eR-VHQ-Y?t=354), the speaker derides critics as having never read the speech—then 18 seconds later ([`@ 06:12`](https://youtu.be/0F8eR-VHQ-Y?t=372)) misstates the date of the Curzon Hall convocation speech as **"three days later, on 26 March"** (`21 + 3 = 24`; primary historical record confirms **March 24, 1948**):
<!-- verify:0F8eR-VHQ-Y -->
> এডা হইতেছে 21শে মার্চ 1948 রেসকোর্স ময়দানে। আরডা তার তিনদিন পরে 26শে মার্চ কারজন হলে ঢাকা বিশ্ববিদ্যালয়
   - In the same breath, he quotes Jinnah's insistence that *"Urdu and only Urdu shall be the State Language of Pakistan."* Per the primary March 24, 1948 text (*"There can be only one State language... and that language, in my opinion, can only be Urdu"*), Jinnah explicitly rejected Bengali as a national state language—contradicting the video's headline claim.

2. **Denying Documented Pre-1971 East-West Economic Disparity (`iKSzYN6pY8Q` @ 19:35):**
   - Dismissing East Pakistan's economic exploitation under united Pakistan as a `"বুয়া বয়ান"` ("fake narrative") is directly contradicted by primary official records—including Pakistan's own **1970 Panel of Economists on the Fourth Five-Year Plan**, which documented West Pakistan's per-capita GDP advantage widening from ~32% (1959–60) to ~61% (1969–70) alongside systematic net foreign-exchange transfers from East Pakistan's export surpluses.

3. **Unverifiable Self-Aggrandizing Insider & Technical Claims:**
   - Claims personal behind-the-scenes orchestration with Dr. Yunus and a UN official to halt army firing on Aug 5, 2024, plus a *"Plan C armed struggle with international powers"* ([`HUzOh-9PY58` @ 07:51–08:10](https://youtu.be/HUzOh-9PY58?t=471), 5.9M views) without corroborating evidence.
   - Claims proprietary software with `"99% পারফেক্ট"` accuracy revealing *"in one click"* every doctor's global jobs, publications, and financial receipts ([`OIrKcEECobU` @ 08:06–08:27](https://youtu.be/OIrKcEECobU?t=486), 2.4M views).

---

## 4. Actor Profile, Economic Incentives & Observable Behavioral Analysis: Why Does an Educated Ex-Leftist Do This?

> **Clinical ethics boundary (Goldwater Rule):** This repository makes **no psychiatric or clinical diagnosis** of any living individual. Diagnosing mental illness from YouTube videos is scientifically invalid and undermines empirical research. Instead, this section examines three verifiable drivers: (1) biographical/ideological trajectory, (2) quantitative media-economics profit and loss, and (3) observable, timestamped self-presentation patterns directly verified in `corpus.db`. Full dossier: [`CHARACTER_AND_INCENTIVES_ANALYSIS.md`](cases/pinaki-bhattacharya/reports/CHARACTER_AND_INCENTIVES_ANALYSIS.md).

### 4.1 Why High Education Is Not a Paradox (Sen, 2006)
Pinaki Bhattacharya (b. 1967, Bogura) holds an **MBBS from Rajshahi Medical College** (former Students' Union General Secretary) and an **Executive MBA from Sorbonne Business School**, began in secular left-wing politics (Bangladesh Student Union / CPB), worked in pharmaceuticals and multinational corporate roles in France, and obtained political asylum in Paris after the 2018 state crackdown. Under Amartya Sen's framework (*Identity and Violence*, Ch. 1–2), high education does not immunize an actor against solitarist mobilization—**identity entrepreneurship is an elite craft**. Historical literacy, narrative framing, and calibrating legal caveats (`VZiG9PYXifI`) make an educated strategist *more* effective at converting complex grievances into binary mobilization.

### 4.2 Quantitative Profit & Loss: The 22.2x Algorithmic Outrage Premium

Annual view trajectories across the 1,203-video catalog (`corpus.db`) show massive sustained scale: **139.7M** views (2022 & earlier) → **184.1M** (2023) → **232.6M** (2024) → **289.9M** (2025 peak) → **194.3M** (2026, Jan 1–Dec 29 across 174 uploads).

A **natural experiment** in adjacent August 2024 uploads (`rows 483–486`) reveals the structural economic trap (**audience capture**, cf. Mullainathan & Shleifer 2005; Gentzkow & Shapiro 2010):

| Catalog Row | Video ID | Framing / Tone | Verified Views | Multiple |
|---:|---|---|---:|---:|
| 483 | `2emTj_AsZxI` (`2024-08-31`) | *"Bangladesh: The Path to Reconciliation"* (conciliatory) | **266,188** | 1.0x |
| 485 | `xhyA1wBhJOA` | Flood-management policy | **419,000** | 1.6x |
| 486 | `cwOW7zHIrqs` | Looted-asset recovery policy | **538,000** | 2.0x |
| **484** | **`HUzOh-9PY58`** | ***"Dr. Yunus's Government on the Path to Failure"*** (crisis attack) | **5,900,000** | **22.2x** |

| Balance Sheet | Key Drivers |
|---|---|
| **Profits (Gains)** | • **Platform cash flow *(illustrative RPM benchmark, not verified personal income)*:** At 194M–290M annual views (2024–2026) and an illustrative Bangladesh/diaspora blended RPM of `$0.40–$1.20/1k` (subject to partial demonetization on sensitive political clips), gross YouTube ad flow spans roughly **~$78K–$348K/yr**, plus books and cross-platform reach.<br>• **Asymmetric exile power:** Issuing ultimatums to Dhaka leaders from Paris yields immense political leverage with **zero governance accountability** and **zero personal street risk**.<br>• **Counter-stereotypical identity arbitrage:** A Hindu-born, ex-leftist physician validating conservative/anti-India grievances enjoys a rare credibility monopoly no conventional partisan voice can match. |
| **Losses (Costs & Traps)** | • **Audience-capture lock-in:** Moderating tone collapses reach by 5x–22x, trapping the channel on an escalation treadmill.<br>• **Permanent bridge-burning:** Rotating every domestic institution (AL, Yunus, BNP, Army, secular intelligentsia, Jamaat MPs) into enemies isolates him from any stable domestic coalition.<br>• **Credibility, platform & legal risk:** Rolling falsified deadlines (`56 days`, `Meherpur Dec 16`), factual slips (`26 March` vs. March 24, 1948), coded violence directives (`jfl4rSFwuwA`), and student targeting (`0F8eR-VHQ-Y`) carry long-term reputational and regulatory exposure. |

### 4.3 Four Observable Behavioral Patterns (Verbatim Self-Disclosures in `corpus.db`)

1. **Acute Status Sensitivity & Anti-Elitism Trigger (`PNzbGuxcCMQ`, 2026-12-18, 1.0M views):** After editor Nurul Kabir casually called him `"ছোকরা"`, Bhattacharya devoted a 21-minute broadcast to grading Kabir's university credentials (`"আপনি যে ইন্টেলেকচুয়ালি ইনফেরিয়র আমার চাইতে এটা তো দেখায় দিলাম"`, `@ 14:17`) and explicitly disclosed his trigger (`@ 20:13–20:34`):
<!-- verify:PNzbGuxcCMQ -->
> অনেকে গালি দেয় কিন্তু কেউ এলিটিজম দেয় না রাস্তার লোক আইসা গালি দিয়া যায় ওই রাস্তার লোক হইলে ওইডাও কিছু কইতাম না এলিটিজম চুদাইতে আসছে আমি ভইরা দিব একদম এলিট গুলারে
2. **Grandiose Self-Attribution (`HUzOh-9PY58`, `jk6Y0il5k0Y`, `1jIWH-IqBoU`, `OIrKcEECobU`):** Claims behind-the-scenes role in Aug 5 military restraint plus a `"প্ল্যান সি"` armed struggle with international powers (`HUzOh-9PY58` `@ 08:10`), suggests the Army may fear him (`jk6Y0il5k0Y` `@ 01:24`), claims he can put hundreds of thousands on Dhaka's streets from Paris (`1jIWH-IqBoU` `@ 13:52`), and boasts of `"99% পারফেক্ট"` proprietary global tracking tools (`OIrKcEECobU` `@ 08:06`).
3. **Explicit Provocation-Seeking for Distribution (`4nR_Nb-CgFs` @ 01:01–01:21):** Complains that *too few* people burned his effigy at Dhaka University and vows to provoke 64 effigy-burnings across 64 districts:
<!-- verify:4nR_Nb-CgFs -->
> আমি কালে মাইন্ড করেছি খুবই মাইন্ড করেছি এইজন্য না যে ওরা আমার কুষ্পত্তলিকা জ্বালাইছে মাইন্ড করেছি যে বেশি লোক হয় নাই।
4. **Permanent Unaccountable Gatekeeper Identity (`DR-mZMKwwNE` @ 11:34):** Explicitly defines his mission as perpetually disrupting authority (`"অনেকে মনে করেন আমি সবার পিছে লাগি সবার পিছে আঙ্গুল দেই ভাই ওইটাই আমার কাজ"`) while declining formal office (`1jIWH-IqBoU` `@ 19:39`).

---

## 5. Methodological Rigor, Limitations & Reproducibility

### 5.1 Quality & Anti-False-Positive Controls
- **Bengali Nukta Normalization:** Unicode NFC decomposes Bengali nukta characters (`য়`, `ড়`, `ঢ়`), causing silent string-match failures. [`discourse_audit/text_bn.py`](discourse_audit/text_bn.py) normalizes all text and lexicons canonically and enforces strict left/right Bengali word boundaries so short roots never substring-match unrelated words.
- **Script-Quality Filtering:** 56 older uploads where YouTube applied an English ASR model to Bengali speech (producing garbled English-word artifacts) were automatically detected and excluded via `is_bengali_text()`, preserving only **94 clean Bengali-script transcripts** (both `bn-orig` auto-captions and channel-uploaded Bengali captions stored in YouTube's `en` slot).
- **ASR Caution:** Auto-caption transcriptions can mishear rapid proper nouns; therefore, no proper-noun spelling discrepancy in auto-captions is ever treated as a factual error unless corroborated by unambiguous spoken context or visual clips.
- **Contextual Audit of Automated Hits:** Every quoted anomaly in this report was read in full context before citation (excluding literary/non-target hits such as *Hamlet* in `aWeTiGXp6AU`).

### 5.2 Repository Structure & Reproduction

```text
discourse-audit/
├── README.md                                  # Full empirical & theoretical report (Sen 2006 + data)
├── METHODOLOGY.md                             # Benesch Dangerous Speech, UN Rabat & contradiction rubrics
├── discourse_audit/
│   ├── db.py                                  # SQLite WAL corpus schema
│   ├── subs.py                                # YouTube json3 & VTT overlap-deduplicating parser
│   └── text_bn.py                             # Nukta-safe Bengali normalizer & boundary-aware LexiconMatcher
├── scripts/
│   ├── 01_fetch_catalog.py                    # Full channel catalog harvester (yt-dlp)
│   ├── 02_fetch_transcripts.py                # Resumable stratified caption & metadata harvester
│   ├── 04_analyze_corpus.py                   # Quantitative framing, cadence & z-score analyzer
│   ├── 05_extract_anomalies.py                # Timestamped evidence dossier extractor
│   └── 06_verify_quotes.py                    # Deterministic verification gate (DB <-> reports & README)
├── cases/pinaki-bhattacharya/
│   ├── config.json                            # Tracked entities & Bengali analytical lexicons
│   └── reports/
│       ├── FORENSIC_ANOMALY_REPORT.md         # Full structured case report
│       ├── CHARACTER_AND_INCENTIVES_ANALYSIS.md # Biography, P&L incentives & observable behavioral audit
│       ├── corpus_metrics.json                # Complete quantitative metrics & quarterly tables
│       └── anomaly_dossier.json               # Timestamped verbatim evidence index
└── tests/test_pipeline.py                     # Unit tests for normalization, boundaries & subtitle parsers
```

Run the full local pipeline and deterministic verification gate ($0 cost, Python 3.11+, `uv`):

```bash
uv sync --extra dev
uv run pytest -q
uv run python scripts/01_fetch_catalog.py --case pinaki-bhattacharya
uv run python scripts/02_fetch_transcripts.py --case pinaki-bhattacharya --strategy stratified --limit 160
uv run python scripts/04_analyze_corpus.py --case pinaki-bhattacharya
uv run python scripts/05_extract_anomalies.py --case pinaki-bhattacharya
uv run python scripts/06_verify_quotes.py --case pinaki-bhattacharya
```

### References
- Sen, Amartya (2006). *Identity and Violence: The Illusion of Destiny*. New York: W. W. Norton & Company.
- Gentzkow, Matthew & Jesse M. Shapiro (2010). "What Drives Media Slant? Evidence from U.S. Daily Newspapers." *Econometrica* 78(1): 35–71.
- Mullainathan, Sendhil & Andrei Shleifer (2005). "The Market for News." *American Economic Review* 95(4): 1031–1053.
- Benesch, Susan et al. (2018/2021). *Dangerous Speech: A Practical Guide*. Dangerous Speech Project.
- United Nations Office of the High Commissioner for Human Rights (2012). *Rabat Plan of Action on the Prohibition of Advocacy of National, Racial or Religious Hatred that Constitutes Incitement to Discrimination, Hostility or Violence* (A/HRC/22/17/Add.4).
- Government of Pakistan, Planning Commission (1970). *Reports of the Advisory Panels for the Fourth Five-Year Plan, 1970–75* (Panel of Economists).
- Jinnah, Muhammad Ali (March 24, 1948). *Address at the Dhaka University Convocation, Curzon Hall* (Primary historical transcript).
