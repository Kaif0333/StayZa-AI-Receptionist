# Design Tokens

## Permanent brand colors

- Core blue: `#0A3DFF`
- Bright blue: `#007BFF`
- Cyan: `#00E5FF`
- Teal: `#00FFC6`
- Deep navy: `#081026`
- Warm coral: `#FF9B66`
- Soft peach: `#FFE3D2`

## Themes

- Cloud Light
- Warm Horizon Sunset
- Midnight Stay Dark

All components use semantic variables such as:

- `--page`
- `--surface`
- `--surface-raised`
- `--text-primary`
- `--text-secondary`
- `--border`
- `--primary`
- `--success`
- `--warning`
- `--danger`
- `--room-available`
- `--room-held`
- `--room-occupied`
- `--ambient-accent`
- `--ambient-soft`

Use the machine-readable file at `machine/design-tokens.json`.

Warm Horizon Sunset intentionally uses a visibly warm peach page field,
coral ambient accent, warm surface hierarchy, and deep blue-violet action
color. It must be immediately distinguishable from Cloud Light without
reducing text, control, or focus contrast.

Never encode theme hex values directly inside feature components.
