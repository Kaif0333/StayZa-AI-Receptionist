# UI/UX Specification

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `55343afa2670a5706d87380d2b9f6d09003d3ffde6f4b09975f4149f21d88706`
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define visual system, themes, components, screens, marketing experience, animations, and accessibility.

---

# 10. VISUAL DESIGN SYSTEM

## 10.1 Design direction

The final design direction is:

> **Premium hospitality warmth + modern AI intelligence + extremely clear operational UX.**

The marketing site may be cinematic. The dashboard must remain calm, fast, and understandable.

Do not build a generic purple AI SaaS template.

## 10.2 Permanent brand colors

```text
StayZa Core Blue    #0A3DFF
StayZa Bright Blue  #007BFF
StayZa Cyan         #00E5FF
StayZa Teal         #00FFC6
StayZa Deep Navy    #081026
```

Supporting warm accent for Sunset mode:

```text
Warm Coral          #FF9B66
Soft Peach          #FFE3D2
```

Warning/accent yellow may derive from the brand board but must be used sparingly.

## 10.3 Official brand gradient

```css
linear-gradient(
  135deg,
  #0A3DFF 0%,
  #007BFF 36%,
  #00E5FF 68%,
  #00FFC6 100%
)
```

Use for:

- Small logo accents
- Voice orb
- Active AI status
- Hero visualization
- Selected indicators
- Connection animation

Do not fill every card with this gradient.

## 10.4 Theme modes

Cloud Light, Warm Horizon Sunset, and Midnight Stay Dark are the three required
semantic themes. Components consume semantic tokens only; public, hotel, and
admin surfaces may not create an unreviewed fourth color system.

### Cloud Light

```text
page                 #F8FAFF
page-secondary       #F1F5FF
surface              #FFFFFF
surface-raised       #F7F9FE
text-primary         #081026
text-secondary       #536178
text-muted           #748198
border               #DCE5F3
border-strong        #C8D5E8
primary              #0A3DFF
primary-hover        #0632D6
surface-blue         #EAF0FF
surface-cyan         #E7FBFF
surface-teal         #E8FFF8
glass                rgba(255,255,255,.72)
```

### Warm Horizon Sunset

```text
page                 #FFF0E6
page-secondary       #F8DED1
surface              #FFFAF6
surface-raised       #FFE8DC
text-primary         #21182C
text-secondary       #66505C
text-muted           #7D626D
border               #E7BEAB
border-strong        #D5A28A
primary              #3246D3
primary-hover        #2435B7
warm-accent          #E56A3A
surface-peach        #FFDCC9
surface-blue         #E8EEFF
surface-aqua         #E5FBF8
glass                rgba(255,250,246,.78)
```

Sunset must read as a distinct warm evening environment at first glance, not
as Cloud Light with a minor tint. Preserve the warm page field and coral
ambient light while retaining accessible blue-violet actions and readable
text contrast.

### Midnight Stay Dark

```text
page                 #07101F
page-secondary       #0A1527
surface              #0E1A2D
surface-raised       #15243A
text-primary         #F7FAFF
text-secondary       #B8C3D3
text-muted           #8796AC
border               #25364F
border-strong        #344963
primary              #5275FF
primary-hover        #6E8BFF
cyan                 #27DDF4
teal                 #27E2B7
surface-blue         #162A58
glass                rgba(14,26,45,.76)
```

Theme selector:

- Sun — Light
- Sunset — Sunset
- Moon — Dark

Requirements:

- Save preference per user.
- Respect system mode on first visit.
- Support optional automatic scheduling.
- No page refresh.
- Preserve contrast throughout transition.
- Use semantic tokens, never hard-coded component colors.

## 10.5 Typography

Primary:

- Manrope for marketing headings, hero text, major metrics.
- Inter for navigation, forms, tables, room cards, operational text.
- Tabular numerals for currency, room numbers, time, occupancy, and metrics.

Fallback:

```css
font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
```

Do not share font files. Use approved web font loading or system fallbacks.

## 10.6 Component foundation

Use:

