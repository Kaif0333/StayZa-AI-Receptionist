import type { CSSProperties } from "react";

interface KineticHeadingLine {
  text: string;
  accent?: boolean;
}

interface KineticHeadingProps {
  id?: string;
  lines: readonly KineticHeadingLine[];
}

type MotionWordStyle = CSSProperties & {
  "--marketing-word-index": number;
};

export function KineticHeading({ id, lines }: KineticHeadingProps) {
  const accessibleLabel = lines.map((line) => line.text).join(" ");

  return (
    <h1 aria-label={accessibleLabel} data-kinetic-heading id={id}>
      {lines.map((line, lineIndex) => {
        const words = line.text.split(/\s+/u);
        const previousWordCount = lines
          .slice(0, lineIndex)
          .reduce(
            (count, previousLine) =>
              count + previousLine.text.split(/\s+/u).length,
            0,
          );

        return (
          <span
            aria-hidden="true"
            className="marketing-kinetic-line"
            data-accent={line.accent ? "true" : undefined}
            key={`${line.text}-${lineIndex}`}
          >
            {words.map((word, wordOffset) => {
              const currentIndex = previousWordCount + wordOffset;
              const isLastWord = wordOffset === words.length - 1;

              return (
                <span key={`${word}-${currentIndex}`}>
                  <span className="marketing-kinetic-word-mask">
                    <span
                      className="marketing-kinetic-word"
                      style={
                        {
                          "--marketing-word-index": currentIndex,
                        } as MotionWordStyle
                      }
                    >
                      {word}
                    </span>
                  </span>
                  {!isLastWord ? " " : null}
                </span>
              );
            })}
            {lineIndex < lines.length - 1 ? " " : null}
          </span>
        );
      })}
    </h1>
  );
}
