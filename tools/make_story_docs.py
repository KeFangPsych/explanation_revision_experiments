"""Build a human-readable story document (docx-style) from each vignette script.

Usage: python3 tools/make_story_docs.py <repo root> <output root>
Output mirrors the folder layout: <out>/<folder>/<prefix>_story.md
"""
import os
import re
import sys

ROOT, OUT = sys.argv[1], sys.argv[2]

STORIES = [
    # folder, script prefix, image folder, title
    ("explanation_revision_pilot1", "explanation_revision_pilot1_vignette1",
     "explanation_revision_pilot1_vignette1_images", "Vignette 1: Heat organism (pilot 1)"),
    ("explanation_revision_pilot2/vignette2_construction", "vignette2_construction", "vignette2_images",
     "Vignette 2: Alien construction material"),
    ("explanation_revision_pilot2/vignette3_pharmacy", "vignette3_pharmacy", "vignette3_images",
     "Vignette 3: Alien fungus medicine"),
    ("explanation_revision_pilot2/vignette4_crop_yield", "vignette4_crop_yield", "vignette4_images",
     "Vignette 4: Crop yield"),
    ("explanation_revision_pilot2/vignette5_water_supply", "vignette5_water_supply", "vignette5_images",
     "Vignette 5: Water supply"),
    ("explanation_revision_pilot2/vignette6_velori", "vignette6_velori", "vignette6_images",
     "Vignette 6: Velori (alien society)"),
]

SPEC_START = re.compile(r"^(>\s*)?\*?(Figure spec|Line version|Line-graph version|Line graph version)", re.I)


def sections(text):
    """Split into {heading_line: body} keeping order, for ## and ### headings."""
    out, cur, buf = [], None, []
    for line in text.split("\n"):
        if re.match(r"^#{2,3} ", line):
            if cur is not None:
                out.append((cur, "\n".join(buf)))
            cur, buf = line, []
        else:
            buf.append(line)
    if cur is not None:
        out.append((cur, "\n".join(buf)))
    return out


def find(secs, pattern, start=0):
    for i in range(start, len(secs)):
        if re.search(pattern, secs[i][0]):
            return i
    raise KeyError(pattern)


def clean_heading(h):
    h = re.sub(r"[#*]", "", h).strip()
    h = h.replace("\\", "")
    h = re.sub(r",?\s*cond [\d,\s]+\)", ")", h)
    h = re.sub(r"\s*\(cond [\d,\s]+\)", "", h)
    return h


def figure_lines(line, folder, imgdir):
    """Turn a '*Figure: a.png* or *b.png*' line into embeds / placeholders."""
    quote = "> " if line.lstrip().startswith(">") else ""
    names = re.findall(r"([A-Za-z0-9_]+\.png)", line.replace("\\_", "_"))
    seen, out = [], []
    for n in names:
        if n in seen:
            continue
        seen.append(n)
    multi = len(seen) > 1
    for k, n in enumerate(seen):
        label = f"*Version {'AB'[k]} (randomized):* " if multi else ""
        if os.path.exists(os.path.join(ROOT, folder, imgdir, n)):
            out.append(f"{quote}{label}![{n}]({imgdir}/{n})")
        else:
            out.append(f"{quote}{label}*[Picture to be made: `{n}` — see `{imgdir}/FIGURE_SPECS.md`]*")
        out.append(quote.rstrip())
    return out[:-1]


