# Vignette scripts — index

All scripts follow `../explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md` (Vignette 1) section by section: the same 8 conditions (Order × Complexity × Evidence), message format, surprise text, question tables and randomization. Each script starts with a **Story summary** and **Notes on adaptation**, which lists open questions for the researchers.

| # | Folder | Source | Company | E (4 levels) | Mediator | Goal output | Side output | Hidden component (explanation 2) | Images |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `../explanation_revision_pilot1/` | pilot (final) | Bioenergy | warm → freezing | gas in the air | heat | purple pigment | algae need liquid water | done |
| 2 | `vignette2_construction/` | `../source_materials/alien-construction.docx` (material is now a natural rock) | Geomaterials | cool → very warm | fibers tighten | strength | green color | tiny crystals change form | 5 from docx + 5 generated with GPT (Codex) |
| 3 | `vignette3_pharmacy/` | `../source_materials/alien-pharmacy.docx` (E and hidden component revised) | Biopharma | still → very fast stirring | nutrients taken in | medicine | glow | threads break when stirred very fast | 3 from docx + 7 generated with GPT (Codex) |
| 4 | `vignette4_crop_yield/` | `../source_materials/history_vignettes.csv`: Crop Yield (Vorath) | Fieldbloom | short → very long days | energy from sunlight | edible seeds | leaf shine | night cells need a long enough night | 10 generated with GPT (Codex) |
| 5 | `vignette5_water_supply/` | `../source_materials/history_vignettes.csv`: Water Supply (Velan) (now a plant) | Biowater | light → very heavy rain | rainwater reaching the plant's roots | drinkable water | pink leaves | chamber in the roots stops working when the ground gets cold | 10 generated with GPT (Codex) |
| 6 | `vignette6_velori/` | `../source_materials/history_vignettes.csv`: Collective Resource Allocation (Velori) (now fair trade) | Xenolink | calm → stormy sea | members gathering | sea crystals traded for food | size of the group dance | "callers" can't be heard in storm noise | 10 generated with GPT (Codex) |

Figure specs (what each generated picture shows) are in each `vignetteN_images/FIGURE_SPECS.md` and are also written inline in the scripts.
`_source_docx_text.md` in folders 2–3 is the text converted from the original docx, kept for reference.

## Balance of the revised explanations (explanation 2)

All six stories share explanation 1 (E → M → goal output + side output) and the same kind of revision (a hidden component on one output's branch stops working at the extreme level of E). The surface varies: only vignettes 1 and 2 share an E domain (temperature, in opposite directions), and no two stories share a way of failing. Vignettes 1 and 5 both fail through cold, but in different ways (water freezes vs. a part stops working when cold). The extreme level of E was also chosen so that lay readers have no prior belief that it hurts one output more than the other, so that the two mirror versions of each story are about equally plausible (to be checked with the pilot plausibility ratings):

| # | E domain | Hidden component | Kind | How the extreme level breaks it |
|---|---|---|---|---|
| 1 | temperature (colder) | algae | living helper | water freezes, so the needed input is gone |
| 2 | temperature (warmer) | crystals | part of the material | heat changes their form |
| 3 | stirring of a liquid | threads | part of the fungus | very fast stirring breaks them |
| 4 | day length | night cells | part of the plant | the nights are too short for them to finish their work |
| 5 | rain | chamber in the roots | part of the plant | so much cold rainwater seeps down that the ground gets cold |
| 6 | ocean weather | callers | social agents | storm noise drowns out their signal |

Revised 29 Nov 2026: vignette 2's material was made by an organism in the docx and is now a natural rock (with crystals instead of a protein). Vignette 3 originally repeated vignette 2 (warmer temperature, protein loses its shape). Vignette 4 used soaked soil and root fungi, and vignette 5 used mud (vignette 5's living thing is now a plant instead of an organism under the soil); both made one mirror version more plausible than the other (people know waterlogging hurts crops, and mud feels linked to water). Vignette 6 had the group "share" crystals with the team, which read as exploiting a harmless species, and a glow side output that had no clear reason to need the callers; it is now a fair trade (crystals for food) with a group dance as the side output. Older versions are in `_image_backups/` (kept locally, not in the repository). The docx texts are kept in `vignette3_pharmacy/_source_docx_text.md`.
