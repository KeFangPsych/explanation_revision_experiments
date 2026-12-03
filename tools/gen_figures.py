"""Generate missing vignette figures with Codex image generation.

Usage: python3 -I tools/gen_figures.py <repo root> <out root> <phase 1|2> [--only NAME ...] [--force]
Images land in <out>/<folder>/<imgdir>/<name>.png. Existing outputs are skipped unless --force.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT, OUT, PHASE = sys.argv[1], sys.argv[2], int(sys.argv[3])
ONLY = [a for a in sys.argv[sys.argv.index("--only") + 1:] if not a.startswith("--")] if "--only" in sys.argv else None
FORCE = "--force" in sys.argv
import json
NOTES = json.load(open(os.environ["FIG_NOTES"])) if os.environ.get("FIG_NOTES") else {}
PILOT = os.path.join(ROOT, "explanation_revision_pilot1", "explanation_revision_pilot1_vignette1_images")

STORIES = [
    ("explanation_revision_pilot2/vignette2_construction", "vignette2_images", "vignette2_construction_script.md"),
    ("explanation_revision_pilot2/vignette3_pharmacy", "vignette3_images", "vignette3_pharmacy_script.md"),
    ("explanation_revision_pilot2/vignette4_crop_yield", "vignette4_images", "vignette4_crop_yield_script.md"),
    ("explanation_revision_pilot2/vignette5_water_supply", "vignette5_images", "vignette5_water_supply_script.md"),
    ("explanation_revision_pilot2/vignette6_velori", "vignette6_images", "vignette6_velori_script.md"),
]


def parse_specs(path):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"^## ", text, flags=re.M)
    preamble, specs = parts[0], {}
    for p in parts[1:]:
        head, _, body = p.partition("\n")
        m = re.match(r"`?([A-Za-z0-9_]+\.png)", head.strip())
        if m:
            specs[m.group(1)] = body.strip()
    return preamble.strip(), specs, text


def pilot_ref(name):
    m = re.match(r"vignette\d+_(img\d)_(.+)\.png", name)
    role, rest = m.group(1), m.group(2)
    line = rest.endswith("_line")
    if role == "img1":
        f = "vignette1_img1_planet_scene.png"
    elif role == "img2":
        f = f"vignette1_img2_{'high' if 'high' in rest else 'low'}_complex.png"
    elif role == "img3":
        f = "vignette1_img3_explanation1.png"
    elif role == "img4":
        f = "vignette1_img4_evidence_heat_anomaly" + ("_line" if line else "") + ".png"
    else:
        f = "vignette1_img5_explanation2_heat_anomaly.png"
    return os.path.join(PILOT, f)


def jobs():
    out = []
    for folder, imgdir, _ in STORIES:
        pre, specs, full = parse_specs(os.path.join(ROOT, folder, imgdir, "FIGURE_SPECS.md"))
        have = set(os.listdir(os.path.join(ROOT, folder, imgdir)))
        for name in specs:
            if name in have:
                continue
            phase = 2 if (name.endswith("_line.png") or "_img5_" in name) else 1
            out.append((folder, imgdir, name, phase, pre, specs[name], full))
    return out


def refs_for(folder, imgdir, name):
    refs = [pilot_ref(name)]
    src = os.path.join(ROOT, folder, imgdir)
    gen = os.path.join(OUT, folder, imgdir)

    def find(n):
        for d in (src, gen):
            p = os.path.join(d, n)
            if os.path.exists(p):
                return p
        return None

    if name.endswith("_line.png"):
        t = find(name.replace("_line.png", ".png"))
        if t:
            refs.append(t)
    role = "_img4_" if "_img4_" in name else ("_img5_" if "_img5_" in name else None)
    if role:
        # the other condition of the same figure: keep characters/objects identical
        for d in (src, gen):
            if not os.path.isdir(d):
                continue
            hit = [o for o in sorted(os.listdir(d)) if role in o and o != name and o.endswith(".png")
                   and o.endswith("_line.png") == name.endswith("_line.png")]
            if hit:
                refs.append(os.path.join(d, hit[0]))
                break
    if "_img5_" in name:
        t = find(re.sub(r"_img5_.*", "_img3_explanation1.png", name))
        if t:
            refs.append(t)
    # existing story images (vignettes 2-3) as a same-story style anchor
    sib = find(re.sub(r"_img\d_.*", "_img1_planet_scene.png", name))
    if sib and sib not in refs and not name.endswith("_img1_planet_scene.png"):
        refs.append(sib)
    return refs


PROMPT = """You are making one illustration for a psychology experiment. Use your image generation tool (the imagegen skill / built-in image generation, not a Python fallback) to create it, then save the final PNG in the current working directory as exactly `{name}`. Do not create or edit any other files.

The attached reference images are illustrations from the same experiment. The FIRST attached image is the counterpart of this picture in Vignette 1: copy its layout, panel structure, visual style, character style, colors of panels and borders, and label typography as closely as possible, replacing only the story content. Any other attached images are from this same story (keep characters, objects and colors consistent with them).

Requirements:
- Wide landscape image (1536x1024 or the widest landscape size available).
- Clean, cute cartoon illustration exactly in the style of the references: rounded characters with big eyes, thick dark-navy outlines, soft light-blue rounded panels with darker blue borders, bold dark-navy sans-serif labels.
- Spell every label exactly as written in the spec below, in English. No extra text, no watermark, no captions beyond the spec.
- Get the quantities right (counts of items per column, which cell drops). Accuracy of the pattern matters more than decoration.

FIGURE TO MAKE: `{name}`

SPEC FOR THIS FIGURE:
{spec}

SHARED STYLE NOTES FOR THIS STORY:
{pre}

(The full spec file for this story follows for cross-references only; draw ONLY `{name}`.)
<<<
{full}
>>>

When done, reply with only the saved filename.
"""


def run(job):
    folder, imgdir, name, phase, pre, spec, full = job
    odir = os.path.join(OUT, folder, imgdir)
    os.makedirs(odir, exist_ok=True)
    dst = os.path.join(odir, name)
    if os.path.exists(dst) and not FORCE:
        return f"skip {name}"
    if FORCE and os.path.exists(dst):
        os.remove(dst)
    refs = refs_for(folder, imgdir, name)
    prompt = PROMPT.format(name=name, spec=spec, pre=pre, full=full)
    if name in NOTES:
        prompt += "\nIMPORTANT CORRECTION (a previous attempt got this wrong; follow it strictly):\n" + NOTES[name] + "\n"
    logdir = os.path.join(OUT, "_logs")
    os.makedirs(logdir, exist_ok=True)
    cmd = ["codex", "exec", "-", "--skip-git-repo-check", "-s", "workspace-write", "-C", odir]
    for r in refs:
        cmd += ["-i", r]
    with open(os.path.join(logdir, name + ".log"), "w") as log:
        try:
            subprocess.run(cmd, input=prompt, text=True, stdout=log, stderr=subprocess.STDOUT, timeout=900)
        except subprocess.TimeoutExpired:
            return f"TIMEOUT {name}"
    return ("ok   " if os.path.exists(dst) else "FAIL ") + name + "  refs=" + ",".join(os.path.basename(r) for r in refs)


todo = [j for j in jobs() if j[3] == PHASE and (ONLY is None or j[2] in ONLY)]
print(f"phase {PHASE}: {len(todo)} figures", flush=True)
with ThreadPoolExecutor(max_workers=4) as ex:
    for r in ex.map(run, todo):
        print(r, flush=True)
