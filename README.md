# Explanation revision experiments

Materials and code for the explanation revision studies. Participants read a story about an alien planet where a company explains how its technology works. They see lab evidence that does not fit, and then read the company's revised explanation. We measure how trust in the company and the perceived complexity of the explanation change.

Every story uses the same design: Order × Complexity × Evidence (8 conditions).
- **Order:** evidence first or elaboration first.
- **Complexity:** the planet's science is simple or complex.
- **Evidence:** the anomaly appears in the goal output or in a harmless side output.

## Layout

```
.
├── explanation_revision_pilot1/      Pilot 1: vignette 1 (heat organism), the template for all stories
│   ├── explanation_revision_pilot1_vignette1_script.md   full script (screens, questions, conditions)
│   ├── explanation_revision_pilot1_vignette1_images/     figures
│   └── experiment/                   jsPsych + Vite web experiment (see its README)
│
├── explanation_revision_pilot2/      Pilot 2: five more stories written to match vignette 1
│   ├── VIGNETTES_INDEX.md            overview of all six stories and how their revisions are balanced
│   └── vignetteN_<name>/
│       ├── vignetteN_<name>_script.md    full script, section by section like vignette 1
│       ├── vignetteN_<name>_story.md     the story as participants read it, with pictures (generated)
│       ├── vignetteN_images/             figures + FIGURE_SPECS.md (what each picture must show)
│       └── _source_docx_text.md          (vignettes 2–3) text of the original .docx, for reference
│
├── tools/
│   ├── make_story_docs.py            builds the *_story.md files from the scripts
│   ├── gen_figures.py                generates missing figures from FIGURE_SPECS.md (Codex image generation)
│   └── STORY_BRIEF.md                the brief used to write the vignette 2–6 scripts
│
├── source_materials/
│   └── history_vignettes.csv         earlier story pool (source of vignettes 4–6)
│
└── .github/workflows/deploy-pages.yml   publishes the pilot 1 experiment to GitHub Pages
```

## The six stories

| # | Story | Company | Changing condition (E) | Goal output | Side output |
|---|---|---|---|---|---|
| 1 | Heat organism (pilot 1) | Bioenergy | warm → freezing | heat | purple pigment |
| 2 | Construction rock | Geomaterials | cool → very warm | strength | green color |
| 3 | Fungus medicine | Biopharma | still → very fast stirring | medicine | glow |
| 4 | Crop yield | Fieldbloom | short → very long days | edible seeds | leaf shine |
| 5 | Water supply plant | Biowater | light → very heavy rain | drinkable water | pink leaves |
| 6 | Velori fair trade | Xenolink | calm → stormy sea | crystals traded for food | group dance |

[`explanation_revision_pilot2/VIGNETTES_INDEX.md`](explanation_revision_pilot2/VIGNETTES_INDEX.md) gives each story's mediator and hidden component, explains why each one fails at the extreme level, and records the 29 Nov 2026 revisions.

## Common tasks

**Read a story.** Open `vignetteN_<name>_story.md`. It shows the pictures inline. The `_script.md` file next to it has every condition and question.

**Rebuild the story files after editing a script.** This writes the files to a separate folder, so copy them back afterwards:

```bash
python3 tools/make_story_docs.py . /tmp/story_docs
```

**Generate missing figures.** This needs the Codex CLI. Only pictures listed in `FIGURE_SPECS.md` that are missing from the images folder get made. Run phase 1 first. Phase 2 makes the line-graph and explanation-2 pictures, which use the phase 1 pictures as references:

```bash
python3 -I tools/gen_figures.py . /tmp/figures 1
```

**Run the pilot 1 experiment.** See [`explanation_revision_pilot1/experiment/README.md`](explanation_revision_pilot1/experiment/README.md). A push to `main` that changes `explanation_revision_pilot1/` redeploys the live site.

## Not in the repository

These are kept on the local machine only and are listed in `.gitignore`:
- `_image_backups/`: earlier versions of the figures and scripts.
- `source_materials/*.docx`: the original alien-construction and alien-pharmacy Word files. Their text is in `_source_docx_text.md` in the vignette 2 and 3 folders.
