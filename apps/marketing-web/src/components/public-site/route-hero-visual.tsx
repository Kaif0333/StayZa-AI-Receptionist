import type { LucideIcon } from "lucide-react";
import {
  BadgeCheck,
  BedDouble,
  BookOpenText,
  Building2,
  CalendarCheck2,
  Check,
  ChevronRight,
  CircleHelp,
  ClipboardCheck,
  FileCheck2,
  FileText,
  Headphones,
  IndianRupee,
  KeyRound,
  LifeBuoy,
  LockKeyhole,
  Mail,
  MessageCircleMore,
  Route,
  Send,
  ShieldCheck,
  Sparkles,
  UserRoundCheck,
  UsersRound,
} from "lucide-react";

export type RouteHeroVisualVariant =
  | "product"
  | "features"
  | "solutions"
  | "workflow"
  | "pricing"
  | "demo"
  | "company"
  | "founding-hotels"
  | "pilot"
  | "security"
  | "privacy"
  | "terms"
  | "resources"
  | "faq"
  | "help"
  | "contact"
  | "get-started"
  | "generic";

type SceneLayout =
  "workspace" | "conversation" | "steps" | "tiles" | "documents" | "support";

interface SceneItem {
  Icon: LucideIcon;
  label: string;
  value: string;
  tone: "primary" | "info" | "safe" | "warm";
}

interface SceneDefinition {
  Icon: LucideIcon;
  accessibleLabel: string;
  kicker: string;
  layout: SceneLayout;
  status: "Synthetic preview" | "Verified source" | "Human control";
  title: string;
  items: readonly SceneItem[];
}

