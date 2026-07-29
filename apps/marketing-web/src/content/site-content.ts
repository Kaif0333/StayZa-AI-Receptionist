export interface NavigationLink {
  label: string;
  href: string;
  description: string;
}

export interface FooterNavigationGroup {
  label: string;
  items: readonly NavigationLink[];
}

export const primaryNavigation = [
  {
    label: "Product",
    href: "/product",
    description: "Explore the StayZa AI Front Desk product story.",
  },
  {
    label: "Solutions",
    href: "/solutions",
    description: "Explore factual examples for candidate property contexts.",
  },
  {
    label: "Pricing",
    href: "/pricing",
    description: "Review the current non-binding launch hypotheses.",
  },
  {
    label: "Resources",
    href: "/resources",
    description: "Read factual product and launch guidance.",
  },
  {
    label: "Company",
    href: "/company",
    description:
      "Learn how StayZa is building with hotel reality, clear authority, and evidence before scale.",
  },
] as const satisfies readonly NavigationLink[];

export type PrimaryNavigationItem = (typeof primaryNavigation)[number];

const solutionNavigation = [
  {
    label: "Hotels",
    href: "/solutions/hotels",
    description: "Factual enquiry and booking examples for hotels.",
  },
  {
    label: "Villas",
    href: "/solutions/villas",
    description: "Factual enquiry examples for villa stays.",
  },
  {
    label: "Lodges",
    href: "/solutions/lodges",
    description: "Factual direct-enquiry examples for lodges.",
  },
  {
    label: "Hostels",
    href: "/solutions/hostels",
    description: "Factual room and policy examples for hostels.",
  },
  {
    label: "PGs",
    href: "/solutions/pgs",
    description: "Factual stay and policy examples for PG properties.",
  },
  {
    label: "Resorts",
    href: "/solutions/resorts",
    description: "Factual policy-aware enquiry examples for resorts.",
  },
  {
    label: "Service apartments",
    href: "/solutions/service-apartments",
    description: "Factual extended-stay examples for service apartments.",
  },
] as const satisfies readonly NavigationLink[];

export const footerNavigation = [
  {
    label: "Product",
    items: [
      primaryNavigation[0],
      {
        label: "Features",
        href: "/features",
        description: "Review capabilities and their human-control boundaries.",
      },
      {
        label: "How it works",
        href: "/how-it-works",
        description: "Follow the intended enquiry-to-booking workflow.",
      },
      primaryNavigation[2],
      {
        label: "Demo",
        href: "/demo",
        description: "Explore a deterministic synthetic demonstration.",
      },
    ],
  },
  {
    label: "Solutions",
    items: [primaryNavigation[1], ...solutionNavigation],
  },
  {
    label: "Programs",
    items: [
      primaryNavigation[4],
      {
        label: "Founding Hotels",
        href: "/founding-hotels",
        description:
          "See the candidate discovery and supervised pilot-fit criteria.",
      },
      {
        label: "Pilot",
        href: "/pilot",
        description:
          "Understand the supervised pilot hypothesis and its gates.",
      },
      {
        label: "Get started",
        href: "/get-started",
        description: "Choose a demo, discovery, or existing-customer path.",
      },
    ],
  },
  {
    label: "Resources and help",
    items: [
      primaryNavigation[3],
      {
        label: "FAQ",
        href: "/faq",
        description:
          "Find answers about the product, pilot, data, and pricing.",
      },
      {
        label: "Contact",
        href: "/contact",
        description: "Contact the StayZa team about a business enquiry.",
      },
      {
        label: "Help",
        href: "/help",
        description: "Choose public help or existing-customer sign in.",
      },
      {
        label: "Hotel sign in",
        href: "/login",
        description: "Open the separate authenticated hotel application path.",
      },
    ],
  },
  {
    label: "Trust and legal",
    items: [
      {
        label: "Security",
        href: "/security",
        description:
          "Review the intended control model and current limitations.",
      },
      {
        label: "Privacy",
        href: "/privacy",
        description: "Review the pre-revenue public and lead-data summary.",
      },
      {
        label: "Terms",
        href: "/terms",
        description: "Review website and synthetic-demonstration terms.",
      },
    ],
  },
] as const satisfies readonly FooterNavigationGroup[];

export type FooterNavigation = typeof footerNavigation;

