# Milestone 2 secondary research report

**Research cut:** 11 August 2026
**Evidence class:** public secondary research
**Field-evidence effect:** none
**Milestone state:** Milestone 2 remains `planned` and unaccepted

## Decision boundary

This report is a source-backed market, operations, competitor, voice-feasibility,
and regulatory baseline. It may guide hypotheses, field instruments, simulator
fixtures, and reversible engineering preparation. It does not create a hotel
interview, front-desk observation, property baseline, technical-pilotability
review, letter of intent, accepted ICP, provider selection, or production
approval.

All Milestone 2 field counts therefore remain zero. No public statistic may be
copied into a candidate-property record or presented as a fact about a StayZa
hotel. The blank instruments under
[`docs/implementation/templates/milestone-02/`](../../templates/milestone-02/README.md)
remain blank.

## Method

The research used four questions:

1. Is Hyderabad a credible first geography and which hotel segment is most
   plausible?
2. Which booking, front-desk, inventory, messaging, and payment workflows are
   supported by public evidence?
3. Which current alternatives and competitors define the minimum useful and
   safe product boundary?
4. Which voice, privacy, telecom, and platform constraints must be tested before
   any live pilot?

Sources were checked for date, denominator, geography, sponsorship, and whether
the claim was an independently measured result or a vendor-stated capability.
Government publications, regulator notices, statutory filings, and official
provider documentation were preferred. Vendor surveys and case studies were
used as bounded, denominator-labelled evidence and for hypothesis generation;
they were not treated as proof about target hotels. Conflicting estimates are
preserved rather than averaged.

## Executive synthesis

### Supported facts

- India has a large and fragmented accommodation market. HVS and NITI use
  different definitions but both support a substantial unbranded/non-chain
  segment; NIDHI separately establishes the breadth of registered accommodation
  categories, not ownership or operating status.
- Hyderabad has strong airport, corporate, technology, life-sciences, and
  domestic-travel context. Branded-market reports show healthy recent rate
  performance, although their operating estimates differ materially.
- Indian travellers use several booking paths. OTAs are important, direct
  digital channels are growing, walk-ins remain meaningful for some cohorts,
  and phone is not proven to be the largest completed-booking channel.
- Front-desk work spans reservations, availability, allocation, calls, guest
  requests, billing, payment settlement, complaints, and night audit. A voice
  product must augment this operating system, not create a separate source of
  truth.
- Indian English, Hindi, Hinglish, Telugu, and other Indian-language speech
  options exist across multiple providers. A language-support table or studio
  demo does not establish accuracy or naturalness on noisy 8 kHz hotel calls.
- WhatsApp Business requires recipient opt-in and platform/template controls.
  TRAI separately regulates outbound commercial communications, sender
  resources, preferences, auto-diallers, and robocalls. India's data-protection
  rules have phased commencement dates; StayZa's stricter human-escape and
  minimal-retention policy is a preliminary safety choice pending Indian
  counsel, not a claim that all channels share one legal rule.

### Supported inferences

- The most credible first research cohort is an organized independent hotel
  rather than a luxury chain or a completely informal property.
- The safest first product slice is hotel-specific FAQ handling, structured
  enquiry capture, read-only availability lookup, consented WhatsApp
  continuation, and human handoff. Booking writes, payment confirmation,
  cancellations, refunds, and policy exceptions should remain gated.
- Hyderabad's western business corridor is a reasonable first recruitment
  hypothesis. Airport, medical, and mixed business/leisure corridors form a
  useful comparison cohort.
- StayZa's defensible differentiation is not simply “AI answers calls.” It is
  verified hotel facts, Indian speech evaluation, deterministic booking
  authority, continuity across voice and WhatsApp, auditable handoff, and
  low-friction independent-hotel onboarding.

### Not established

The research does not establish target-hotel call volume, missed-call rate,
lost revenue, peak enquiry hours, booking-channel percentages, WhatsApp share,
front-desk staffing, system readiness, language mix, recognition accuracy,
voice naturalness, willingness to pay, ROI, sales cycle, or pilotability.

## Market and geography findings

### Fragmented Indian supply

HVS ANAROCK estimated approximately 3.4 million Indian accommodation keys at
31 March 2024: about 375,000 organized keys and more than 3 million unorganized
keys. Within organized supply, it estimated about 205,000 independent keys and
170,000 branded keys. NITI Aayog later used a different lodging-room definition
and estimated approximately 2.48 million rooms, fewer than 8% branded. These
totals are not directly comparable and must not be combined. The HVS ANAROCK
report was commissioned and paid for by Schloss Bangalore, the issuer of The
Leela offer materials, so it is retained only as a bounded industry estimate.