const sceneDefinitions: Record<RouteHeroVisualVariant, SceneDefinition> = {
  product: {
    Icon: BedDouble,
    accessibleLabel:
      "Synthetic front desk workspace showing an enquiry moving through clarification, a verified source, and staff review.",
    kicker: "Front desk workspace",
    layout: "workspace",
    status: "Verified source",
    title: "Enquiry workspace",
    items: [
      {
        Icon: MessageCircleMore,
        label: "Enquiry",
        value: "Captured",
        tone: "primary",
      },
      {
        Icon: CalendarCheck2,
        label: "Dates",
        value: "Clarify",
        tone: "warm",
      },
      {
        Icon: UserRoundCheck,
        label: "Decision",
        value: "Staff review",
        tone: "safe",
      },
    ],
  },
  features: {
    Icon: Sparkles,
    accessibleLabel:
      "Synthetic capability map separating communication, verified information, and human control.",
    kicker: "Capability map",
    layout: "tiles",
    status: "Human control",
    title: "Bounded assistance",
    items: [
      {
        Icon: Headphones,
        label: "Communicate",
        value: "Guest context",
        tone: "primary",
      },
      {
        Icon: BadgeCheck,
        label: "Verify",
        value: "Approved source",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "Recover",
        value: "Human handoff",
        tone: "safe",
      },
    ],
  },
  solutions: {
    Icon: Building2,
    accessibleLabel:
      "Synthetic property-fit view showing a mapped workflow, verified source, and hotel team control.",
    kicker: "Property fit",
    layout: "workspace",
    status: "Human control",
    title: "Hotel-specific setup",
    items: [
      {
        Icon: Building2,
        label: "Property",
        value: "Profile mapped",
        tone: "primary",
      },
      {
        Icon: Route,
        label: "Workflow",
        value: "Review path",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "Authority",
        value: "Hotel team",
        tone: "safe",
      },
    ],
  },
  workflow: {
    Icon: Route,
    accessibleLabel:
      "Synthetic workflow moving from enquiry to clarification, verified information, and human review.",
    kicker: "Authority-aware workflow",
    layout: "steps",
    status: "Verified source",
    title: "Ask, clarify, verify",
    items: [
      {
        Icon: MessageCircleMore,
        label: "01",
        value: "Understand",
        tone: "primary",
      },
      {
        Icon: CalendarCheck2,
        label: "02",
        value: "Clarify",
        tone: "warm",
      },
      {
        Icon: BadgeCheck,
        label: "03",
        value: "Verify",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "04",
        value: "Review",
        tone: "safe",
      },
    ],
  },
  pricing: {
    Icon: IndianRupee,
    accessibleLabel:
      "Synthetic pilot-scope view showing discussed scope, modelled usage, and human approval with no checkout.",
    kicker: "Pilot scope",
    layout: "tiles",
    status: "Human control",
    title: "Scope before spend",
    items: [
      {
        Icon: ClipboardCheck,
        label: "Scope",
        value: "Discuss first",
        tone: "primary",
      },
      {
        Icon: IndianRupee,
        label: "Usage",
        value: "Model only",
        tone: "warm",
      },
      {
        Icon: UserRoundCheck,
        label: "Approval",
        value: "Human decision",
        tone: "safe",
      },
    ],
  },
  demo: {
    Icon: MessageCircleMore,
    accessibleLabel:
      "Synthetic guest conversation in which StayZa asks for exact dates before consulting a verified source.",
    kicker: "Fictional guest journey",
    layout: "conversation",
    status: "Synthetic preview",
    title: "Clarify before checking",
    items: [
      {
        Icon: MessageCircleMore,
        label: "Guest",
        value: "A room for two, next weekend.",
        tone: "info",
      },
      {
        Icon: Sparkles,
        label: "StayZa",
        value: "Which exact check-in and check-out dates?",
        tone: "primary",
      },
      {
        Icon: BadgeCheck,
        label: "Next",
        value: "Use a verified source",
        tone: "safe",
      },
    ],
  },
  company: {
    Icon: UsersRound,
    accessibleLabel:
      "Synthetic company principles view showing hotel listening, bounded product decisions, and evidence-led progress.",
    kicker: "How StayZa builds",
    layout: "documents",
    status: "Human control",
    title: "Listen, bound, prove",
    items: [
      {
        Icon: Building2,
        label: "Listen",
        value: "Hotel workflow",
        tone: "primary",
      },
      {
        Icon: ShieldCheck,
        label: "Bound",
        value: "Clear authority",
        tone: "info",
      },
      {
        Icon: BadgeCheck,
        label: "Prove",
        value: "Evidence first",
        tone: "safe",
      },
    ],
  },
  "founding-hotels": {
    Icon: Building2,
    accessibleLabel:
      "Synthetic founding-hotel fit checklist covering workflow mapping, a participating decision maker, and human fallback.",
    kicker: "Founding-hotel fit",
    layout: "documents",
    status: "Human control",
    title: "A deliberate fit check",
    items: [
      {
        Icon: Building2,
        label: "Property",
        value: "Workflow mapped",
        tone: "primary",
      },
      {
        Icon: UsersRound,
        label: "Team",
        value: "Decision maker",
        tone: "info",
      },
      {
        Icon: LifeBuoy,
        label: "Fallback",
        value: "Human ready",
        tone: "safe",
      },
    ],
  },
  pilot: {
    Icon: ClipboardCheck,
    accessibleLabel:
      "Synthetic pilot gates showing discovery, rehearsal with fictional data, and human approval.",
    kicker: "Pilot gates",
    layout: "steps",
    status: "Human control",
    title: "Evidence before expansion",
    items: [
      {
        Icon: BookOpenText,
        label: "01",
        value: "Discovery",
        tone: "primary",
      },
      {
        Icon: Sparkles,
        label: "02",
        value: "Synthetic rehearsal",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "03",
        value: "Human approval",
        tone: "safe",
      },
    ],
  },
  security: {
    Icon: ShieldCheck,
    accessibleLabel:
      "Synthetic authority boundary separating AI communication, verified systems, and human control.",
    kicker: "Authority boundary",
    layout: "tiles",
    status: "Verified source",
    title: "Control stays explicit",
    items: [
      {
        Icon: Headphones,
        label: "AI",
        value: "Communicates",
        tone: "primary",
      },
      {
        Icon: ShieldCheck,
        label: "System",
        value: "Verifies",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "Staff",
        value: "Controls",
        tone: "safe",
      },
    ],
  },
  privacy: {
    Icon: LockKeyhole,
    accessibleLabel:
      "Synthetic privacy review showing defined purpose, checked access, and human-controlled review.",
    kicker: "Data boundary",
    layout: "documents",
    status: "Human control",
    title: "Purpose before access",
    items: [
      {
        Icon: FileCheck2,
        label: "Purpose",
        value: "Defined",
        tone: "primary",
      },
      {
        Icon: KeyRound,
        label: "Access",
        value: "Checked",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "Review",
        value: "Human controlled",
        tone: "safe",
      },
    ],
  },
  terms: {
    Icon: FileText,
    accessibleLabel:
      "Synthetic terms summary separating a draft scope, explicit boundaries, and human acceptance.",
    kicker: "Clear terms",
    layout: "documents",
    status: "Human control",
    title: "Boundaries in writing",
    items: [
      {
        Icon: FileText,
        label: "Scope",
        value: "Written",
        tone: "primary",
      },
      {
        Icon: ShieldCheck,
        label: "Boundary",
        value: "Explicit",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "Acceptance",
        value: "Human decision",
        tone: "safe",
      },
    ],
  },
  resources: {
    Icon: BookOpenText,
    accessibleLabel:
      "Synthetic resource library grouping product guidance, workflow notes, and control information.",
    kicker: "Resource library",
    layout: "documents",
    status: "Synthetic preview",
    title: "Explore by question",
    items: [
      {
        Icon: BookOpenText,
        label: "Product",
        value: "How it works",
        tone: "primary",
      },
      {
        Icon: Route,
        label: "Workflow",
        value: "Decision path",
        tone: "info",
      },
      {
        Icon: ShieldCheck,
        label: "Controls",
        value: "Authority model",
        tone: "safe",
      },
    ],
  },
  faq: {
    Icon: CircleHelp,
    accessibleLabel:
      "Synthetic frequently asked questions view with product, pilot, and human-control topics.",
    kicker: "Common questions",
    layout: "support",
    status: "Synthetic preview",
    title: "Answers with boundaries",
    items: [
      {
        Icon: CircleHelp,
        label: "Product",
        value: "What is being built?",
        tone: "primary",
      },
      {
        Icon: ClipboardCheck,
        label: "Pilot",
        value: "How is fit reviewed?",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "Control",
        value: "When do staff step in?",
        tone: "safe",
      },
    ],
  },
  help: {
    Icon: LifeBuoy,
    accessibleLabel:
      "Synthetic help path that gathers context, routes a question, and keeps a human response available.",
    kicker: "Help path",
    layout: "support",
    status: "Human control",
    title: "Route the right context",
    items: [
      {
        Icon: CircleHelp,
        label: "Question",
        value: "Add context",
        tone: "primary",
      },
      {
        Icon: Route,
        label: "Route",
        value: "Choose a path",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "Response",
        value: "Human available",
        tone: "safe",
      },
    ],
  },
  contact: {
    Icon: Mail,
    accessibleLabel:
      "Synthetic contact path collecting property context before a human discovery conversation.",
    kicker: "Property discovery",
    layout: "conversation",
    status: "Human control",
    title: "Start with useful context",
    items: [
      {
        Icon: Building2,
        label: "Property",
        value: "Add operating context",
        tone: "primary",
      },
      {
        Icon: Mail,
        label: "Contact",
        value: "Choose a reply path",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "Next",
        value: "Human discovery",
        tone: "safe",
      },
    ],
  },
  "get-started": {
    Icon: Send,
    accessibleLabel:
      "Synthetic readiness checklist covering property context, workflow priorities, and human ownership.",
    kicker: "Readiness checklist",
    layout: "steps",
    status: "Human control",
    title: "Prepare for discovery",
    items: [
      {
        Icon: Building2,
        label: "01",
        value: "Property context",
        tone: "primary",
      },
      {
        Icon: Route,
        label: "02",
        value: "Workflow priority",
        tone: "info",
      },
      {
        Icon: UserRoundCheck,
        label: "03",
        value: "Human owner",
        tone: "safe",
      },
    ],
  },
  generic: {
    Icon: Sparkles,
    accessibleLabel:
      "Synthetic StayZa interface showing communication, a verified source, and human control.",
    kicker: "StayZa product preview",
    layout: "tiles",
    status: "Synthetic preview",
    title: "Helpful, bounded, clear",
    items: [
      {
        Icon: Headphones,
        label: "Communicate",
        value: "Guest context",
        tone: "primary",
      },
      {
        Icon: BadgeCheck,
        label: "Verify",
        value: "Approved source",
        tone: "info",
      },
      {
        Icon: UsersRound,
        label: "Control",
        value: "Hotel team",
        tone: "safe",
      },
    ],
  },
};