export interface SolutionContent {
  slug: string;
  href: `/solutions/${string}`;
  eyebrow: string;
  title: string;
  summary: string;
  example: string;
  fitNote: string;
  needs: readonly string[];
  designedResponse: readonly string[];
  boundary: string;
  callToAction: NavigationLink;
}

const sharedSolutionCapabilities = [
  "Communicate approved property information and clarify stay details",
  "Use deterministic services to validate availability, rates, taxes, policies, and holds",
  "Continue with consent through messaging or move uncertainty and exceptions to hotel staff",
] as const;

export const solutions = [
  {
    slug: "hotels",
    href: "/solutions/hotels",
    eyebrow: "Candidate solution",
    title: "A clearer enquiry path for hotels",
    summary:
      "StayZa is being designed to help hotel teams handle repeat questions, communicate validated room options, and continue a booking without giving the AI operational authority.",
    example:
      "A caller asks about a two-night stay for two adults. StayZa can clarify the dates and guest count, then communicate only the room options and totals returned by deterministic services.",
    fitNote:
      "Potential fit is assessed through discovery. The hotel's workflow, inventory authority, call volume, language needs, external systems, and operational champion must be validated before a pilot discussion advances.",
    needs: [
      "A clear source of truth for rooms, rates, taxes, and policies",
      "A named owner or manager for approvals and exceptions",
      "A practical staff handoff and callback path",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "The public experience is illustrative. It does not connect to a live hotel, create inventory, confirm a booking, or activate a provider.",
    callToAction: {
      label: "Check pilot fit",
      href: "/founding-hotels",
      description:
        "Review the discovery criteria before sharing business details.",
    },
  },
  {
    slug: "villas",
    href: "/solutions/villas",
    eyebrow: "Candidate solution",
    title: "Grounded guest communication for villas",
    summary:
      "Villa enquiries often depend on dates, guest count, configured room arrangements, approved amenities, arrival information, and house policies. StayZa is intended to communicate only approved facts.",
    example:
      "A family asks whether a villa suits four guests. StayZa can clarify dates and occupancy, communicate configured amenities and policy, and leave unusual whole-property arrangements or exceptions with staff.",
    fitNote:
      "Suitability depends on an agreed inventory source, a responsible operator, documented pricing and policy, and a staff fallback. Complex external inventory or custom stay arrangements may fall outside the first pilot slice.",
    needs: [
      "Configured rooms or room types with approved occupancy rules",
      "Documented rates, taxes, amenities, and house policies",
      "A responsible person for special arrangements and exceptions",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "StayZa does not add villa-management, housekeeping, concierge, catering, transport, or whole-property contracting features that are outside the core Front Desk scope.",
    callToAction: {
      label: "Check pilot fit",
      href: "/founding-hotels",
      description: "Review the discovery criteria for a villa property.",
    },
  },
  {
    slug: "lodges",
    href: "/solutions/lodges",
    eyebrow: "Candidate solution",
    title: "Simple enquiry follow-through for lodges",
    summary:
      "StayZa is intended to help lodge teams capture structured stay details, answer approved property questions, and offer a staff-supported path toward booking follow-through.",
    example:
      "A traveller asks about tonight's room options and late arrival. StayZa can clarify the stay details, communicate backend-validated options and published arrival policy, and create a staff recovery path when approval is needed.",
    fitNote:
      "Suitability depends on a responsible operator, truthful inventory authority, clear rates and policies, and call and support expectations that fit the funded pilot cap.",
    needs: [
      "Approved room, rate, tax, and policy information",
      "A named person for arrival approvals and exceptions",
      "A manual callback or handoff path during uncertainty",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "StayZa does not replace physical reception, key handover, cash handling, safety response, room inspection, or lodge staff approval of exceptions.",
    callToAction: {
      label: "Check pilot fit",
      href: "/founding-hotels",
      description: "Review the discovery criteria for a lodge property.",
    },
  },
  {
    slug: "hostels",
    href: "/solutions/hostels",
    eyebrow: "Candidate solution",
    title: "Policy-aware enquiry support for hostels",
    summary:
      "StayZa is being designed to clarify dates, guest count, configured room types, approved amenities, and hostel policies before communicating a backend-supported option.",
    example:
      "A caller asks about a private room for three guests. StayZa can check a configured room type and its policy; any bed-level allocation, group arrangement, or unsupported inventory detail remains with staff.",
    fitNote:
      "A hostel is pilotable only when its inventory can be represented truthfully by the approved room model. Bed-level, group, or external-channel complexity may require a later integration or staff-only handling.",
    needs: [
      "Configured room types and occupancy rules that match operations",
      "Approved age, arrival, stay, and property policies",
      "Staff control of group, bed-allocation, and exception requests",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "The public example does not claim bed-level inventory, group booking automation, access control, food service, or any other hostel-specific module.",
    callToAction: {
      label: "Check pilot fit",
      href: "/founding-hotels",
      description: "Review the discovery criteria for a hostel property.",
    },
  },
  {
    slug: "pgs",
    href: "/solutions/pgs",
    eyebrow: "Candidate solution",
    title: "Grounded enquiry handling for PG properties",
    summary:
      "StayZa is intended to help PG operators clarify requested stay dates, guest count, configured room types, approved pricing, amenities, and house policies without inventing longer-stay terms.",
    example:
      "A prospective resident asks about a configured room type and house policy. StayZa can communicate approved information, while deposits, contracts, resident screening, recurring billing, and negotiated terms remain outside the core flow or with staff.",
    fitNote:
      "Fit depends on whether the PG's stay and inventory model can be represented by approved property, room, rate, tax, and policy data. Longer-term commercial or identity workflows require separate review.",
    needs: [
      "Configured rooms, rates, amenities, and house policies",
      "A responsible operator for longer-stay terms and approvals",
      "A staff path for identity, contract, deposit, and billing questions",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "StayZa does not claim tenancy management, resident screening, lease or contract execution, deposit handling, recurring billing, or access-control features.",
    callToAction: {
      label: "Discuss the property",
      href: "/contact",
      description: "Start a factual business-fit discussion for a PG property.",
    },
  },
  {
    slug: "resorts",
    href: "/solutions/resorts",
    eyebrow: "Candidate solution",
    title: "Policy-aware enquiry support for resorts",
    summary:
      "Resort enquiries can involve occupancy rules, approved amenities, arrival plans, and exceptions. StayZa is intended to communicate only what approved property data and deterministic services support.",
    example:
      "A family asks about rooms, occupancy, approved amenities, and arrival policy for a weekend. StayZa can communicate validated options; packages, group requests, negotiations, and exceptional arrangements move to resort staff.",
    fitNote:
      "A resort is not assumed to be pilotable. Complex packages, external inventory, group requests, and unsupported integrations require discovery and may disqualify the first pilot slice.",
    needs: [
      "Approved room, occupancy, amenity, rate, and policy data",
      "Truthful inventory authority across every selling channel",
      "Staff ownership of packages, negotiations, disputes, and exceptions",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "The public experience does not add resort activity, package, food and beverage, transport, spa, event, or group-booking modules.",
    callToAction: {
      label: "Discuss the property",
      href: "/contact",
      description: "Start a business-fit conversation for a resort.",
    },
  },
  {
    slug: "service-apartments",
    href: "/solutions/service-apartments",
    eyebrow: "Candidate solution",
    title: "Clear stay enquiries for service apartments",
    summary:
      "StayZa is being designed to clarify stay dates, guest count, configured room types, approved amenities, rates, taxes, and policies for service-apartment enquiries.",
    example:
      "A guest asks about a multi-week stay for two people. StayZa can communicate a backend-validated option and approved policy, while corporate terms, contracts, recurring charges, and exceptional extensions remain with staff.",
    fitNote:
      "Suitability depends on truthful inventory and rate authority plus a clear distinction between supported reservations and longer-term commercial or contractual arrangements.",
    needs: [
      "Configured rooms, occupancy, amenities, rates, taxes, and policies",
      "A named operator for extension and longer-stay decisions",
      "Staff control of corporate, contract, and exceptional terms",
    ],
    designedResponse: sharedSolutionCapabilities,
    boundary:
      "StayZa does not claim lease execution, recurring billing, property maintenance, housekeeping scheduling, or corporate-account management for service apartments.",
    callToAction: {
      label: "Check pilot fit",
      href: "/founding-hotels",
      description:
        "Review the discovery criteria for a service-apartment property.",
    },
  },
] as const satisfies readonly SolutionContent[];

export type Solution = (typeof solutions)[number];
export type SolutionSlug = Solution["slug"];

export function isSolutionSlug(value: string): value is SolutionSlug {
  return solutions.some(({ slug }) => slug === value);
}

export function findSolution(value: string): Solution | undefined {
  return solutions.find(({ slug }) => slug === value);
}

export interface PricingPlan {
  id: string;
  name: string;
  monthlyPrice: string;
  monthlyPriceInr: number | null;
  aiMinutes: number | null;
  roomLimit: number | null;
  staffUserLimit: number | null;
  concurrentAiCalls: number | null;
  analyticsHistory: string;
  overagePerMinuteInr: number | null;
  summary: string;
  includesCoreFrontDesk: true;
  hypothesis: true;
  callToAction: NavigationLink;
}

export const pricingPlans = [
  {
    id: "essential",
    name: "Essential",
    monthlyPrice: "₹4,999",
    monthlyPriceInr: 4_999,
    aiMinutes: 300,
    roomLimit: 30,
    staffUserLimit: 5,
    concurrentAiCalls: 1,
    analyticsHistory: "90 days",
    overagePerMinuteInr: 16,
    summary:
      "A launch hypothesis for a smaller property with one AI call at a time.",
    includesCoreFrontDesk: true,
    hypothesis: true,
    callToAction: {
      label: "Discuss Essential",
      href: "/contact",
      description:
        "Ask how the current Essential hypothesis may fit a property.",
    },
  },
  {
    id: "growth",
    name: "Growth",
    monthlyPrice: "₹9,999",
    monthlyPriceInr: 9_999,
    aiMinutes: 700,
    roomLimit: 100,
    staffUserLimit: 15,
    concurrentAiCalls: 2,
    analyticsHistory: "12 months",
    overagePerMinuteInr: 15,
    summary:
      "A launch hypothesis for a property needing more usage and staff access.",
    includesCoreFrontDesk: true,
    hypothesis: true,
    callToAction: {
      label: "Discuss Growth",
      href: "/contact",
      description: "Ask how the current Growth hypothesis may fit a property.",
    },
  },
  {
    id: "professional",
    name: "Professional",
    monthlyPrice: "₹19,999",
    monthlyPriceInr: 19_999,
    aiMinutes: 1_500,
    roomLimit: 250,
    staffUserLimit: 40,
    concurrentAiCalls: 4,
    analyticsHistory: "24 months",
    overagePerMinuteInr: 14,
    summary:
      "A launch hypothesis for a larger operating team and higher call allowance.",
    includesCoreFrontDesk: true,
    hypothesis: true,
    callToAction: {
      label: "Discuss Professional",
      href: "/contact",
      description:
        "Ask how the current Professional hypothesis may fit a property.",
    },
  },
  {
    id: "enterprise",
    name: "Enterprise",
    monthlyPrice: "Custom",
    monthlyPriceInr: null,
    aiMinutes: null,
    roomLimit: null,
    staffUserLimit: null,
    concurrentAiCalls: null,
    analyticsHistory: "Custom",
    overagePerMinuteInr: null,
    summary:
      "A discussion-led hypothesis for requirements outside the standard limits.",
    includesCoreFrontDesk: true,
    hypothesis: true,
    callToAction: {
      label: "Discuss Enterprise",
      href: "/contact",
      description:
        "Start a requirements discussion without implying activation.",
    },
  },
] as const satisfies readonly PricingPlan[];

export type PricingPlanDefinition = (typeof pricingPlans)[number];
export type PricingPlanId = PricingPlanDefinition["id"];

export interface FoundingPilotHypothesis {
  name: string;
  price: string;
  priceInr: number;
  propertyLimit: number;
  liveAiMinutes: number;
  durationDays: number;
  supervised: true;
  includes: readonly string[];
  disclosure: string;
  callToAction: NavigationLink;
}

export const foundingPilotHypothesis = {
  name: "Founding Hotel",
  price: "₹4,999",
  priceInr: 4_999,
  propertyLimit: 1,
  liveAiMinutes: 150,
  durationDays: 14,
  supervised: true,
  includes: [
    "Guided onboarding",
    "Staff training",
    "Performance report",
    "Credit treatment governed by the active sales offer",
  ],
  disclosure:
    "Non-binding configurable launch hypothesis for a 14-day supervised pilot. Entry requires current discovery, agreement, funding, technical, safety, and responsible-human gates. It is not self-service production activation.",
  callToAction: {
    label: "Discuss pilot readiness",
    href: "/founding-hotels",
    description:
      "Review candidate fit and the gates before applying for discovery.",
  },
} as const satisfies FoundingPilotHypothesis;

export interface FeatureGroup {
  id: string;
  eyebrow: string;
  title: string;
  summary: string;
  highlights: readonly string[];
  boundary: string;
  href: string;
}

export const featureGroups = [
  {
    id: "guest-communication",
    eyebrow: "AI communicates",
    title: "Focused hotel enquiry conversations",
    summary:
      "StayZa is designed to identify guest intent, ask focused questions, and communicate approved property information in clear language.",
    highlights: [
      "Short, structured enquiry flow",
      "Clarification when dates or needs are ambiguous",
      "Language profiles enabled only after their quality gates pass",
    ],
    boundary:
      "The AI must not invent policy, room, price, tax, discount, booking, payment, cancellation, or refund facts.",
    href: "/product",
  },
  {
    id: "deterministic-room-truth",
    eyebrow: "Backend validates",
    title: "Deterministic room and price truth",
    summary:
      "Availability, rates, taxes, policy checks, and temporary holds belong to deterministic services backed by approved property data.",
    highlights: [
      "Half-open stay-date checks",
      "Validated quote and policy inputs",
      "PostgreSQL protection against overlapping allocations",
    ],
    boundary:
      "A generated answer never becomes inventory or commercial truth, and the public demo uses synthetic records only.",
    href: "/how-it-works",
  },
  {
    id: "messaging-continuation",
    eyebrow: "Guest reviews",
    title: "Consent-led messaging continuation",
    summary:
      "The intended journey can move from a concise call to a reviewable booking card after the guest agrees to continue through messaging.",
    highlights: [
      "Critical dates, guests, room, price, and policy shown for review",
      "Explicit confirmation before a payment step",
      "A staff-assisted alternative when messaging is unsuitable",
    ],
    boundary:
      "The public journey is synthetic and sends no WhatsApp message, SMS, payment link, or guest information.",
    href: "/demo",
  },
  {
    id: "verified-payment",
    eyebrow: "Provider event verifies",
    title: "Payment state from verified events",
    summary:
      "Online payment state is intended to change only after a validated provider event or reconciliation reaches deterministic backend services.",
    highlights: [
      "Signed event verification",
      "Idempotent processing",
      "Amount, currency, and reservation-reference checks",
    ],
    boundary:
      "A screenshot, message, transcript, or AI statement cannot establish online payment or booking confirmation.",
    href: "/security",
  },
  {
    id: "hotel-workspace",
    eyebrow: "Staff stays informed",
    title: "A visual hotel operations workspace",
    summary:
      "The product vision includes a clear room map, reservation state, handoff queue, and owner or manager insight surfaces for authorized staff.",
    highlights: [
      "Property-scoped room and reservation views",
      "Explicit permission checks for every action",
      "Auditable changes and operational status",
    ],
    boundary:
      "Public previews expose no authenticated hotel operation, tenant data, guest record, live room state, or customer metric.",
    href: "/#workspace-title",
  },
  {
    id: "human-recovery",
    eyebrow: "Humans control exceptions",
    title: "Clarification, callback, or human handoff",
    summary:
      "When confidence, policy, provider health, or authority is insufficient, the safe outcome is clarification, messaging continuation, callback, or staff handoff.",
    highlights: [
      "No guessing under uncertainty",
      "Staff control of exceptions, refunds, and paid-booking cancellation",
      "Recorded handoff outcome and manual recovery path",
    ],
    boundary:
      "StayZa is not intended to replace physical reception, safety response, dispute handling, cash handling, or unusual negotiation.",
    href: "/how-it-works#workflow-recovery-title",
  },
] as const satisfies readonly FeatureGroup[];

export type FeatureGroupDefinition = (typeof featureGroups)[number];
export type FeatureGroupId = FeatureGroupDefinition["id"];

export type WorkflowAuthority =
  | "Guest"
  | "AI communication"
  | "Deterministic backend"
  | "StayZa messaging"
  | "Verified provider event";

export interface WorkflowStep {
  step: number;
  id: string;
  title: string;
  description: string;
  authority: WorkflowAuthority;
  safetyNote: string;
}

export const workflowSteps = [
  {
    step: 1,
    id: "guest-enquiry",
    title: "A guest starts an enquiry",
    description:
      "The intended journey begins with a short hotel call and a clear guest need.",
    authority: "Guest",
    safetyNote:
      "The public demonstration uses a fictional caller and synthetic details.",
  },
  {
    step: 2,
    id: "intent-and-details",
    title: "AI clarifies the request",
    description:
      "StayZa asks for the dates, guest count, and relevant preferences needed for a safe availability check.",
    authority: "AI communication",
    safetyNote:
      "Ambiguous critical fields must be clarified instead of inferred.",
  },
  {
    step: 3,
    id: "availability-and-quote",
    title: "Backend services check room truth",
    description:
      "Deterministic services validate inventory, policy, rate, tax, and occupancy inputs before returning an option.",
    authority: "Deterministic backend",
    safetyNote:
      "The AI cannot create availability, a quote, or a hold on its own.",
  },
  {
    step: 4,
    id: "room-option",
    title: "AI explains a validated option",
    description:
      "The guest hears no more than two relevant room options supported by the backend result.",
    authority: "AI communication",
    safetyNote:
      "Unknown policy or price details trigger clarification or staff help.",
  },
  {
    step: 5,
    id: "booking-card",
    title: "The journey continues for review",
    description:
      "With consent, StayZa can present the critical fields in a messaging booking card for the guest to review.",
    authority: "StayZa messaging",
    safetyNote: "Every critical booking field requires explicit confirmation.",
  },
  {
    step: 6,
    id: "verified-payment-event",
    title: "A verified event establishes payment state",
    description:
      "Only a validated, signed provider event or reconciliation can establish an online payment result.",
    authority: "Verified provider event",
    safetyNote: "A screenshot or message does not confirm online payment.",
  },
  {
    step: 7,
    id: "confirmed-room-state",
    title: "Confirmed state reaches the hotel workspace",
    description:
      "After deterministic confirmation, the reservation and room state can update for authorized hotel staff.",
    authority: "Deterministic backend",
    safetyNote:
      "The synthetic demonstration changes no live room or booking state.",
  },
] as const satisfies readonly WorkflowStep[];

export type WorkflowStepDefinition = (typeof workflowSteps)[number];

export type FrequentlyAskedQuestionCategory =
  "Product" | "Pilot" | "Pricing" | "Data and security" | "Access";

export interface FrequentlyAskedQuestion {
  id: string;
  category: FrequentlyAskedQuestionCategory;
  question: string;
  answer: string;
}

export const frequentlyAskedQuestions = [
  {
    id: "what-is-stayza",
    category: "Product",
    question: "What is StayZa?",
    answer:
      "StayZa is an India-first hospitality software product under development. Its first product is intended to help hotel teams handle enquiries and guide guests toward a safe booking follow-through while deterministic services and hotel staff retain operational authority.",
  },
  {
    id: "is-demo-live",
    category: "Product",
    question: "Is the website demonstration connected to a live hotel?",
    answer:
      "No. It is a deterministic synthetic demonstration with fictional calls, rooms, messages, payment events, and booking state. It uses no live provider, customer deployment, or hotel inventory.",
  },
  {
    id: "who-controls-availability",
    category: "Product",
    question: "Does the AI decide room availability or price?",
    answer:
      "No. The intended architecture requires deterministic backend services to validate availability, price, tax, policy, and holds. The AI may communicate a validated result but must not invent one.",
  },
  {
    id: "payment-proof",
    category: "Product",
    question: "Can a payment screenshot confirm a booking?",
    answer:
      "No. Online payment state must come from a validated provider event or reconciliation. A screenshot, message, transcript, or AI statement cannot confirm payment.",
  },
  {
    id: "human-role",
    category: "Product",
    question: "Does StayZa replace hotel staff?",
    answer:
      "No. Hotel staff remain responsible for physical reception, cash, safety, disputes, unusual negotiations, policy exceptions, refunds, and paid-booking cancellation decisions. Uncertainty must lead to clarification or human recovery.",
  },
  {
    id: "language-availability",
    category: "Product",
    question: "Which languages are available?",
    answer:
      "Language priorities are evaluated separately. A production language profile may be enabled only after its voice-quality and critical-field gates pass, so the public website does not promise a currently active language route.",
  },
  {
    id: "pricing-status",
    category: "Pricing",
    question: "Are the listed prices final offers?",
    answer:
      "No. The visible values are unchanged configurable launch hypotheses, exclude applicable GST, and remain subject to a versioned sales offer, measured provider costs, and responsible approval. The website does not provide self-service activation.",
  },
  {
    id: "founding-hotel",
    category: "Pilot",
    question: "What is the Founding Hotel program?",
    answer:
      "It is a candidate discovery and supervised-pilot path. Fit, inventory authority, an operational champion, technical constraints, signed agreements, eligible funding, safety evidence, and responsible-human gates must be current before live activity can begin.",
  },
  {
    id: "public-data",
    category: "Data and security",
    question: "What data can the public website accept?",
    answer:
      "Only minimized, consented business-contact details may be accepted when the secure lead boundary is enabled. The public surface must reject guest data, hotel-operational data, rates, policies, identity documents, payment data, provider credentials, and secrets.",
  },
  {
    id: "security-status",
    category: "Data and security",
    question: "What does StayZa say about security today?",
    answer:
      "The product requirements call for tenant isolation, least privilege, encryption, audit, abuse controls, retention, deletion, monitoring, backup, and fail-closed behavior. Public material describes this control model without claiming an external certification or completed production review.",
  },
  {
    id: "provider-status",
    category: "Pilot",
    question: "Which voice, messaging, or payment provider is active?",
    answer:
      "The public experience does not select or activate a provider. Any later provider slice requires current technical, commercial, legal, privacy, cost, fallback, and responsible-human evidence.",
  },
  {
    id: "existing-customer-access",
    category: "Access",
    question: "Where do existing hotel users sign in?",
    answer:
      "Use Hotel sign in to open the separate authenticated application. Product education, pricing hypotheses, the synthetic demo, help, resources, contact, and legal pages remain public.",
  },
] as const satisfies readonly FrequentlyAskedQuestion[];

export type FrequentlyAskedQuestionDefinition =
  (typeof frequentlyAskedQuestions)[number];

export const forbiddenPublicClaims = [
  "Always Perfect",
  "100% accurate",
  "zero missed calls",
  "never miss",
  "500+ hotels",
  "ISO certified",
  "PCI certified",
  "guaranteed revenue",
  "guaranteed bookings",
  "bank-grade",
  "fully autonomous",
  "production-ready",
  "live at hotels",
] as const;

export type ForbiddenPublicClaim = (typeof forbiddenPublicClaims)[number];

export interface ClaimSafeCopy {
  statusEyebrow: string;
  heroHeadline: string;
  heroBody: string;
  primaryAction: NavigationLink;
  secondaryAction: NavigationLink;
  syntheticDemoLabel: string;
  productStatusDisclosure: string;
  pricingDisclosure: string;
  pilotDisclosure: string;
  securityDisclosure: string;
  providerDisclosure: string;
  languageDisclosure: string;
  leadDisclosure: string;
}

export const claimSafeCopy = {
  statusEyebrow: "Pre-revenue product experience",
  heroHeadline: "A clearer path from hotel enquiry to booking follow-through.",
  heroBody:
    "StayZa is building a hospitality-specific AI Front Desk that can communicate with guests while deterministic services validate room, price, payment, and booking truth and hotel staff control exceptions.",
  primaryAction: {
    label: "Explore demo",
    href: "/demo",
    description:
      "Explore the synthetic experience or request a guided discussion.",
  },
  secondaryAction: {
    label: "See how it works",
    href: "/how-it-works",
    description: "Follow each authority boundary in the intended workflow.",
  },
  syntheticDemoLabel:
    "Synthetic demonstration — no live call, provider, payment, room, or booking.",
  productStatusDisclosure:
    "This pre-revenue public experience explains a product under development. It does not represent customer deployment, production activation, or accepted pilot evidence.",
  pricingDisclosure:
    "All prices are configurable, non-binding launch hypotheses and exclude applicable GST. Limits, overage, eligibility, and availability require an active versioned sales offer.",
  pilotDisclosure:
    "The Founding Hotel values are a configurable pilot hypothesis. Live activity depends on discovery, agreements, eligible funding, technical readiness, safety evidence, and responsible-human approval.",
  securityDisclosure:
    "Security content describes required architecture and controls. It is not an external certification, audit conclusion, or production-readiness statement.",
  providerDisclosure:
    "The public experience uses no real telephony, speech, language-model, messaging, payment, email, SMS, or hotel provider.",
  languageDisclosure:
    "Language profiles are enabled for production only after their quality and critical-field gates pass.",
  leadDisclosure:
    "Business-contact intake must remain disabled unless minimized consent, encryption, access, abuse, retention, deletion, export, backup, monitoring, spend-cap, and manual-recovery controls are operating.",
} as const satisfies ClaimSafeCopy;

export interface PublicSummary {
  title: string;
  summary: string;
  points: readonly string[];
  action: NavigationLink;
}

export const legalSummaries = {
  privacy: {
    title: "Privacy summary",
    summary:
      "This pre-revenue website may accept only consented business-contact details when the secure lead boundary is enabled. It must not receive guest data, hotel-operational data, inventory, rates, policies, identity documents, payment data, provider credentials, or secrets.",
    points: [
      "Collect only the minimum fields needed for a business enquiry and record purpose and consent.",
      "Require encryption, least privilege, redacted logs, abuse controls, retention, deletion, export, backup, monitoring, and a hard spend cap before durable storage is enabled.",
      "Disable submission and use the published manual contact path if those controls or durable storage are unavailable.",
    ],
    action: {
      label: "Contact the privacy owner",
      href: "/contact",
      description:
        "Send a business privacy question without guest or hotel-operation data.",
    },
  },
  terms: {
    title: "Website terms summary",
    summary:
      "Website content and the synthetic demonstration are for product education. They do not create a hotel agreement, activate a provider, process payment, reserve a room, or confirm a booking.",
    points: [
      "Synthetic conversations, rooms, messages, payment events, and metrics are fictional demonstration data.",
      "Pricing and pilot values are non-binding launch hypotheses, exclude applicable GST, and require a current sales offer.",
      "Product, provider, language, security, pilot, and deployment availability remains subject to its applicable evidence and responsible approval.",
    ],
    action: {
      label: "Ask a terms question",
      href: "/contact",
      description: "Contact the StayZa team about the public website terms.",
    },
  },
} as const satisfies Record<"privacy" | "terms", PublicSummary>;

export type LegalSummaryKey = keyof typeof legalSummaries;

export interface HelpOption {
  title: string;
  summary: string;
  action: NavigationLink;
}

export const helpSummary = {
  existingCustomer: {
    title: "Existing hotel customer",
    summary:
      "Use Hotel sign in to enter the separate authenticated hotel application. Public marketing pages do not expose hotel operations.",
    action: {
      label: "Hotel sign in",
      href: "/login",
      description: "Continue to the authenticated customer boundary.",
    },
  },
  guidedDemo: {
    title: "Product education",
    summary:
      "Explore the clearly labeled synthetic journey or request a founder-led product discussion.",
    action: {
      label: "Explore the demo",
      href: "/demo",
      description: "Open the deterministic synthetic demonstration.",
    },
  },
  foundingHotel: {
    title: "Founding Hotel discovery",
    summary:
      "Review candidate fit, disqualifiers, pilotability, and the gates that precede any live activity.",
    action: {
      label: "Review founding-hotel fit",
      href: "/founding-hotels",
      description: "Open the candidate discovery criteria.",
    },
  },
  securityAndPrivacy: {
    title: "Security or privacy question",
    summary:
      "Review the factual control model and public-data boundary before contacting the team with a business question.",
    action: {
      label: "Review security",
      href: "/security",
      description: "Read the required control model and current limitations.",
    },
  },
  manualContact: {
    title: "Manual contact fallback",
    summary:
      "If secure lead submission is disabled, the contact page shows whether a verified manual business-email route is configured. The browser must not retain, queue, or silently retry form data.",
    action: {
      label: "View contact options",
      href: "/contact",
      description: "Open the public business-contact page.",
    },
  },
} as const satisfies Record<string, HelpOption>;

export type HelpSummaryKey = keyof typeof helpSummary;
