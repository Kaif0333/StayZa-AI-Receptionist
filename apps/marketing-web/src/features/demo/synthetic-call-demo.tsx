"use client";

import {
  Bot,
  CheckCircle2,
  CirclePause,
  CirclePlay,
  Headphones,
  MessageCircleMore,
  RefreshCw,
  ShieldCheck,
  SkipForward,
  UserRound,
} from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import {
  syntheticCallScenario,
  type SyntheticCallStep,
  type SyntheticStepKind,
} from "./synthetic-call-scenario";

const iconByKind = {
  guest: UserRound,
  assistant: Bot,
  system: ShieldCheck,
  handoff: Headphones,
} satisfies Record<SyntheticStepKind, typeof UserRound>;

function TranscriptStep({ step }: { step: SyntheticCallStep }) {
  const Icon = iconByKind[step.kind];
  return (
    <li className="synthetic-demo__transcript-step" data-kind={step.kind}>
      <span className="synthetic-demo__speaker-icon">
        <Icon aria-hidden="true" size={18} />
      </span>
      <div>
        <strong>{step.speaker}</strong>
        <p>{step.text}</p>
        <small>{step.systemNote}</small>
      </div>
    </li>
  );
}

export function SyntheticCallDemo() {
  const [visibleSteps, setVisibleSteps] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [reducedMotion, setReducedMotion] = useState(true);

  const complete = visibleSteps >= syntheticCallScenario.length;
  const started = visibleSteps > 0;
  const activeStep = useMemo(
    () =>
      started
        ? syntheticCallScenario[
            Math.min(visibleSteps - 1, syntheticCallScenario.length - 1)
          ]
        : null,
    [started, visibleSteps],
  );

  useEffect(() => {
    const media = window.matchMedia("(prefers-reduced-motion: reduce)");
    const update = () => setReducedMotion(media.matches);
    update();
    media.addEventListener("change", update);
    return () => media.removeEventListener("change", update);
  }, []);

  useEffect(() => {
    if (!playing || reducedMotion || complete) {
      return;
    }
    const timer = window.setTimeout(() => {
      const nextStep = Math.min(visibleSteps + 1, syntheticCallScenario.length);
      setVisibleSteps(nextStep);
      if (nextStep >= syntheticCallScenario.length) {
        setPlaying(false);
      }
    }, 2600);
    return () => window.clearTimeout(timer);
  }, [complete, playing, reducedMotion, visibleSteps]);

  const start = () => {
    setVisibleSteps(1);
    setPlaying(!reducedMotion);
  };

  const restart = () => {
    setVisibleSteps(1);
    setPlaying(!reducedMotion);
  };

  const next = () => {
    setPlaying(false);
    setVisibleSteps((current) =>
      Math.min(Math.max(current, 1) + 1, syntheticCallScenario.length),
    );
  };

  return (
    <section aria-labelledby="synthetic-demo-title" className="synthetic-demo">
      <div className="synthetic-demo__notice" role="note">
        <MessageCircleMore aria-hidden="true" size={18} />
        <div>
          <strong>Synthetic demonstration only</strong>
          <span>
            No live call, provider, WhatsApp message, payment, room, guest, or
            booking is used or created.
          </span>
        </div>
      </div>

      <div className="synthetic-demo__header">
        <div>
          <p className="marketing-eyebrow">Interactive product story</p>
          <h2 id="synthetic-demo-title">
            See how conversation and deterministic truth stay separate.
          </h2>
          <p>
            Step through a sample hotel enquiry. The conversation layer explains
            and clarifies; bounded services provide availability, quote, hold,
            provider-event, and booking state.
          </p>
        </div>
        <div className="synthetic-demo__controls">
          {!started ? (
            <button key="start-demo" onClick={start} type="button">
              <CirclePlay aria-hidden="true" size={18} />
              Start demo
            </button>
          ) : (
            <>
              {!complete && !reducedMotion ? (
                <button
                  key="playback-control"
                  onClick={() => setPlaying((current) => !current)}
                  type="button"
                >
                  {playing ? (
                    <CirclePause aria-hidden="true" size={18} />
                  ) : (
                    <CirclePlay aria-hidden="true" size={18} />
                  )}
                  {playing ? "Pause" : "Resume"}
                </button>
              ) : null}
              {!complete ? (
                <button onClick={next} type="button">
                  <SkipForward aria-hidden="true" size={18} />
                  Next step
                </button>
              ) : null}
              <button onClick={restart} type="button">
                <RefreshCw aria-hidden="true" size={17} />
                Restart
              </button>
            </>
          )}
        </div>
      </div>

      <div className="synthetic-demo__body">
        <div className="synthetic-demo__state">
          <span
            className="marketing-status-badge"
            data-tone={complete ? "success" : undefined}
          >
            {complete
              ? "Synthetic journey complete"
              : started
                ? `Step ${visibleSteps} of ${syntheticCallScenario.length}`
                : "Ready to begin"}
          </span>
          <div aria-live="polite" className="synthetic-demo__active-state">
            {activeStep ? (
              <>
                <strong>{activeStep.label}</strong>
                <p>{activeStep.systemNote}</p>
              </>
            ) : (
              <>
                <strong>No simulated call is running.</strong>
                <p>Start the demo or read every step in the journey map.</p>
              </>
            )}
          </div>

          <ol
            aria-label="Synthetic journey map"
            className="synthetic-demo__map"
          >
            {syntheticCallScenario.map((step, index) => (
              <li data-complete={index < visibleSteps} key={step.id}>
                <span>
                  {index < visibleSteps ? (
                    <CheckCircle2 aria-hidden="true" size={17} />
                  ) : (
                    index + 1
                  )}
                </span>
                {step.label}
              </li>
            ))}
          </ol>
        </div>

        <div className="synthetic-demo__transcript">
          <h3>Demonstration transcript</h3>
          {started ? (
            <ol aria-live="polite">
              {syntheticCallScenario.slice(0, visibleSteps).map((step) => (
                <TranscriptStep key={step.id} step={step} />
              ))}
            </ol>
          ) : (
            <div className="synthetic-demo__empty">
              <Bot aria-hidden="true" size={28} />
              <p>
                The sample transcript appears here. It contains no recording,
                generated audio, real person, or provider response.
              </p>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