- Tailwind CSS
- shadcn/ui
- Radix Primitives
- React Aria for complex accessible calendars, collections, and comboboxes
- Lucide icons with StayZa-consistent sizing and stroke rules
- Motion for React
- Native View Transition API where supported
- Rive for small interactive brand/voice animations
- React Three Fiber and Drei for limited 3D marketing scenes
- GSAP ScrollTrigger for a small number of marketing scrollytelling sections
- Recharts for operational charts

Do not install competing libraries for the same component category.

## 10.7 Liquid surfaces

Use controlled Liquid Glass style for:

- Floating navigation
- Theme switcher
- AI status
- Voice call controls
- Side sheets
- Context menus
- Modals
- Mobile bottom navigation

Do not use glass for:

- Large tables
- Every card
- Dense forms
- Entire room grids
- Long text sections

## 10.8 Animation rules

Operational app:

- Hover: 120–160 ms
- Button feedback: 140–180 ms
- Card state: 160–220 ms
- Side panel: 220–280 ms
- Page transition: 240–350 ms
- Theme transition: 300–450 ms

Marketing:

- Reveal: 400–650 ms
- Hero sequence: 600–900 ms
- Slow ambient motion only
- Maximum one major 3D scene per page

Required reduced-motion behavior:

- Replace movement with fades.
- Disable parallax.
- Use static 3D fallback.
- Disable autoplay decorative video.
- Simplify waveform animation.

## 10.9 Accessibility and low digital literacy

Every critical screen must:

- Use icon plus text.
- Use familiar words.
- Use visible labels, not placeholder-only labels.
- Use touch targets at least 44–48 px for main actions.
- Avoid technical terminology.
- Offer undo for reversible actions.
- Explain destructive actions.
- Keep help in a consistent location.
- Meet the **WCAG 2.2 AA** target.
- Support complete keyboard navigation with visible focus and logical order.
- Expose names, roles, states, errors, and updates to a screen reader.
- Not depend on color alone.
- Support longer translated labels.
- Preserve layout at 200% zoom.
- Offer plain-language error correction.

Public discovery, applications, onboarding, core hotel work, and recovery must
also remain usable on low-cost Android devices and under low-bandwidth,
high-latency, interrupted-network conditions. Required behavior includes:

- Server-rendered or static primary content before decorative media.
- Optimized images and deferred 3D/video/audio.
- Static and reduced-motion fallbacks.
- Bounded payloads and no dependency on animation to understand status.
- Preserved form drafts or explicit recovery after interruption.
- Clear loading, empty, denied, degraded, cap-exhausted, and offline/retry
  states.
- No horizontal blocking at 360 px or 200% zoom.

Accessibility evidence includes keyboard, screen reader, 200% zoom, reduced
motion, touch target, long-label, color-independent status, low-cost Android,
and slow-network review. Missing evidence blocks the affected milestone; it is
not an unsupported compliance claim.

## 10.9.1 Brand derivative and activation approval

Official StayZa source assets and approved derivatives are preserved. A required
missing derivative must be recovered, or any vector recreation must receive
**responsible-human visual approval** against the official source before public
use. Approximate tracing, automated vectorization, or a visually similar mark
is not silently accepted.

Onboarding drafts may be guided, assisted, or self-service. Completion displays
configuration status only. A **human-approved activation** state is separate
and must show the exact property, language, provider, inventory arrangement,
evidence currency, owner, cap, and pause/fallback scope. The UI must never turn
a submitted or complete draft into live traffic automatically.

## 10.10 Localization and internationalization

- Store interface copy in translation resources, not directly in components.
- Support English first while preserving layout space for Hindi, Telugu, Marathi, and Malayalam.
- Use locale-aware date, time, number, and currency formatting.
- Use ICU-style pluralization/message formatting or an equivalent tested system.
- Never concatenate translated sentence fragments.
- Native speakers must review production translations.
- Voice language and dashboard language are separate user/property preferences.
- Screens must support longer translated labels without clipping.

Preferred copy:

- “Rooms” instead of “Inventory”
- “Automatic messages” instead of “Automation workflow”
- “Hotel phone connection” instead of “Telephony integration”
- “Send to hotel staff” instead of “Escalation”
- “Payment update not received” instead of “Webhook failed”

---

---

# 11. UI/UX ARCHITECTURE AND SCREEN INVENTORY

## 11.1 Owner navigation

- Overview
- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- Payments
- AI Desk
- Insights
- Team
- Integrations
- Settings
- Billing
- Help

