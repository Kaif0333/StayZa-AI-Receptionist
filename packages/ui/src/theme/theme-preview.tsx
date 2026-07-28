import { ThemeSelector } from "./theme-selector";

export function ThemePreview() {
  return (
    <section
      aria-labelledby="theme-preview-title"
      className="stayza-theme-preview"
    >
      <div className="stayza-preview-header">
        <div>
          <p className="stayza-eyebrow">Semantic interface preview</p>
          <h1 id="theme-preview-title">
            A stable shell across every appearance.
          </h1>
          <p className="stayza-description">
            These controls use generated semantic tokens and synthetic local
            data only.
          </p>
          <span className="stayza-synthetic-badge">Synthetic demo data</span>
        </div>
        <ThemeSelector />
      </div>
      <div className="stayza-preview-grid">
        <article className="stayza-preview-card">
          <span className="stayza-status stayza-status--available">
            Available
          </span>
          <h3>Dependency health</h3>
          <p>
            Local platform checks use explicit, non-production status labels.
          </p>
        </article>
        <article className="stayza-preview-card stayza-preview-card--raised">
          <span className="stayza-status stayza-status--held">Held</span>
          <h3>Safe state vocabulary</h3>
          <p>
            Color is paired with text so status never depends on color alone.
          </p>
        </article>
        <article className="stayza-preview-card">
          <span className="stayza-status stayza-status--occupied">
            Occupied
          </span>
          <h3>Accessible focus</h3>
          <p>
            Keyboard focus remains visible in light, sunset, and dark modes.
          </p>
        </article>
      </div>
    </section>
  );
}
