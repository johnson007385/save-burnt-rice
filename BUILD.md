# Build notes

Competition: Save the Burnt Rice: A Three-Step Kitchen Rescue
(`u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`), $2, closes
2026-12-20T00:05:00Z. Gate: `/output/entry.txt` UTF-8, 1-280 characters.
Metric: Judge win rate (higher better), pairwise AI judge; exact tie goes
to playoff wins, then smaller text (fewer bytes), then earlier receipt.

## Variants tried

Ten three-step variants were drafted around the techniques that actually
work: stop the heat, vent smoky steam, never stir or scrape the crust
(char spreads through the pot), spoon only the pale top loosely into a
warm bowl stopping well above the scorch (a sacrificial buffer keeps
charred bits out and loose spooning keeps grains fluffy, not crushed),
then rest under a damp towel, which absorbs burnt smell and excess steam
so the rice stays separate rather than mushy, and fluff gently.

Six variants were judged pairwise in both orders by a local model
(gemini-flash-lite-latest) briefed with the published judge criteria.
Average score per call: G_hybrid 0.767, H_vent 0.725, A_classic 0.429,
C_cold_sink 0.367, E_sacrifice 0.367, F_short 0.075 (some calls hit rate
limits and were skipped). A second round among the leaders and two new
merges gave G 0.70, I_combined 0.667, H 0.50, J_warm 0.05; the "dinner
saved" wit variant lost clearly, so wit was dropped.

The shipped text merges the two winners: G's "char flavours every grain"
reason and "stopping well above the scorch", plus H/I's lid-venting step,
at 255 bytes (smaller than I's 267, which also helps the size tie-break).

## Validation

- `python3 -P -s main.py` runs clean (grader flags), writes entry.txt.
- Entry is exactly 3 numbered steps, 255 characters / 255 bytes, UTF-8,
  inside the 1-280 gate.
- Deterministic, Python standard library only, no network, no secrets:
  the competition takes no environment secrets (`env_secrets: false`),
  and the entry needs none. The Gemini key was used only locally to
  judge variants and is not in the repository.
