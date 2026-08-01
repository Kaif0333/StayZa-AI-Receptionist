import type { WorkflowStepDefinition } from "../../content/site-content";

interface AuthorityScrollStoryProps {
  steps: readonly WorkflowStepDefinition[];
}

const controlModel = [
  "AI communicates",
  "Verified systems decide",
  "People own exceptions",
] as const;

export function AuthorityScrollStory({ steps }: AuthorityScrollStoryProps) {
  return (
    <div
      className="marketing-home-authority-story"
      data-motion="rail"
      data-visual="authority-story"
    >
      <aside
        aria-label="StayZa control model"
        className="marketing-home-authority-story__anchor"
      >
        <p className="marketing-home-authority-story__label">
          StayZa&apos;s control model
        </p>
        <h3>A visible authority boundary</h3>
        <ul className="marketing-home-authority-story__model">
          {controlModel.map((item, index) => (
            <li key={item}>
              <span aria-hidden="true">
                {String(index + 1).padStart(2, "0")}
              </span>
              <strong>{item}</strong>
            </li>
          ))}
        </ul>
      </aside>

      <ol
        aria-label="Intended StayZa enquiry workflow"
        className="marketing-home-authority-story__steps"
      >
        {steps.map((step) => (
          <li
            className="marketing-home-authority-story__step"
            data-authority={step.authority}
            data-motion="slide-inline"
            data-spatial-scroll="authority-card"
            key={step.id}
          >
            <span
              aria-hidden="true"
              className="marketing-home-authority-story__number"
            >
              {String(step.step).padStart(2, "0")}
            </span>
            <div className="marketing-home-authority-story__step-copy">
              <p className="marketing-home-authority-story__authority">
                <span>Authority</span>
                <strong>{step.authority}</strong>
              </p>
              <h3>{step.title}</h3>
              <p>{step.description}</p>
              <p className="marketing-home-authority-story__safety">
                <span>Safety check</span>
                {step.safetyNote}
              </p>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}