The Ministry of Tourism's mutable NIDHI API returned 62,941 registered
accommodation units when queried on 11 August 2026. Its complete subcategory
response included 27,224 hotels, 14,232 bed-and-breakfast units, 7,959
homestays, 6,079 guest houses, 2,755 resorts, and 1,918 lodges/tourist homes,
plus other categories. A minimized point-in-time observation is stored in
[`NIDHI_PUBLIC_COUNT_SNAPSHOT_2026-08-11.json`](NIDHI_PUBLIC_COUNT_SNAPSHOT_2026-08-11.json).
The live API can change and must be requeried before reuse. NIDHI registration,
classification, current operation, room count, and commercial readiness are
different concepts.

**Implication:** retain the existing 15–50-room, owner-led independent cohort as
the primary field hypothesis. Add a separate 51–100-room comparison stratum;
do not silently widen the accepted cohort or hard-code either band into the
product model.

### Hyderabad demand

Hotelivate's FY2024/25 branded-hotel survey covered 44 Hyderabad hotels and
7,785 rooms and reported RevPAR of approximately ₹7,065. A
Viceroy-commissioned HVS feasibility study using a competitive set covered
about 48 hotels and approximately 7,600 rooms and reported FY2025 RevPAR of
₹5,529. The reports use different samples, purposes, and methods, so neither is
a baseline for independent hotels.

Supporting demand indicators include:

- 29.48 million Hyderabad Airport passengers in FY2024/25, up approximately
  18% year over year;
- 88.24 million domestic tourist visits reported for Telangana in 2024, which
  are visits rather than unique travellers, hotel guests, or Hyderabad room
  nights; and
- 127 million square feet of Hyderabad office stock reported by CBRE in Q2
  2024, with technology, analytics, BFSI, engineering, life sciences, and
  global-capability-centre demand.

**Provisional geography hypothesis:** recruit first in Madhapur, HITEC City,
Kondapur, Gachibowli, and the Financial District, then compare airport, medical,
and mixed-demand corridors. This is a recruitment hypothesis, not an accepted
geography decision.

## Booking and operating findings

### Channels

The sources measure different denominators:

- VIDEC's 2023 survey of 1,471 Indian leisure hotel bookers reported the usual
  completed-booking channel as OTA website/app 38%, walk-in 26%, hotel
  website/app 21%, travel search 8%, hotel call 3%, offline agency 2%, and
  review site 2%.
- CRISIL estimated 31–33% online penetration in Indian hotel gross booking
  value/market sizing in FY2023, with OTAs dominating the online portion. It is
  not a count-share of reservations.
- An older 2014–15 FHRAI/HVS hotel survey reported about 44% of independent
  hotel reservations from “direct enquiries/hotel representatives.”
- STAAH's connected-property ranking placed GoMMT, Agoda, and Booking.com first
  through third for India in 2024 and placed its direct booking engine fourth.
  The ranking publishes no percentage mix.

The apparent contradiction is expected: consumer versus hotel respondents,
completed bookings versus broad direct enquiries, different years, and
different property samples. StayZa must record discovery source, enquiry
channel, and final booking channel separately.

### Mobile and payments

Among VIDEC's online hotel bookers, 76% used mobile. Its travel-payment question
used a separate base of 1,596 leisure travellers, allowed multiple selections,
and reported UPI 61%, cash 52%, debit card 49%, credit card 33%, net banking
22%, and wallets 15%. These are respondent-use rates, not shares of hotel
transaction value.

**Implication:** guest journeys remain mobile-first and UPI must be considered.
UPI, card, bank transfer, cash-at-property, OTA collect, deposits, and
property-specific rules are safety-oriented configuration options also required
by the approved product scope; VIDEC does not establish their property-level
mix. A guest statement or screenshot never confirms payment.

### Front-desk and inventory work

Indian government training material assigns front offices responsibility for
reservations, availability, room allocation, calls, guest requests,
coordination, accounts, billing, settlement, complaints, and night audit. FHRAI
has publicly reported workforce shortages and retention pressure across
hospitality roles. A global 2025 distribution study reports continuing manual
work in rate/inventory updates, extranets, parity checks, and spreadsheets,
especially where integrations are weak.