const exactRouteVariants: Readonly<
  Record<string, Exclude<RouteHeroVisualVariant, "solutions" | "generic">>
> = {
  "/contact": "contact",
  "/company": "company",
  "/demo": "demo",
  "/faq": "faq",
  "/features": "features",
  "/founding-hotels": "founding-hotels",
  "/get-started": "get-started",
  "/help": "help",
  "/how-it-works": "workflow",
  "/pilot": "pilot",
  "/pricing": "pricing",
  "/privacy": "privacy",
  "/product": "product",
  "/resources": "resources",
  "/security": "security",
  "/terms": "terms",
};

export function resolveRouteHeroVisualVariant(
  pathname: string | null | undefined,
): RouteHeroVisualVariant {
  if (!pathname) {
    return "generic";
  }

  const normalizedPath =
    pathname.length > 1 ? pathname.replace(/\/+$/, "") : pathname;

  if (
    normalizedPath === "/solutions" ||
    normalizedPath.startsWith("/solutions/")
  ) {
    return "solutions";
  }

  return exactRouteVariants[normalizedPath] ?? "generic";
}

interface RouteHeroVisualProps {
  decorative?: boolean;
  variant?: RouteHeroVisualVariant;
}

function SceneItemCard({ item, index }: { item: SceneItem; index: number }) {
  const { Icon, label, tone, value } = item;

  return (
    <div
      className="marketing-route-visual__item"
      data-index={index + 1}
      data-tone={tone}
    >
      <span className="marketing-route-visual__item-icon">
        <Icon aria-hidden="true" size={17} strokeWidth={1.9} />
      </span>
      <span className="marketing-route-visual__item-copy">
        <small>{label}</small>
        <strong>{value}</strong>
      </span>
      <Check
        aria-hidden="true"
        className="marketing-route-visual__item-check"
        size={14}
      />
    </div>
  );
}

