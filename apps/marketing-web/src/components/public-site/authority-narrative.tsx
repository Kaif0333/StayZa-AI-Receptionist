import type { LucideIcon } from "lucide-react";

export interface AuthorityNarrativeItem {
  readonly id: string;
  readonly step: number | string;
  readonly title: string;
  readonly description: string;
  readonly Icon: LucideIcon;
  readonly authority?: string;
  readonly boundary?: string;
}

interface AuthorityNarrativeProps {
  readonly id: string;
  readonly items: readonly AuthorityNarrativeItem[];
}

function formatStep(step: number | string) {
  return typeof step === "number" ? String(step).padStart(2, "0") : step;
}

export function AuthorityNarrative({ id, items }: AuthorityNarrativeProps) {
  return (
    <div
      className="marketing-authority-narrative"
      data-motion="authority-narrative"
      data-scroll-story
      data-story-count={items.length}
    >
      <div aria-hidden="true" className="marketing-authority-narrative__rail">
        <span className="marketing-authority-narrative__rail-line" />
        <span className="marketing-authority-narrative__rail-progress" />
        <span className="marketing-authority-narrative__rail-markers">
          {items.map((item) => (
            <i data-story-marker={item.id} key={item.id} />
          ))}
        </span>
      </div>

      <ol className="marketing-authority-narrative__list">
        {items.map(
          (
            { Icon, authority, boundary, description, id: itemId, step, title },
            index,
          ) => {
            const titleId = `${id}-${itemId}-title`;

            return (
              <li
                className="marketing-authority-narrative__step"
                data-story-index={index}
                data-story-step={itemId}
                key={itemId}
              >
                <article
                  aria-labelledby={titleId}
                  className="marketing-authority-narrative__card"
                  data-pointer-field
                  data-spatial-scroll="authority-card"
                >
                  <div className="marketing-authority-narrative__meta">
                    <span
                      aria-hidden="true"
                      className="marketing-authority-narrative__number"
                    >
                      {formatStep(step)}
                    </span>
                    {authority ? (
                      <span className="marketing-authority-narrative__authority">
                        {authority}
                      </span>
                    ) : null}
                  </div>

                  <div
                    aria-hidden="true"
                    className="marketing-authority-narrative__icon"
                  >
                    <Icon size={28} strokeWidth={1.8} />
                  </div>

                  <div className="marketing-authority-narrative__copy">
                    <h3 id={titleId}>{title}</h3>
                    <p>{description}</p>
                    {boundary ? (
                      <p className="marketing-authority-narrative__boundary">
                        {boundary}
                      </p>
                    ) : null}
                  </div>
                </article>
              </li>
            );
          },
        )}
      </ol>
    </div>
  );
}