Current PMS and channel-manager vendors advertise reservations, room state,
front desk, housekeeping, billing, reporting, booking engines, and real-time OTA
inventory synchronization. These are vendor-stated capabilities, not evidence
that StayZa's target hotels use them consistently.

**Implication:** every property must nominate one authoritative source for
rooms, availability, rates, taxes, restrictions, payment state, and policies.
Integration failure must fail closed and surface a human recovery path.

## Current alternatives and competitors

The practical current-alternative categories are hotel staff, PBX/call
forwarding, WhatsApp Business, OTA extranets, PMS/channel managers, booking
engines, spreadsheets/manual ledgers, and travel agents. Their prevalence and
satisfaction remain field unknowns.

Public competitor research shows:

- Canary Technologies and PolyAI advertise hospitality telephone agents.
- AI Hotel publishes a hotel voice-agent plan and PMS-connected higher tiers,
  but its European positioning does not prove Indian fit.
- HiJiffy, Asksuite, and Quinta focus on hotel chat, messaging, WhatsApp,
  booking assistance, and guest journeys; reviewed public pages do not all
  establish Indian PSTN answering.
- Hotelogix and AxisRooms represent the operational PMS/channel-manager layer
  StayZa must integrate with or safely coexist with.
- Interakt and similar India-oriented platforms provide WhatsApp inbox,
  automation, templates, APIs, and payment-link workflows.

Vendor capability and public pricing may be recorded with checked dates. Vendor
quality, market share, security efficacy, customer outcomes, and suitability
remain unverified until independently tested.

## Voice feasibility

### Candidate categories

Public documentation makes the following candidates feasible for later
evaluation; none is selected:

| Layer | Publicly documented candidates | Current disposition |
|---|---|---|
| Indian telephony/media | Exotel AgentStream; Twilio India as a constrained benchmark | Later account, regulatory, latency, and call-quality evaluation |
| STT | Sarvam Saaras; Google Chirp; Azure Speech; Deepgram; ElevenLabs Scribe | Provider-neutral bake-off required |
| TTS | Sarvam Bulbul; Google Chirp HD; Azure neural voices; ElevenLabs | Blind native-listener and telephony-bandwidth evaluation required |
| Realtime/orchestration | OpenAI Realtime; Gemini Live; cascaded STT–LLM–TTS pipeline | Tool-schema, latency, cost, and failure evaluation required |

Sarvam documents Indian-language, code-mix, streaming, and 8 kHz telephony
support. Google, Azure, Deepgram, and ElevenLabs document overlapping language
or streaming capabilities. OpenAI and Gemini document realtime audio and tool
use. None publishes a StayZa-specific benchmark for hotel names, room types,
dates, amounts, phone numbers, code-switching, weak networks, or noisy Indian
PSTN calls.

Prior poor Sarvam experience is a valid reason to require a blind benchmark; it
is not evidence that another provider is automatically safe. “Supports en-IN”
does not mean an entity-heavy hotel call will be transcribed correctly.

### Required later bake-off

The frozen corpus must cover Indian English, Hindi, Hinglish, and the selected
property's most common regional language; Hyderabad makes Telugu a test
hypothesis, not an enabled production language. It must include clean mobile
audio, degraded 8 kHz audio, noise, interruptions, code-switching, corrections,
local names, dates, guest counts, room/rate terms, taxes, phone numbers, and
payment language.

Required metrics include:

- WER/CER and entity exact-match rate;
- date, amount, phone-number, room-type, and property-name accuracy;
- end-of-turn, barge-in, interruption, and repair behavior;
- time to first audio and full end-to-end response latency;
- incorrect-action and policy-violation rate;
- randomized blind naturalness and listening-effort review;
- handoff/fallback success, cost per minute, retries, and regional availability.

No “99% accuracy” or “human-like” public claim is permitted without the exact
metric, corpus, sample size, confidence interval, and independent review.

## Privacy, telecom, and messaging

The Digital Personal Data Protection Act and Rules have phased commencement.
As of this research cut, institutional provisions are in force while important
processing, notice, consent, security, and data-principal provisions have later
commencement dates. The staged status is not permission to delay safe design.
StayZa should implement plain-language notice, purpose limitation, consent
records, access control, encryption, logging, retention/deletion, processor
contracts, breach procedures, and data minimization before a live pilot.

For outbound commercial communications, TRAI's framework regulates sender
registration, numbering, consent/preferences, templates, auto-diallers, and
robocalls. An ordinary 10-digit number must not be treated as an unrestricted
telemarketing route. Outbound AI calling remains disabled until Indian counsel
and the access provider confirm the exact PE/TM registration, numbering,
consent, and disclosure requirements. This paragraph does not classify an
inbound guest call as outbound telemarketing.

