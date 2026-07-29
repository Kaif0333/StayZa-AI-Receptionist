# Branch and worktree audit

**Audit date:** 22 July 2026
**Repository:** `Kaif0333/StayZa-AI-Receptionist`
**Recovery branch:** `codex/repository-recovery-and-m1-closure`

## Decision

No branch history is rewritten and no unmerged branch is deleted. The safe
repair is a forward correction through a reviewed recovery pull request.
`main` must be treated as unprotected until its GitHub rules are verified with
dated server-side evidence.

## Preserved heads

| Purpose | Ref | Audited head | Disposition |
|---|---|---|---|
| Current default baseline | `origin/main` | `c489e3df3518beafecbc7424de055b2b0b0a78c4` | Preserve; correct forward |
| Accepted Milestone 0 history | `origin/codex/milestone-00-local-platform` | `26e4eaf2b95d9d48dce7a53391526804e0cc7a32` | Preserve through PR reconciliation |
| Unaccepted Milestone 1 implementation | `origin/codex/milestone-01-auth-tenancy-rbac` | `52920e5` | Already reachable from `main`; preserve evidence |
| Roadmap redesign candidate | `origin/codex/revenue-gated-roadmap-redesign` | `83e4e87` | Keep until its separate final acceptance |
| Milestone 2 work | `origin/milestone-02-intake-simulator` | `6899f1d` | Preserve and block until Milestone 1 acceptance |
| Premature Milestone 3 work | `origin/feat/m3-hotel-onboarding` | `5bcedbb` | Preserve; inspect under the Milestone 3 gate |

The Milestone 3 head contains nine new hotel-onboarding UI files and 314 lines.
It has not been merged or removed by this recovery.

## Governance mismatch

Milestone 1 commit history is already contained in `main`, while its acceptance
report still records the responsible-human decision and manual accessibility
review as pending. Commit `c489e3d` then added a Milestone 2 lead-intake slice
to `main`. The recovery candidate removes that premature runtime behavior but
keeps the feature branch intact for later review.

GitHub pull request 2 remains an open draft even though its Milestone 1 head is
already reachable from `main`. It must be closed as superseded only after the
recovery pull request accounts for its evidence and the Milestone 1 decision.

## Parallel task branches

The historical local branches remain preserved:

- `codex/task9-parallel` at `64ae96c`
- `codex/task10-parallel` at `6b92ee2`
- `codex/task11-parallel` at `6b7532a`

Commits with corresponding task subjects exist in the integrated roadmap
history (`b229e23`, `1698f7e`, and `9668adf`). Their exact changed-file lists
match and review found their intended task content semantically preserved, but
`git cherry` does not prove identical patch IDs against `main`. Branch deletion
is therefore not authorized.

The Task 9 worktree was removed. Task 10 is no longer a valid registered
worktree, but its partially deleted folder and stale `.git/worktrees` entry
remain because OneDrive/Windows inherited delete-deny ACLs reject both physical
cleanup and `git worktree prune`. All 244 surviving tracked files match the
preserved Task 10 commit; 314 tracked files are absent from that orphaned
folder. The Task 11 worktree initially showed eight `.claude` deletions caused
by the same interrupted cleanup. A binary patch was retained outside the
repository, every affected blob matched Task 11 and `main`, and those exact
files were restored; Task 11 is now clean and remains registered. Finishing
filesystem cleanup requires pausing the locking/synchronization boundary or
moving to the approved non-synchronized development clone; it is not a reason
to discard branch refs or force removal.

## Required GitHub actions

1. Disable the retired contribution workflows at GitHub and review/remove
   their Airtable and Google Chat repository secrets before any stale branch
   receives another push.
2. Protect `main` with pull requests, at least one non-author approval, current
   required checks, conversation resolution, no force push, and no deletion.
3. Do not allow ordinary administrator bypass or secrets in untrusted PR jobs.
4. Merge only an exact-head recovery pull request after all gates pass.
5. Close pull request 2 as superseded after its evidence is linked from the
   accepted recovery path.
6. Keep Milestone 2 and Milestone 3 branches blocked until their preceding
   milestone gates and file-level plans are approved.
7. Delete historical branches only after exact reachability or patch-equivalence
   evidence is recorded.

## Live topology and push safety

The dated audit found 9 local branches, 19 remote branches (8 project branches
including `main`, and 11 Dependabot branches), 3 registered worktrees, and no tags. Every
Dependabot branch is one commit ahead and one behind `main`; refresh those
branches from the corrected baseline rather than combining or mass-merging
them.

The two automation branches were squash-merged. Their touched-path trees match
the corresponding `main` commits (`0a702b6` for the tracker and `ce06126` for
history), even though their original commit IDs are not ancestors. Preserve
them until the recovery/security evidence is accepted, then remove them through
the normal branch-cleanup gate.

### Stale workflow ref freeze

A path-presence audit of every remote head found the retired contribution
tracker on 17 real remote heads and the history-backfill workflow on 16 of
those heads. The affected refs are `main`, both automation refs, the roadmap
redesign ref, Milestone 2, Milestone 3, and all 11 Dependabot refs. Only
`automation/stayza-work-tracking` lacks the backfill file. The Milestone 0 and
Milestone 1 project refs do not contain either workflow.

Deleting the workflows in the recovery candidate protects only the candidate
tree. A push workflow is evaluated from the pushed ref, so a teammate push to
one of those stale refs could still execute that ref's old secret-bearing
workflow. Freeze pushes to all affected refs until GitHub-hosted workflow
disablement and the relevant secret inventory are verified. After the recovery
is accepted, refresh needed Dependabot work from the corrected base and retire
or neutralize historical refs through reviewed, non-rewriting changes. Do not
mass-merge, force-push, or delete unmerged project work as a shortcut.

The local recovery branch was created from `main` and still had `origin/main`
configured as its upstream. A plain push would therefore be unsafe. Its first
publication must explicitly establish the same-name remote branch:

```powershell
git push --set-upstream origin codex/repository-recovery-and-m1-closure
```

GitHub currently shows four pull requests: [PR
#1](https://github.com/Kaif0333/StayZa-AI-Receptionist/pull/1), [PR
#3](https://github.com/Kaif0333/StayZa-AI-Receptionist/pull/3), and [PR
#4](https://github.com/Kaif0333/StayZa-AI-Receptionist/pull/4) are merged; [PR
#2](https://github.com/Kaif0333/StayZa-AI-Receptionist/pull/2) is the obsolete
open draft. There is no pull request for the recovery, Milestone 2, or
Milestone 3 branches at the time of this audit.

GitHub-hosted rule and secret settings were not proven by repository files.
Until that proof exists, no claim that `main` is protected is valid.
