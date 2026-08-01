import Image from "next/image";
import type { CSSProperties } from "react";
import {
  BarChart3,
  BedDouble,
  Bell,
  Bot,
  Building2,
  CalendarCheck2,
  ChevronDown,
  ChevronRight,
  CircleDollarSign,
  ClipboardCheck,
  DoorOpen,
  Headphones,
  LifeBuoy,
  LayoutDashboard,
  MessageCircleMore,
  PhoneCall,
  Search,
  Settings,
  ShieldCheck,
  Sparkles,
  UserRoundCheck,
  Users,
  Wrench,
} from "lucide-react";
import { appIcon } from "@stayza/brand";

const roomStates = [
  { room: "101", type: "Deluxe", status: "available", label: "Available" },
  {
    room: "102",
    type: "Deluxe",
    status: "occupied",
    label: "Occupied · Sample guest",
  },
  { room: "103", type: "Suite", status: "available", label: "Available" },
  { room: "104", type: "Deluxe", status: "cleaning", label: "Cleaning" },
  { room: "105", type: "Premium", status: "maintenance", label: "Maintenance" },
  { room: "106", type: "Deluxe", status: "available", label: "Available" },
  {
    room: "107",
    type: "Suite",
    status: "occupied",
    label: "Occupied · Sample guest",
  },
  { room: "108", type: "Premium", status: "available", label: "Available" },
  { room: "109", type: "Deluxe", status: "booked", label: "Booked" },
  { room: "110", type: "Suite", status: "available", label: "Available" },
] as const;

const callSimulations = [
  {
    time: "11:24",
    guest: "Sample guest 01",
    phone: "+91 ••••• 43210",
    duration: "02:34",
    outcome: "Draft booking summary",
    tone: "success" as const,
  },
  {
    time: "10:41",
    guest: "Sample guest 02",
    phone: "+91 ••••• 45679",
    duration: "01:58",
    outcome: "WhatsApp consent asked",
    tone: "success" as const,
  },
  {
    time: "09:32",
    guest: "Sample guest 03",
    phone: "+91 ••••• 76554",
    duration: "03:12",
    outcome: "Human handoff",
    tone: "warning" as const,
  },
  {
    time: "09:10",
    guest: "Sample guest 04",
    phone: "+91 ••••• 22334",
    duration: "01:12",
    outcome: "Policy enquiry",
    tone: "info" as const,
  },
] as const;

const operationMetrics = [
  {
    label: "Today's bookings",
    value: "8",
    context: "Synthetic scenario",
    trend: [25, 40, 35, 60, 55, 75, 100],
    trendDirection: "+25%",
    trendLabel:
      "Synthetic seven-point bookings trend, generally rising to eight",
  },
  {
    label: "Check-ins",
    value: "5",
    context: "Synthetic scenario",
    trend: [20, 35, 55, 50, 70, 85, 90],
    trendDirection: "+18%",
    trendLabel:
      "Synthetic seven-point check-in trend, generally rising to five",
  },
  {
    label: "Occupancy",
    value: "20%",
    context: "Current synthetic state",
    trend: [75, 65, 70, 60, 50, 40, 20],
    trendDirection: "−12%",
    trendLabel:
      "Synthetic seven-point occupancy trend, declining to twenty percent",
  },
  {
    label: "Revenue today",
    value: "₹24,650",
    context: "Synthetic scenario",
    trend: [20, 30, 38, 52, 66, 78, 95],
    trendDirection: "+15%",
    trendLabel:
      "Synthetic seven-point revenue trend, generally rising to twenty-four thousand six hundred and fifty rupees",
  },
] as const;