WhatsApp Business policy requires the recipient's number and opt-in permission
for subsequent messages or calls. Free-form replies are limited to the service
window; business-initiated messages use approved templates, and users retain
platform stop/block controls.

**Preliminary StayZa safety policy, pending Indian counsel:** clearly identify
StayZa as an automated assistant, do not record by default, provide immediate
human escape, and retain only redacted structured evaluation evidence unless a
separately approved recording path exists. These choices are intentionally
stricter than a claim about one settled rule applying to every channel.

## Provisional ICP and wedge hypothesis

This is not `COM-M2-ICP`.

| Dimension | Provisional hypothesis | Confidence | Required field validation |
|---|---|---|---|
| Property | Owner-led independent or locally branded economy-to-midscale hotel | Medium | Segment economics, decision cycle, operating fit |
| Size | Primary 15–50 rooms; separate 51–100 comparison cohort | Low–medium | Inquiry volume, staffing, software, ability to pay |
| Geography | Western Hyderabad business corridor first | Medium | Property density, buyer access, actual call demand |
| Buyer | Owner, GM, or operations head | Low | Contract authority and budget ownership |
| Champion | Front-office or operations lead | Low | Shift coverage and change capacity |
| Channels | OTA/Google plus phone and WhatsApp enquiries | Medium for coexistence, low for mix | Per-property discovery, enquiry, and completion share |
| Inventory | PMS/channel manager or reliable explicitly maintained source | High as a safety requirement | Exact integration and sync quality |
| Language | Indian English plus property-selected Hindi/Hinglish or Telugu | Low | Actual call-language distribution and native review |
| First workflow | FAQ, enquiry capture, read-only availability, WhatsApp continuation, handoff | Medium | Frequency, severity, acceptance, conversion value |

Provisional disqualifiers remain:

- no authoritative inventory/rate/policy source;
- mandatory new complex integration for the first pilot;
- no named operational champion or human fallback;
- paper-only or stale inventory presented as authoritative;
- language needs outside the evaluated corpus;
- unsafe recording, payment, credential, or guest-data expectations;
- unfunded mandatory provider dependency; or
- chain procurement/integration complexity inconsistent with a founding pilot.

## Requirements justified now

1. Keep telephony, STT, TTS, LLM, WhatsApp, and payment providers behind
   replaceable adapters.
2. Make the property system—not the LLM—the authority for availability, price,
   tax, policy, payment, and reservation state.
3. Version every property fact and make stale or unavailable facts fail closed.
4. Separate discovery source, enquiry channel, and final booking channel.
5. Instrument offered, answered, missed, abandoned, transferred, and recovered
   calls before claiming revenue impact.
6. Preserve hotel-local time, business-hours, and after-hours ownership.
7. Handoff a structured summary so staff do not ask the guest to repeat dates,
   occupancy, room need, quoted facts, and escalation reason.
8. Require explicit confirmation of dates, guest count, room/rate, tax, contact,
   and payment terms before any later state-changing action.
9. Verify payments only from provider events or staff reconciliation; never
   from screenshots, OTPs, or caller statements.
10. Keep all live booking, modification, cancellation, refund, and payment
    actions disabled until their later milestone gates pass.

## Fieldwork questions that remain mandatory

- Enquiries and offered calls per day, by hour, day, season, and channel.
- Answered, missed, abandoned, blocked, and callback outcomes.
- Discovery, enquiry, completion, cancellation, and net-revenue channel mix.
- Most frequent intents, unsafe exceptions, and unresolved questions.
- Front-desk staffing by shift, simultaneous duties, and after-hours ownership.
- PMS, channel manager, telephony, payment, and authoritative-data arrangement.
- Rate/inventory update frequency, stale-data incidents, and double-booking
  causes.
- English, Hindi, Hinglish, Telugu, and other call-language distribution.
- Recognition repair tolerance, acceptable latency, and handoff expectations.
- Consent, recording, retention, and deletion expectations.
- Buyer authority, budget, preferred price unit, sales cycle, and willingness
  to pay.
- Technical pilotability and signed intent.

For each pilot property, a representative 30-day baseline is preferable, with
longer or repeated windows where seasonality is material. This is a fieldwork
recommendation, not a new Milestone 2 acceptance threshold.

## Source register

