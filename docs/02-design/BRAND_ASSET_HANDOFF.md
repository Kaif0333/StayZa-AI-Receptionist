# Brand Asset Handoff

The received approved original source files are stored unchanged under:

`packages/brand/source/drive-originals/`

Approved generated derivatives belong under:

`packages/brand/derived/`

The manifest is:

`packages/brand/manifest.json`

## Rules

- Originals remain unchanged.
- Do not fetch branding from Google Drive at build/runtime.
- Record SHA-256 checksums.
- Use correct lockup for light/dark backgrounds.
- Use monogram for compact areas.
- Approve SVG recreations before primary use.
- Generate optimized WebP/AVIF/PNG derivatives separately.
- Do not claim a derivative is available unless its file and checksum are present.
- No unapproved recoloring, stretching, rotation, or spacing changes.
