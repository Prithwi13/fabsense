# Wafer-map defect guide (hand-written, generic)

Purpose: give the copilot *typical* process causes for each WM-811K failure pattern, so its root-cause
hypotheses come from a fixed, reviewable source instead of the model's memory.

**Limits, read first.** These are textbook-level associations, not facts about any specific fab. WM-811K
has no tool, recipe or step data, so no pattern can be tied to a specific machine. Every cause below is
a *hypothesis to check*, never a conclusion.

General sources: Wu, Jang & Chen, "Wafer Map Failure Pattern Recognition and Similarity Ranking for
Large-Scale Data Sets", IEEE Trans. Semiconductor Manufacturing 28(1), 2015 (the WM-811K paper, which
describes the pattern types); May & Spanos, *Fundamentals of Semiconductor Manufacturing and Process
Control*, Wiley, 2006 (process steps, yield and SPC background).

Each section has a `families:` line. The evaluation uses it to check that a hypothesis names a cause
family that matches the predicted pattern.

## Center
families: CMP, spin coat, deposition, thermal
- Failing dies clustered in the middle of the wafer.
- Typical causes: radial non-uniformity that peaks at the centre: CMP removal-rate profile, spin-coat
  thickness at the centre, deposition or gas-flow profile centred on the wafer, centre-hot thermal profile.
- Checks: centre-vs-edge film thickness or removal-rate profile on the suspect step; compare with other
  wafers of the same product and lot.

## Donut
families: CMP, deposition, thermal, etch
- A ring of failing dies part-way between centre and edge.
- Typical causes: ring-shaped process non-uniformity: pad or retaining-ring wear in CMP, gas-distribution
  or showerhead pattern in deposition or etch, ring-shaped thermal profile.
- Checks: radial profile measurements at the ring radius; whether the ring radius is stable across wafers.

## Edge-Loc
families: handling, edge bead, clamp, etch
- Failures in one region of the edge, not all the way round.
- Typical causes: localized edge contact (handling, clamp or chuck contact point), edge-bead removal
  issue on one side, local edge etch or deposition non-uniformity.
- Checks: whether the failing region sits at the same angle (notch-relative) on other wafers; handling
  and clamp contact points for the steps involved.

## Edge-Ring
families: etch, deposition, edge bead, CMP
- Failures all the way round the wafer edge.
- Typical causes: edge-uniformity problems in etch or deposition (edge rings, focus ring wear), edge
  exclusion or edge-bead removal setting, CMP edge over-polish.
- Checks: edge-exclusion-zone thickness and CD measurements; focus-ring or edge-ring maintenance history.

## Loc
families: particle, contamination, chuck, local
- A local cluster of failures away from the edge.
- Typical causes: a local particle or contamination event, a chuck or pin contact mark, a local
  lithography or focus issue.
- Checks: defect inspection images at the cluster location; repeat location across wafers (repeating
  location points to the tool, random location to particles).

## Random
families: particle, contamination
- Failures scattered over the wafer with no spatial structure.
- Typical causes: particles or contamination spread across the wafer, or a general (non-spatial) process
  margin problem.
- Checks: particle counts and defect-inspection density; environment and chemical-cleanliness records.

## Scratch
families: handling, CMP, scratch
- A thin line or arc of failures.
- Typical causes: mechanical scratching during wafer handling or transfer, CMP scratches from debris or
  pad conditioning.
- Checks: inspection images along the line; handling path and CMP pad/conditioner status.

## Near-full
families: gross failure, excursion, misprocessing
- Almost every die fails.
- Typical causes: a gross process failure or misprocessing (wrong recipe, skipped or repeated step, tool
  excursion), or a test or probe problem rather than a process problem.
- Checks: process history of the wafer for skipped or repeated steps; re-test to rule out a probe-card or
  tester issue.

## none
families: none
- No failure pattern. Isolated failures are expected background yield loss.
- No root-cause hypothesis is needed for the wafer map itself.
