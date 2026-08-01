const conversationSignals = [
  "Clarify",
  "Verify",
  "Confirm",
  "Continue",
  "Hand off",
] as const;

export function SignalMarquee() {
  return (
    <section
      aria-labelledby="home-signal-rail-label"
      className="marketing-signal-rail"
      data-motion="rail"
      data-motion-loop
    >
      <p className="marketing-visually-hidden" id="home-signal-rail-label">
        StayZa&apos;s intended conversation pattern: clarify, verify, confirm,
        continue, or hand off.
      </p>
      <div aria-hidden="true" className="marketing-signal-rail__viewport">
        <div className="marketing-signal-rail__track">
          {Array.from({ length: 2 }, (_, sequenceIndex) => (
            <div
              className="marketing-signal-rail__sequence"
              key={sequenceIndex}
            >
              {conversationSignals.map((signal) => (
                <span className="marketing-signal-rail__item" key={signal}>
                  <i className="marketing-signal-rail__marker" />
                  {signal}
                </span>
              ))}
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