function WorkspaceScene({ scene }: { scene: SceneDefinition }) {
  return (
    <div className="marketing-route-visual__workspace">
      <div
        aria-hidden="true"
        className="marketing-route-visual__workspace-rail"
      >
        <scene.Icon size={18} strokeWidth={1.9} />
        {scene.items.map(({ Icon, label }) => (
          <span key={label}>
            <Icon size={15} strokeWidth={1.8} />
          </span>
        ))}
      </div>
      <div className="marketing-route-visual__workspace-main">
        <div className="marketing-route-visual__workspace-heading">
          <span>{scene.title}</span>
          <BadgeCheck aria-hidden="true" size={16} />
        </div>
        <div className="marketing-route-visual__workspace-grid">
          {scene.items.map((item, index) => (
            <SceneItemCard index={index} item={item} key={item.label} />
          ))}
        </div>
      </div>
    </div>
  );
}

function ConversationScene({ scene }: { scene: SceneDefinition }) {
  return (
    <div className="marketing-route-visual__conversation">
      {scene.items.map(({ Icon, label, tone, value }, index) => (
        <div
          className="marketing-route-visual__message"
          data-side={index % 2 === 0 ? "start" : "end"}
          data-tone={tone}
          key={label}
        >
          <span className="marketing-route-visual__message-icon">
            <Icon aria-hidden="true" size={15} strokeWidth={1.9} />
          </span>
          <span className="marketing-route-visual__message-copy">
            <small>{label}</small>
            <strong>{value}</strong>
          </span>
        </div>
      ))}
    </div>
  );
}

function StepsScene({ scene }: { scene: SceneDefinition }) {
  return (
    <ol className="marketing-route-visual__steps">
      {scene.items.map(({ Icon, label, tone, value }, index) => (
        <li
          className="marketing-route-visual__step"
          data-tone={tone}
          key={`${label}-${value}`}
        >
          <span className="marketing-route-visual__step-icon">
            <Icon aria-hidden="true" size={17} strokeWidth={1.9} />
          </span>
          <span className="marketing-route-visual__step-copy">
            <small>{label}</small>
            <strong>{value}</strong>
          </span>
          {index < scene.items.length - 1 ? (
            <ChevronRight
              aria-hidden="true"
              className="marketing-route-visual__step-arrow"
              size={15}
            />
          ) : null}
        </li>
      ))}
    </ol>
  );
}