Links and available content were checked on 11 August 2026. Access limitations
are noted, and every statistic retains its stated source/sample date.

### Government, regulator, and statutory sources

1. [Ministry of Tourism tourism-data catalog](https://data.tourism.gov.in/tourismdata)
   — official catalog for India Tourism Statistics publications; the older
   direct PDF URL was not stable when rechecked.
2. [NIDHI public dashboard](https://nidhi.tourism.gov.in/console/dashboardpublic)
   — current registered accommodation-unit counts; registration is not
   classification, activity, or readiness.
3. [NITI Aayog, Unlocking Growth in Tourism and Hospitality Sector](https://niti.gov.in/sites/default/files/2026-06/Unlocking-Growth-in-Tourism-and-Hospitality-Sector.pdf)
   — 2026 national lodging structure using definitions different from HVS.
4. [Ministry of Tourism Rajya Sabha Unstarred Question 1411](https://tourism.gov.in/sites/default/files/2025-12/usq.1411%20for%2011.12.2025.pdf)
   — official answer dated 11 December 2025;
   state tourist visits are not unique guests or room nights.
5. [GMR Airports Annual Report 2024–25](https://investor.gmraero.com/pdf/Annual%20Report_GAL_FY%202024-25.pdf)
   — Hyderabad Airport passenger traffic.
6. [MakeMyTrip FY2025 Form 20-F](https://www.sec.gov/Archives/edgar/data/1495153/000095017025086539/mmyt-20250331.htm)
   — statutory online room-night trend, not hotel channel share.
7. [NCHMCT front-office course material](https://www.nchm.gov.in/sites/default/files/2025-01/FC-in_Room_Division_Operations_I_Front_Office.pdf)
   — normative front-office responsibilities.
8. [MeitY DPDP commencement notification](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf)
   — official phased Act commencement.
9. [Digital Personal Data Protection Rules, 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)
    — official rules and phased commencement.
10. [TRAI February 2025 amendment summary](https://www.trai.gov.in/sites/default/files/2025-02/PR_No.11of2025.pdf)
    — consent, commercial communication, auto-dialler, and robocall changes.
11. [TRAI spam/UCC explainer](https://www.trai.gov.in/what-spam-or-ucc)
    — definitions and sender/recipient controls.

### Market and operating research

12. [HVS ANAROCK India Hospitality Report, 9 May 2025](https://www.theleela.com/prod/content/assets/2025-05/Industry%20Report%20%28Update%29%20-%2009May2025.pdf?VersionId=5Q4MxYyh.N5k.D.0YSmeQb4ITqh1m0lL)
    — Schloss Bangalore/The Leela-commissioned and paid industry report;
    organized/unorganized and branded/independent estimates are used only with
    that sponsor boundary.
13. [Hotelivate 2025 Indian Hospitality Trends & Opportunities](https://www.hotelivate.com/wp-content/uploads/2025/10/TO-Oct2025.pdf)
    — branded national/Hyderabad sample and revised operating metrics.
14. [Viceroy-commissioned HVS Hyderabad feasibility study, November 2025](https://www.viceroyhotels.in/files/HVSA%20Valuation%20Report.pdf)
    — client-commissioned feasibility work using a competitive set; retained
    only as a conflicting comparator.
15. [JLL Indian Hotel Sector, 25 March 2025](https://www.jll.com/en-in/newsroom/indian-hotel-sector-soars-revpar-up-23-tier-ii-iii-cities-lead)
    — branded investment/signing evidence; not small-hotel telemetry.
16. [CBRE–CREDAI Telangana, 20 August 2024](https://www.cbre.co.in/press-releases/talent-technology-and-re-in-telangana-are-propelling-the-economic-expansion-cbre-credai-telangana-report)
    — Hyderabad office/demand context.
17. [VIDEC Indian Traveller Behaviour Insights 2023](https://videc.co/wp-content/uploads/2024/02/VIDECs-Indian-Traveler-Behavior-Insights-Report-2023_comp.pdf)
    — consumer booking, mobile, and payment survey; not hotel records.
18. [CRISIL assessment of India's travel industry, August 2023](https://s22.q4cdn.com/850749348/files/doc_downloads/ir_india/MaterialContracts/39-Report-titled-Assessment-of-the-travel-industry-in-India-dated-August-2023-prepared-and-released-by-CRISIL-and-commissioned-and-paid-for-by-our-Company.pdf)
    — Yatra-commissioned online gross-booking-value/market-sizing estimate.
19. [FHRAI/HVS Indian Hotel Industry Survey 2014–15](https://www.hotelnewsresource.com/pdf16/HVS0118162.pdf)
    — historical direct-reservation and PMS evidence; stale for current rates.
20. [FHRAI workforce-shortage statement, 20 December 2024](https://www.fhrai.com/news_details.aspx?Id=64ef772f-5c0e-466a-8dbe-1c279a1da43e)
    — association statement and recommendation summary; not
    independent-hotel staffing telemetry.
21. [HEDNA/NYU/RateGain State of Distribution 2025](https://www.stateofdistribution.com/reports/The-State-of-Distribution-Report-2025.pdf)
    — global, digitally mature distribution sample; useful for requirements,
    not Indian penetration.
22. [Google/Kantar India Travellers Study 2025](https://business.google.com/in/think/consumer-insights/travel-trends-marketing-india/)
    — 1,000 online adults; online-sample limitation.
23. [STAAH 2024 India channel ranking](https://blog.staah.com/featured/staahs-2024-channel-insights-direct-bookings-surge-in-india)
    — vendor-network ranking with no percentage mix.
24. [Meta/Bain Win With Conversations 2024](https://about.fb.com/wp-content/uploads/2024/05/Win-With-Conversations-Report_2024.pdf)
    — cross-industry conversational-commerce survey; not hotel share.

### Official platform and provider documentation

25. [WhatsApp Business Messaging Policy](https://whatsappbusiness.com/policy/)
    — opt-in, service-window, and template rules.
26. [Sarvam model and API documentation](https://docs.sarvam.ai/api/getting-started/models/saaras)
    and [public pricing](https://www.sarvam.ai/api-pricing) — documented
    capability and tariff only; quality unverified.
27. [Google Chirp 3 STT](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3),
    [Chirp 3 HD TTS](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd),
    and [STT pricing](https://cloud.google.com/speech-to-text/pricing).
28. [Azure Speech language and voice support](https://learn.microsoft.com/en-in/azure/ai-services/speech-service/language-support?tabs=stt-tts).
29. [Deepgram model/language matrix](https://developers.deepgram.com/docs/models-languages-overview/)
    and [pricing](https://deepgram.com/pricing).
30. [ElevenLabs models](https://elevenlabs.io/docs/overview/models) and
    [latency guidance](https://elevenlabs.io/docs/api-reference/reducing-latency).
31. [OpenAI GPT-Realtime documentation](https://developers.openai.com/api/docs/models/gpt-realtime).
32. [Gemini Live API](https://ai.google.dev/gemini-api/docs/live-api) and
    [best practices](https://ai.google.dev/gemini-api/docs/live-api/best-practices).
33. [Exotel AgentStream connection guide](https://docs.exotel.com/exotel-agentstream/connect-voice-ai-api).
34. [Twilio India voice guidelines](https://www.twilio.com/en-us/guidelines/in/voice).
35. [Svarah Indian-accented-English benchmark](https://arxiv.org/pdf/2305.15760)
    — older academic evidence of evaluation structure, not a current ranking.
36. [NIST AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
    — generative-AI risk-management guidance.

### Competitor capability sources

37. [Canary hospitality AI Voice announcement](https://www.canarytechnologies.com/press/ai-voice-platform-hospitality).
38. [PolyAI hospitality/AWS page](https://poly.ai/our-partners/aws-hospitality).
39. [AI Hotel pricing](https://www.aihotel.io/prijzen).
40. [HiJiffy plans](https://www.hijiffy.com/plans-and-pricing).
41. [Asksuite product site](https://asksuite.com/br/).
42. [Quinta hotel chatbot](https://www.quinta.im/en/hotel-chatbot/)
    — current destination reached from the legacy Quicktext product URL.
43. [Hotelogix cloud PMS](https://www.hotelogix.com/hotelogix-cloud-based-property-management-system).
44. [AxisRooms pricing](https://www.axisrooms.com/products/axisrooms-pricing/).
45. [Interakt pricing](https://www.interakt.shop/pricing-us/).

## Research disposition

- Secondary-research lane: `complete_for_2026-08-11_cut`
- Independent field-validation lane: `not_started`
- Accepted ICP: `no`
- Signed LOIs: `0`
- Technically pilotable properties: `0`
- Provider selected or activated: `no`
- Public product/accuracy/ROI claims authorized: `none`
- Required revalidation: before fieldwork, provider benchmarking, any public
  claim change, and at least every 90 days for time-sensitive provider or legal
  facts
