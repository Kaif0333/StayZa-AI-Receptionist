import {
  BedDouble,
  Building2,
  LayoutDashboard,
  MessageCircleMore,
  PhoneCall,
  ShieldCheck,
  Users,
} from "lucide-react";

const roomStates = [
  { room: "101", type: "Deluxe", status: "available" as const },
  { room: "102", type: "Deluxe", status: "occupied" as const },
  { room: "103", type: "Suite", status: "available" as const },
  { room: "104", type: "Deluxe", status: "held" as const },
  { room: "105", type: "Premium", status: "occupied" as const },
  { room: "106", type: "Deluxe", status: "available" as const },
  { room: "107", type: "Suite", status: "occupied" as const },
  { room: "108", type: "Premium", status: "available" as const },
  { room: "109", type: "Deluxe", status: "available" as const },
  { room: "110", type: "Suite", status: "available" as const },
];

const enquiries = [
  {
    guest: "Guest 01",
    detail: "Room enquiry · number ending 3210",
    nextStep: "Quote prepared",
    tone: "success",
  },
  {
    guest: "Guest 02",
    detail: "Policy question · number ending 5679",
    nextStep: "Staff handoff",
    tone: "warning",
  },
  {
    guest: "Guest 03",
    detail: "Booking continuation · number ending 6554",
    nextStep: "Consent requested",
    tone: "success",
  },
] as const;

export function ProductConsolePreview() {
  return (
    <div className="marketing-product-console">
      <div className="marketing-product-console__header">
        <div className="marketing-product-console__hotel">
          <span>
            <Building2 aria-hidden="true" size={20} />
          </span>
          <span>
            <strong>Ocean View Resort</strong>
            <small>Synthetic demonstration property</small>
          </span>
        </div>
        <span className="marketing-status-badge">No live hotel data</span>
      </div>

      <div className="marketing-product-console__body">
        <aside
          aria-label="Synthetic product navigation preview"
          className="marketing-product-console__sidebar"
        >
          <span data-active="true">
            <LayoutDashboard aria-hidden="true" size={17} />
            Overview
          </span>
          <span>
            <BedDouble aria-hidden="true" size={17} />
            Rooms
          </span>
          <span>
            <PhoneCall aria-hidden="true" size={17} />
            Enquiries
          </span>
          <span>
            <MessageCircleMore aria-hidden="true" size={17} />
            Continuations
          </span>
          <span>
            <Users aria-hidden="true" size={17} />
            Team
          </span>
          <span>
            <ShieldCheck aria-hidden="true" size={17} />
            Audit
          </span>
        </aside>

        <div className="marketing-product-console__main">
          <h3>Front desk overview</h3>
          <div className="marketing-stat-grid">
            <div className="marketing-stat-card">
              <span>Sample rooms</span>
              <strong>10</strong>
            </div>
            <div className="marketing-stat-card">
              <span>Available</span>
              <strong>6</strong>
            </div>
            <div className="marketing-stat-card">
              <span>Temporary hold</span>
              <strong>1</strong>
            </div>
            <div className="marketing-stat-card">
              <span>Occupied</span>
              <strong>3</strong>
            </div>
          </div>

          <div
            className="marketing-room-grid"
            aria-label="Synthetic room states"
          >
            {roomStates.map((room) => (
              <div
                className="marketing-room-card"
                data-status={room.status}
                key={room.room}
              >
                <strong>{room.room}</strong>
                <small>
                  {room.type} · {room.status}
                </small>
              </div>
            ))}
          </div>

          <div
            className="marketing-console-list"
            aria-label="Synthetic enquiries"
          >
            {enquiries.map((enquiry) => (
              <div className="marketing-console-list__row" key={enquiry.guest}>
                <span>
                  <strong>{enquiry.guest}</strong>
                  <small>{enquiry.detail}</small>
                </span>
                <span>
                  <strong>Demonstration path</strong>
                  <small>No provider action occurred</small>
                </span>
                <span
                  className="marketing-status-badge"
                  data-tone={enquiry.tone}
                >
                  {enquiry.nextStep}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
