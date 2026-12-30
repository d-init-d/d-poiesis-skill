# Reframing field guide

Choose a move from an observed failure. Stop when a different prediction or meaningful experience emerges. These are optional probes, never a fixed menu for the user.

| Signal | Move | Distinguishing check |
| --- | --- | --- |
| All proposals ask someone to try harder | Remove a decision, shift a default, or change the moment of choice | Who now pays in effort, consent or delay? |
| A metric fell and the story sounds obvious | Separate underlying events, measurement, and changes in the mix of people | Reconcile raw and reported counts under identical definitions, then compare within groups |
| Every solution needs a resource that might fail | Design the smallest useful outcome while that resource is absent | State what is provisional, what is guaranteed, and what happens on recovery |
| An idea saves time by skipping a step | Check that the step exists and preserve any protection it provides | Would the idea still help if that step were absent or mandatory? |
| More polish keeps losing | Move the intervention before the first irreversible commitment | Would the error still occur if no warning were read? |
| A proposed mechanism is too large | Find the smallest unit in which its benefit survives | Include setup, cleanup, displaced work and ongoing cost |
| The team is borrowing a metaphor | Map a relationship from another field, its boundary, and its prediction | Delete the metaphor. What concrete action still changes? |
| Several ideas sound different | Normalize the actor, intervention, causal path and signal | Can one succeed where the other fails for a reason relevant here? |

## Turn a changed premise into a usable choice

Walk through the same situation with the strongest familiar approach and the proposed one. Find the first moment at which a person acts differently or experiences a different consequence. Give the actual instruction, edit, decision or artifact at that moment. If both paths stay the same, retain the new explanation for diagnosis only.

Identify a condition under which the alternative wins and the exception that would send you back to the familiar approach. Check the limiting resource at the busiest point, including setup, handoffs and recovery. If the capacity is unknown, expose the dependency. Show what stays possible if it runs out and who can handle exceptions within existing permissions.

## Check access at the point of use

Trace each proposed step from the actor to the resource. Separate permission to view from permission to change or share. Check whether the actor can reach the resource in time. If a route depends on unconfirmed access, compare the remaining options with that route unavailable.

## When evidence arrives late

For each irreversible step, pair its duration with its own finish deadline. Work backward once. Time remaining before the latest start is slack for a decision. The work itself can still run after that start. With a 30-minute task due at noon, information received at 11:25 leaves five minutes to decide and the full 30 minutes to act. A report at 11:35 can guide only a later step whose own cutoff has yet to pass. Do not shorten mandatory work or let a prewritten rule silently reopen a closed decision.

Before combining ideas, add up the unavoidable commitments within the stated scope. If a lower bound violates a cap, identify which requirement must change. A different category, invoice or funder helps only when the original limit explicitly excludes that cost. Keep the impossibility visible even if a practical alternative exists. If causes can overlap, avoid attributing the whole effect to one cause without evidence.

For an observation that triggers a change, identify the measure, unit, population, observation window and cutoff. Check the exact boundary and the nearest values on either side. If the observation is missing or late, choose the safe action available at the cutoff and identify what later evidence can still change. Avoid assuming that delay means failure or success. Distinguish an agreed trigger from a proposal.

## Build a discriminating artifact

For code, make the competing assumptions observable in a minimal example or regression test. Lock interfaces, model the failure, compare complexity at the expected load and preserve a rollback path. Produce code when asked for code. Report only tests actually run. For a decision, use the simplest check that could reverse it. For art, show two tiny realizations only when the user wants comparison.

**Worked example, invented.** A timetable editor sometimes loses changes when two tabs are open. A brighter “Save” button and an animated reminder share the same pathway. If logs show a successful save followed by a stale write, both reminders miss the cause. A revision check can refuse stale writes and preserve the local draft. A merge can combine disjoint field changes but needs a rule for conflicts. The same two-tab replay tests both. If the server never received the first save, investigate delivery before adding conflict machinery. A revision check alone does not recover a missing request.

**Worked example, invented.** A theatre wants fewer empty reserved seats without new messages. If people forget the time, move it to the subject of the existing confirmation. If people know but cannot attend, put the existing release link first so seats can be reassigned. Track seats actually filled, not opens or clicks. A release link requires both an existing cancellation path and demand for freed seats. Without either, that idea loses its claimed advantage.

## Keep comparisons honest

A second communication channel may change access without changing the reminder mechanism. Record the layer that matters to the request. Do not merge A with C just because each resembles B. Test every pair in a proposed group. Use “unclear” for unresolved cases. Do not manufacture a distinction by adding unsupported assumptions to only one option.

For competing goals without a declared priority, eliminate an option only if another is at least as good on every relevant dimension and better on one. For a numeric threshold check both sides, equality, infeasibility and missing input. If a trial could change the decision, compare the smallest reversible change with current practice under like conditions. Pick an observable outcome tied to the goal. Say what ends the trial, what harm would stop it early, how to revert, and what would justify continuing. If the evidence is inconclusive, keep the safe fallback. Use supplied limits or a defensible calculation. Where neither exists, describe an observable event without inventing a quota. Never report projections as findings.