function TilesScene({ scene }: { scene: SceneDefinition }) {
  return (
    <div className="marketing-route-visual__tiles">
      {scene.items.map((item, index) => (
        <SceneItemCard index={index} item={item} key={item.label} />
      ))}
    </div>
  );
}

function DocumentsScene({ scene }: { scene: SceneDefinition }) {
  return (
    <div className="marketing-route-visual__documents">
      {scene.items.map(({ Icon, label, tone, value }, index) => (
        <div
          className="marketing-route-visual__document"
          data-tone={tone}
          key={label}
        >
          <span className="marketing-route-visual__document-index">
            {String(index + 1).padStart(2, "0")}
          </span>
          <span className="marketing-route-visual__document-icon">
            <Icon aria-hidden="true" size={17} strokeWidth={1.9} />
          </span>
          <span className="marketing-route-visual__document-copy">
            <small>{label}</small>
            <strong>{value}</strong>
          </span>
          <FileCheck2
            aria-hidden="true"
            className="marketing-route-visual__document-check"
            size={16}
          />
        </div>
      ))}
    </div>
  );
}

function SupportScene({ scene }: { scene: SceneDefinition }) {
  return (
    <div className="marketing-route-visual__support">
      <div className="marketing-route-visual__support-orbit">
        <scene.Icon aria-hidden="true" size={24} strokeWidth={1.8} />
        <span aria-hidden="true" />
        <span aria-hidden="true" />
      </div>
      <div className="marketing-route-visual__support-list">
        {scene.items.map((item, index) => (
          <SceneItemCard index={index} item={item} key={item.label} />
        ))}
      </div>
    </div>
  );
}

function SceneCanvas({ scene }: { scene: SceneDefinition }) {
  switch (scene.layout) {
    case "workspace":
      return <WorkspaceScene scene={scene} />;
    case "conversation":
      return <ConversationScene scene={scene} />;
    case "steps":
      return <StepsScene scene={scene} />;
    case "documents":
      return <DocumentsScene scene={scene} />;
    case "support":
      return <SupportScene scene={scene} />;
    case "tiles":
    default:
      return <TilesScene scene={scene} />;
  }
}

export function RouteHeroVisual({
  decorative = false,
  variant: explicitVariant,
}: RouteHeroVisualProps) {
  const variant = explicitVariant ?? "generic";
  const scene = sceneDefinitions[variant];

  return (
    <figure
      aria-hidden={decorative || undefined}
      aria-label={
        decorative
          ? undefined
          : `${scene.accessibleLabel}. Synthetic interface with no live hotel, guest, inventory, payment, or booking data.`
      }
      className="marketing-route-visual"
      data-layout={scene.layout}
      data-motion="route-visual"
      data-variant={variant}
    >
      <div
        aria-hidden="true"
        className="marketing-route-visual__ambient"
        data-motion-loop
      >
        <span />
        <span />
        <span />
      </div>
      <div aria-hidden="true" className="marketing-route-visual__topbar">
        <span className="marketing-route-visual__brand">
          <scene.Icon aria-hidden="true" size={16} strokeWidth={2} />
          <strong>StayZa</strong>
          <small>{scene.kicker}</small>
        </span>
        <span className="marketing-route-visual__status">
          <i aria-hidden="true" />
          {scene.status}
        </span>
      </div>
      <div aria-hidden="true" className="marketing-route-visual__canvas">
        <div className="marketing-route-visual__canvas-heading">
          <small>{scene.kicker}</small>
          <strong>{scene.title}</strong>
        </div>
        <SceneCanvas scene={scene} />
      </div>
      <figcaption className="marketing-route-visual__caption">
        <span className="marketing-visually-hidden">
          {scene.accessibleLabel}.{" "}
        </span>
        <ShieldCheck aria-hidden="true" size={14} strokeWidth={1.9} />
        Synthetic interface · no live hotel, guest, inventory, payment, or
        booking data
      </figcaption>
    </figure>
  );
}