## 11.2 Manager navigation

- Overview
- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- Payments
- AI Desk
- Insights
- Team
- Settings

Billing and organization ownership are hidden unless explicitly granted.

## 11.3 Reception navigation

- Front Desk
- Bookings
- Rooms
- Guests
- Calls
- AI Handoffs
- Help

## 11.4 Owner overview

Must answer immediately:

- How many rooms are available?
- What is happening today?
- How many arrivals?
- How many checkouts?
- Are payments pending?
- Does staff need to handle any AI calls?
- How many bookings did StayZa influence?
- Is the AI healthy?
- How many minutes remain?

Do not show many equal-priority charts.

## 11.5 Front Desk workspace

Primary desktop layout:

- Left navigation
- Top property selector/search/alerts/theme/user
- Main visual room map
- Today timeline
- Active calls and enquiries
- Quick actions
- Right contextual panel

Primary quick actions:

- Create booking
- Check in
- Check out
- Find guest
- Mark cleaning
- Block room
- View AI handoffs

## 11.6 Room map

Views:

- Floor grid
- Calendar
- List
- Occupancy timeline

When the owner enters ten rooms, ten room records and ten visual room cards appear.

Each card shows only:

- Room number
- Room type
- Status
- Guest initials/name where allowed
- Arrival or checkout time
- One alert
- Payment indicator

Selecting a room opens a side panel containing:

- Reservation
- Guest
- Payment
- Stay dates
- Notes
- Call history
- Check-in
- Checkout
- Extend
- Move
- Block
- Maintenance

## 11.7 Mobile navigation

Use a bottom navigation with:

- Home
- Bookings
- Rooms
- Calls
- More

Use a prominent quick action for Create Booking.

## 11.8 Guest booking mobile page

The guest flow must:

- Load quickly on low-cost Android phones.
- Use a single primary action per screen.
- Avoid account creation.
- Use pre-filled data.
- Display final price clearly.
- Show only important policy warnings.
- Support UPI/payment gateway flow.
- Return to confirmation screen.
- Allow staff contact.

---

---

# 12. PUBLIC MARKETING WEBSITE

## 12.1 Hero

The hero must communicate the product within 5–8 seconds.

Recommended headline:

> **Answer Every Call. Capture Every Opportunity.**

Supporting statement:

> StayZa answers hotel calls, checks rooms, handles enquiries, and helps guests complete bookings through WhatsApp.

Primary CTA:

- Book a Demo

Secondary CTA:

- See How It Works

Hero visual:

- Premium hotel image or video.
- StayZa call UI.
- Voice waveform/orb.
- Room recommendation.
- WhatsApp booking card.
- Subtle brand motion.

Do not claim:

- Always perfect
- 100% accurate
- Zero missed calls
- 500+ hotels
- ISO certified
- PCI certified
- Guaranteed revenue improvement

unless verified.

## 12.2 Product story

Use one scrollytelling section:

1. Guest calls.
2. AI understands.
3. Availability is checked.
4. Room is offered.
5. Booking card is sent.
6. Payment is verified.
7. Room dashboard updates.

## 12.3 Interactive demo

Allow a visitor to:

- Choose dates.
- Select guest count.
- See room options.
- Hear a sample call.
- See WhatsApp continuation.
- Switch Light/Sunset/Dark.
- View room state update.

Use synthetic data only and visibly label it **Synthetic demonstration**. A
demo state is visually distinct from configured, approved, supervised, live,
paused, degraded, and blocked states and never implies customer deployment.

## 12.4 Website sections

- Hero
- Trusted workflow, not fake trust logos
- How it works
- Product preview
- Feature bento grid
- Supported hotel types
- Multilingual voice
- Voice-to-WhatsApp
- Visual room management
- Human handoff
- Owner insights
- Security
- Pricing
- Pilot
- FAQ
- Final CTA
- Footer

## 12.5 Performance budget

Targets:

- LCP ≤ 2.5 s at 75th percentile
- INP ≤ 200 ms
- CLS ≤ 0.1
- Static hero content before 3D
- Lazy-load 3D
- Static fallback
- Stop offscreen rendering
- Optimized images
- No scroll-jacking
- No uncontrolled autoplay video

---
