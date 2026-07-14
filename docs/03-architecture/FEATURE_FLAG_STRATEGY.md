# Feature Flag Strategy

## Flag classes

- Release
- Experiment
- Operational kill switch
- Provider route
- Language activation
- Commercial entitlement

## Required flags

- `voice.language.en_in`
- `voice.language.hi_in`
- `voice.language.te_in`
- `voice.language.mr_in`
- `voice.language.ml_in`
- `voice.provider_route.*`
- `voice.recording`
- `documents.upload`
- `documents.ocr`
- `precheckin`
- `group_booking`
- `guest_memory`
- `pms_integration.*`
- `ai.pause`
- `automation.workflow.*`

## Rules

- Default off for risky/new features.
- Property/organization/global scope.
- Actor, reason, expiry, and audit.
- Kill switches available without deployment.
- Experiments never weaken safety.
- Remove stale flags after rollout.
- Entitlements are server-enforced, not frontend-only.