def clean_body(body, folder, imgdir):
    lines = body.split("\n")
    # drop figure-spec paragraphs (blank-line blocks or '>'-separated sub-blocks)
    kept, skipping = [], False
    for ln in lines:
        s = ln.strip()
        if SPEC_START.match(s):
            skipping = True
            continue
        if skipping:
            if s == "" or s == ">":
                skipping = False
            continue
        kept.append(ln)
    out = []
    for ln in kept:
        s = ln.strip()
        bare = s.lstrip("> ").strip()
        if re.match(r"^!\[\]\(", bare):
            continue  # old embeds; regenerated from the Figure line
        if bare.startswith("*Figure:"):
            out.extend(figure_lines(ln, folder, imgdir))
            continue
        if bare.startswith("*[simple / complex]") or bare == "*Page break*":
            continue
        if bare.startswith("*The page has a button"):
            continue
        out.append(ln.replace("\\", "") if "\\" in ln and "](" not in ln else ln)
    text = "\n".join(out)
    text = re.sub(r"\n(>\s*\n){2,}", "\n>\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def summary_table(secs):
    try:
        i = find(secs, r"Story summary")
    except KeyError:
        return ""
    body = secs[i][1]
    rows = [l for l in body.split("\n") if l.startswith("|")]
    return "\n".join(rows)


def build(folder, prefix, imgdir, title):
    path = os.path.join(ROOT, folder, f"{prefix}_script.md")
    secs = sections(open(path, encoding="utf-8").read())
    C = lambda i: clean_body(secs[i][1], folder, imgdir)

    s1 = find(secs, r"Stage 1: Common")
    lo = find(secs, r"Low-complexity condition")
    hi = find(secs, r"High-complexity condition")
    s3 = find(secs, r"Stage 3: Explanation 1")
    s4e = find(secs, r"Stage 4, evidence-first")
    s4e_hi = find(secs, r"High-goal-relevance", s4e)
    s4e_lo = find(secs, r"Low-goal-relevance", s4e)
    s5e = find(secs, r"Stage 5, evidence-first")
    s5e_hi = find(secs, r"High-goal-relevance", s5e)
    s5e_lo = find(secs, r"Low-goal-relevance", s5e)
    s4l = find(secs, r"Stage 4, elaboration-first")
    s4l_hi = find(secs, r"High-goal-relevance", s4l)
    s4l_lo = find(secs, r"Low-goal-relevance", s4l)
    deb = find(secs, r"Debrief")

    # the opening line of the elaboration-first continuation ("X's message continues.")
    lead_l = C(s4l)

    md = [f"# {title} — story text", ""]
    md += [
        "*Readable version of the participant-facing story, laid out like the original story documents. "
        "Questions, timing and randomization are in the script file "
        f"(`{prefix}_script.md`). Underlined text is the surprise text, shown to half of the "
        "participants in the evidence-first order.*", "",
    ]
    md += ["## Stage 1: Initial explanation", "",
           "### Common introduction (all conditions)", "", C(s1), "",
           "### Causal complexity manipulation", "",
           "#### Low-complexity condition", "", C(lo), "",
           "#### High-complexity condition", "", C(hi), ""]

    md += ["## Stage 2: Company proposal", "",
           "### Common scenario (all conditions)", "",
           "*In the sentence with [simple / complex], the low-complexity conditions read \"simple\" "
           "and the high-complexity conditions read \"complex\".*", "",
           C(s3), ""]

    md += ["## Stage 3: Unexpected experimental evidence", "",
           "### Common text (all conditions)", "", C(s4e), "",
           f"### {clean_heading(secs[s4e_hi][0])}", "", C(s4e_hi), "",
           f"### {clean_heading(secs[s4e_lo][0])}", "", C(s4e_lo), ""]

    md += ["## Stage 4: Revised explanation", "",
           "### Common text (all conditions)", "", C(s5e), "",
           f"### {clean_heading(secs[s5e_hi][0])}", "", C(s5e_hi), "",
           f"### {clean_heading(secs[s5e_lo][0])}", "", C(s5e_lo), ""]

    md += ["## Order variant: elaboration first", "",
           "In the elaboration-first conditions, the revised explanation comes right after the company "
           "proposal, before the evidence. It is introduced with the line below and has the same "
           "content as the company's reply above, without the team's question. The evidence then follows "
           "with the same report, but without the underlined surprise text.", "",
           f"> {lead_l}" if lead_l and not lead_l.startswith(">") else lead_l, ""]

    md += ["## Debrief", "", C(deb), ""]

    text = "\n".join(md)
    text = re.sub(r"\n{3,}", "\n\n", text)
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    dst = os.path.join(OUT, folder, f"{prefix}_story.md")
    open(dst, "w", encoding="utf-8").write(text)
    return dst


for st in STORIES:
    print(build(*st))
