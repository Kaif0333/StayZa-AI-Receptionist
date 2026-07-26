# Marketing image provenance

Only delivery assets used by the current marketing experience are retained in
this directory. Superseded image-generation iterations are intentionally not
tracked.

## `stayza-resort-assistant-hero-v1.png`

- Generated on 22 July 2026 with the built-in OpenAI image-generation tool.
- Intended use: original StayZa public-site campaign artwork.
- Dimensions: 1672 x 941 pixels.
- This is supporting campaign artwork, not an official StayZa logo, product
  screenshot, customer property, deployed robot, or production claim.
- It contains no real guest, hotel, call, payment, booking, or provider data.
- The official StayZa logo remains sourced unchanged from `packages/brand`.

Generation prompt:

> Use case: stylized-concept. Asset type: premium SaaS landing-page hero image
> for an Indian hospitality AI receptionist product. Create an original
> cinematic 3D scene of a modern boutique resort at warm sunset, with a friendly
> compact futuristic hospitality assistant robot near the reception terrace.
> Use elegant Indian resort architecture, a quiet pool, deep navy, cloud white,
> violet, cobalt, peach, and restrained teal. Compose a wide 16:9 scene with
> generous negative space on the left and the focal subject on the right. No
> text, logo, trademark, UI, people, payment symbol, dashboard, watermark, or
> visual claim of a live call or booking.

## `stayza-resort-assistant-hero-v5.png`

- Edited on 26 July 2026 with the built-in OpenAI image-generation tool.
- Intended use: final reference-matched StayZa public website hero artwork.
- Dimensions: 1710 x 920 pixels (`1.859:1`).
- File size: 2,212,593 bytes.
- SHA-256:
  `eb9c2bc8d67453f8ab5c4ec736d92b4568825be0c8b017212b7cd2d4ebd43ea2`.
- The approved vision board and prior generated resort composition were used as
  references. The final placement keeps the robot's face and silhouette clear
  of the HTML conversation cards while preserving the left-side copy area.
- This is supporting campaign artwork, not a live hotel, product screenshot,
  deployed robot, voice-quality proof, customer property, production result, or
  official StayZa logo.
- It contains no text, people, guest data, booking data, payment data, provider
  data, or embedded UI.

Final edit prompt:

> Use case: precise-object-edit. Asset type: StayZa desktop landing-page hero
> background, exact 1710:919 composition. Input image: edit target; preserve the
> image's resort architecture, pool, sunset, camera, lighting, palette, robot
> design, robot scale, robot pose, and all visible detail. Primary request: move
> only the complete robot approximately 11% of the canvas width farther to the
> right, so the robot's face center is near 80-82% of the canvas width.
> Reconstruct the newly exposed resort/pool background naturally. Keep the robot
> fully visible and end its body above the lower proof-strip safe area.
> Composition: preserve generous clean negative space across the left 60% for
> website copy; leave an unobstructed vertical pocket immediately left of the
> robot for small conversation cards; keep the robot's full face and silhouette
> clear. Constraints: change only the robot's horizontal placement and fill
> behind it. Do not resize, redesign, duplicate, crop, rotate, or relight the
> robot. Keep the same wide dimensions and photorealistic premium hospitality
> scene. No text, logos, UI, chat bubbles, waveform, people, watermark, or extra
> objects.

## `stayza-assistant-listening-v1-320.webp`

- Generated on 26 July 2026 with the built-in OpenAI image-generation tool,
  then optimized locally with the repository-installed Sharp `0.35.3` pipeline.
- Intended use: fictional listening-state artwork inside the public dashboard
  preview.
- Dimensions: 320 x 320 pixels.
- Encoding: WebP, quality 82, effort 6, sRGB, no alpha channel.
- File size: 7,844 bytes.
- SHA-256:
  `b2788f6370287544e9c1dfa01ea7a539054c26ed410634e4b89563bdc9f2220d`.
- The uncompressed generation source is not tracked; the dashboard references
  only this optimized delivery asset.
- This is a fictional illustration, not a live voice state, provider status,
  microphone connection, customer avatar, or production capability claim.

Generation prompt:

> Use case: reference-consistent isolated product illustration. Create a square
> listening-state portrait of the same rounded white-and-deep-navy hospitality
> assistant, including its expressive black face, blue/violet eyes, over-ear
> headset, and subtle boom microphone. Show it from the chest upward on a clean
> dark-navy-to-violet radial studio background with restrained cyan/violet
> audio glow and generous crop-safe padding. No text, logo, trademark, UI,
> people, hotel, guest data, watermark, provider branding, or live-product
> claim.

## `stayza-voice-waveform-v1.webp`

- Generated on 26 July 2026 with the built-in OpenAI image-generation tool.
- Intended use: decorative voice trace inside synthetic hero and dashboard
  preview surfaces.
- Dimensions: 512 x 160 pixels.
- File size: 41,906 bytes.
- SHA-256:
  `0803ff88bb2007ffc1a63cf033a9ebb4842342d4789bc763ff8b2ae2311bd6e8`.
- The approved vision board was used only as a visual reference for waveform
  style and color. No image text, UI, logo, or product data was copied.
- A flat chroma-key source was processed with the installed ImageGen
  alpha-removal helper, tightly fitted to a 3.2:1 canvas, and exported as
  lossless WebP.
- This is decorative campaign artwork, not a real recording, live voice state,
  provider signal, speech-quality result, or production capability claim.

Generation prompt:

> Use case: stylized-concept. Asset type: transparent voice waveform graphic
> for a premium hospitality AI landing-page audio preview. Use the supplied
> StayZa frontend vision board only as a visual reference for the bottom-center
> hero panel's purple/blue waveform style. Create one clean, centered,
> horizontal audio waveform made of elegant thin vertical rounded bars and a
> subtle flowing center line, with varied amplitudes, using StayZa cobalt
> #0A3DFF, violet #6D5CFF, bright blue #007BFF, and small cyan #00E5FF
> highlights. Place it on a perfectly flat solid #00FF00 chroma-key background
> for background removal. Keep the waveform fully separated from the
> background with crisp antialiased edges and generous padding. Do not use
> #00FF00 in the waveform. No card, circle, icon, text, logo, typography,
> watermark, glow haze, cast shadow, or other object.