export function ProductConsolePreview() {
  return (
    <section
      aria-label="Synthetic StayZa hotel operations dashboard preview"
      className="marketing-product-console"
      data-motion="console"
      data-motion-loop
      data-spatial-scroll="product-console"
      data-visual="verified-workspace"
    >
      <header className="marketing-product-console__header">
        <div className="marketing-product-console__brand">
          <Image
            alt=""
            className="marketing-product-console__brand-icon"
            height={30}
            src={appIcon}
            width={30}
          />
          <strong>StayZa</strong>
        </div>

        <div
          aria-label="Selected synthetic property"
          className="marketing-product-console__property"
          role="group"
        >
          <Building2 aria-hidden="true" size={15} />
          <span>Ocean View Resort</span>
          <ChevronDown aria-hidden="true" size={14} />
        </div>

        <div
          aria-hidden="true"
          className="marketing-product-console__header-actions"
        >
          <span className="marketing-product-console__header-icon">
            <Search aria-hidden="true" size={16} />
          </span>
          <span className="marketing-product-console__header-icon">
            <Bell aria-hidden="true" size={16} />
          </span>
          <span
            className="marketing-product-console__avatar"
            aria-hidden="true"
          >
            <Users size={15} />
          </span>
        </div>
      </header>

      <div className="marketing-product-console__disclosure" role="note">
        <Sparkles aria-hidden="true" size={14} />
        <span>
          Synthetic product preview · sample data only · no live hotel,
          microphone, payment, or provider connection
        </span>
      </div>

      <div className="marketing-product-console__body">
        <aside
          aria-label="Dashboard navigation preview"
          className="marketing-product-console__sidebar"
        >
          <div aria-label="Synthetic hotel workspace preview" role="group">
            <ul className="marketing-product-console__nav-list">
              <li>
                <span data-active="true">
                  <LayoutDashboard aria-hidden="true" size={16} />
                  Dashboard
                </span>
              </li>
              <li>
                <span>
                  <BedDouble aria-hidden="true" size={16} />
                  Rooms
                </span>
              </li>
              <li>
                <span>
                  <CalendarCheck2 aria-hidden="true" size={16} />
                  Bookings
                </span>
              </li>
              <li>
                <span>
                  <PhoneCall aria-hidden="true" size={16} />
                  AI voice calls
                </span>
              </li>
              <li>
                <span>
                  <Users aria-hidden="true" size={16} />
                  Guests
                </span>
              </li>
              <li>
                <span>
                  <CircleDollarSign aria-hidden="true" size={16} />
                  Payments
                </span>
              </li>
              <li>
                <span>
                  <ClipboardCheck aria-hidden="true" size={16} />
                  Housekeeping
                </span>
              </li>
              <li>
                <span>
                  <UserRoundCheck aria-hidden="true" size={16} />
                  Staff
                </span>
              </li>
              <li>
                <span>
                  <BarChart3 aria-hidden="true" size={16} />
                  Reports
                </span>
              </li>
              <li>
                <span>
                  <MessageCircleMore aria-hidden="true" size={16} />
                  Integrations
                </span>
              </li>
              <li>
                <span>
                  <Settings aria-hidden="true" size={16} />
                  Settings
                </span>
              </li>
            </ul>
          </div>

          <div
            aria-label="Synthetic AI agent status"
            className="marketing-product-console__agent"
            role="group"
          >
            <div className="marketing-product-console__agent-heading">
              <span>
                <Bot aria-hidden="true" size={18} />
              </span>
              <span>
                <strong>AI agent</strong>
                <small data-tone="neutral">Synthetic preview</small>
              </span>
            </div>
            <div
              aria-hidden="true"
              className="marketing-product-console__agent-portrait"
            >
              <Image
                alt=""
                fill
                sizes="80px"
                src="/images/marketing/stayza-assistant-listening-v1-320.webp"
              />
            </div>
            <Image
              alt=""
              className="marketing-product-console__agent-wave"
              height={160}
              sizes="83px"
              src="/images/marketing/stayza-voice-waveform-v1.webp"
              width={512}
            />
            <strong>Listening simulation</strong>
            <small>No microphone or provider connected</small>
          </div>

          <div className="marketing-product-console__sidebar-help">
            <span>
              <LifeBuoy aria-hidden="true" size={15} />
              Help centre
              <span className="marketing-visually-hidden">
                {" "}
                — static preview only; this link is unavailable
              </span>
            </span>
            <span>
              <Headphones aria-hidden="true" size={15} />
              Contact support
              <span className="marketing-visually-hidden">
                {" "}
                — static preview only; this link is unavailable
              </span>
            </span>
          </div>
        </aside>

        <div className="marketing-product-console__main">
          <div className="marketing-product-console__title-row">
            <div>
              <span className="marketing-product-console__eyebrow">
                Synthetic operations workspace
              </span>
              <h3>Rooms Overview</h3>
              <p>Floor-level status for a fictional demonstration property.</p>
            </div>
            <span className="marketing-product-console__manage">
              Manage rooms
              <span className="marketing-visually-hidden">
                {" "}
                — static preview only; this action is unavailable
              </span>
            </span>
          </div>

          <div className="marketing-stat-grid">
            <div className="marketing-stat-card" data-tone="neutral">
              <span className="marketing-stat-card__icon">
                <BedDouble aria-hidden="true" size={16} />
              </span>
              <span>
                <strong>10</strong>
                <small>Total rooms</small>
              </span>
            </div>
            <div className="marketing-stat-card" data-tone="success">
              <span className="marketing-stat-card__icon">
                <DoorOpen aria-hidden="true" size={16} />
              </span>
              <span>
                <strong>5</strong>
                <small>Available</small>
              </span>
            </div>
            <div className="marketing-stat-card" data-tone="danger">
              <span className="marketing-stat-card__icon">
                <Users aria-hidden="true" size={16} />
              </span>
              <span>
                <strong>2</strong>
                <small>Occupied</small>
              </span>
            </div>
            <div className="marketing-stat-card" data-tone="info">
              <span className="marketing-stat-card__icon">
                <Sparkles aria-hidden="true" size={16} />
              </span>
              <span>
                <strong>1</strong>
                <small>Cleaning</small>
              </span>
            </div>
            <div className="marketing-stat-card" data-tone="warning">
              <span className="marketing-stat-card__icon">
                <Wrench aria-hidden="true" size={16} />
              </span>
              <span>
                <strong>1</strong>
                <small>Maintenance</small>
              </span>
            </div>
          </div>

          <div className="marketing-product-console__room-toolbar">
            <div
              aria-label="Floor selector preview showing Floor 1"
              className="marketing-product-console__floor"
              role="group"
            >
              <span>Floor 1</span>
              <ChevronDown aria-hidden="true" size={13} />
            </div>
            <small>
              5 available · 2 occupied · 1 cleaning · 1 maintenance · 1 booked
            </small>
          </div>

          <div
            aria-label="Synthetic room status grid"
            className="marketing-room-grid"
            role="list"
          >
            {roomStates.map((room) => (
              <div
                className="marketing-room-card"
                data-status={room.status}
                key={room.room}
                role="listitem"
              >
                <strong>{room.room}</strong>
                <small>{room.type}</small>
                <span>{room.label}</span>
              </div>
            ))}
          </div>

          <div className="marketing-operations-grid">
            {operationMetrics.map((metric) => (
              <div className="marketing-operations-card" key={metric.label}>
                <span>{metric.label}</span>
                <div className="marketing-operations-card__metric-row">
                  <strong>{metric.value}</strong>
                  <div className="marketing-operations-card__trend">
                    <small className="marketing-operations-card__delta">
                      {metric.trendDirection}
                    </small>
                    <span
                      aria-label={`${metric.trendLabel}. Illustrative data only.`}
                      className="marketing-operations-card__bars"
                      role="img"
                    >
                      {metric.trend.map((value, index) => (
                        <span
                          aria-hidden="true"
                          key={`${metric.label}-${index}`}
                          style={
                            {
                              "--bar-height": `${value}%`,
                            } as CSSProperties
                          }
                        />
                      ))}
                    </span>
                  </div>
                </div>
                <small>{metric.context}</small>
              </div>
            ))}
          </div>

          <section
            aria-labelledby="recent-call-simulations-title"
            className="marketing-console-list"
          >
            <div className="marketing-console-list__heading">
              <div>
                <h4 id="recent-call-simulations-title">
                  Recent AI voice call simulations
                </h4>
                <p>
                  Sample events only — no calls or provider actions occurred.
                </p>
              </div>
              <span>
                View all
                <span className="marketing-visually-hidden">
                  {" "}
                  — static preview only; this action is unavailable
                </span>
              </span>
            </div>

            <p className="marketing-console-list__scroll-hint">
              Swipe sideways to review each outcome
              <ChevronRight aria-hidden="true" size={14} strokeWidth={2} />
            </p>

            <div
              aria-label="Scrollable synthetic call simulation table"
              className="marketing-console-list__table-wrap"
              role="region"
              tabIndex={0}
            >
              <table>
                <caption className="marketing-visually-hidden">
                  Synthetic recent AI voice call scenarios for the fictional
                  Ocean View Resort property
                </caption>
                <thead>
                  <tr>
                    <th scope="col">Time</th>
                    <th scope="col">Guest</th>
                    <th scope="col">Phone</th>
                    <th scope="col">Duration</th>
                    <th scope="col">Outcome</th>
                  </tr>
                </thead>
                <tbody>
                  {callSimulations.map((call) => (
                    <tr key={`${call.time}-${call.guest}`}>
                      <td>{call.time}</td>
                      <td>{call.guest}</td>
                      <td>{call.phone}</td>
                      <td>{call.duration}</td>
                      <td>
                        <span
                          className="marketing-status-badge"
                          data-tone={call.tone}
                        >
                          {call.outcome}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <div className="marketing-product-console__safety-note">
            <ShieldCheck aria-hidden="true" size={15} />
            <span>
              Availability, rates, policies, payments, and booking states shown
              here are fictional and cannot trigger a real action.
            </span>
          </div>
        </div>
      </div>
    </section>
  );
}
