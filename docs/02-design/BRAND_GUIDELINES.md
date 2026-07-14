# StayZa Brand Guidelines

> **Authority:** Focused implementation view derived from the StayZa Master Product & Development Bible.  
> **Master Bible SHA-256:** `50c9391f7ae87904aca7b54167e42dbf7c2f498be37ecfde7f8dc49c52e7c566`  
> **Conflict rule:** If this document conflicts with the Master Bible, the Master Bible wins.  
> **Purpose:** Define official asset handling, identity preservation, derivatives, co-branding, and motion branding.

---

# 9. BRAND ASSET SYSTEM

## 9.1 Official source folder

The approved Google Drive folder is the current official StayZa brand-reference source:

`https://drive.google.com/drive/folders/1nW9TApaDUVrU9_2oO_3QGZVLc8sEALbW`

Before implementation, copy approved source files into the repository-controlled brand source directory, record checksums, and preserve the originals unchanged. Codex must not depend on a remote Drive URL at runtime.


Current source asset names:

- `Stayza Luxury Gold.jpg`
- `Wordmark Tagline.jpg`
- `Monogram Blur.jpg`
- `StayZa Logo lockup.jpg`
- `StayZa Brand board.jpg`
- `StayZa Profile.jpg`
- `StayZa App icon.jpg`
- `Stayza Logo.jpg`
- `Stayza white Lockup.jpg`

Existing higher-quality local derivatives may include:

- `StayZa_logo_lockup_HQ_4x.png`
- `StayZa_monogram_HQ_4x.png`
- `StayZa_wordmark_tagline_HQ_4x.png`
- `StayZa_app_icon.png`
- `StayZa_Animated_Icon.gif`
- Transparent and white variants under `stayza_assets/`

Codex must preserve original assets and create derived production assets separately.

Any SVG/vector recreation must be visually compared with the approved source and accepted before it replaces a raster reference. Automated vectorization must not distort the monogram, wordmark, spacing, or tagline.

Hotel co-branding may add the hotel name/logo in approved customer-facing material, but it must not alter the StayZa master logo or imply that the hotel owns the StayZa product.


## 9.2 Required asset directory

```text
packages/brand/
├── source/
│   ├── drive-originals/
│   └── approved-hq/
├── logos/
│   ├── stayza-lockup-on-light.svg
│   ├── stayza-lockup-on-dark.svg
│   ├── stayza-wordmark.svg
│   ├── stayza-monogram.svg
│   └── stayza-tagline.svg
├── icons/
│   ├── favicon.svg
│   ├── favicon-32.png
│   ├── favicon-192.png
│   ├── favicon-512.png
│   ├── apple-touch-icon.png
│   └── app-icon-master.png
├── social/
│   ├── open-graph.png
│   ├── twitter-card.png
│   └── profile.png
├── documents/
├── email/
├── motion/
└── manifest.json
```

## 9.3 Brand rules

- Do not stretch, rotate, skew, recolor randomly, or rebuild the mark.
- Preserve clear space.
- Use horizontal lockup where space permits.
- Use monogram in compact spaces.
- Use the white/light lockup on dark surfaces.
- Use the dark wordmark on light surfaces.
- Do not place the logo over visually noisy photography without a controlled surface.
- Do not use fake partner logos, fake review counts, or fake certification marks.
- Do not overuse the mascot/robot.
- Prefer the monogram, voice wave, and motion-line language as the mature product identity.

## 9.4 Generated motion assets

Approved motion directions:

- Logo reveal
- Monogram flow
- Voice wave
- Listening/speaking orb
- Call connection
- Booking confirmation
- Theme transition
- Room state transition
- Loading state

Generated GIFs and videos must:

- Use approved brand colors.
- Include reduced-motion alternatives.
- Avoid flashing.
- Avoid large files on mobile.
- Include static poster frames.
- Preserve recognizability.

---
