# **Explanation revision vignette script — Vignette 4: Crop yield (message version)**

## **Story summary**

* **Domain:** growing food for a new human colony on an alien planet, from a native food plant (adapted from the old "Crop Yield" story: colony, agricultural scientist, native edible plant).
* **Role:** a member of a farming team.
* **Company:** Fieldbloom, a farming company that recommends growing one native plant as the colony's crop.
* **E (environmental variable), 4 levels in order:** how long the days are: **short, medium, long, very long days**. The length of the day changes a lot through the planet's year.
* **M (mediator):** the **energy** the plant collects from sunlight in its leaves. Longer days, more hours of sunlight, more energy.
* **Goal output:** **edible seeds** (the food the team would harvest; the crop's yield).
* **Side output:** a thin **silvery coating on the leaves that makes them shine**. Harmless, no practical use for the team, easy to picture.
* **Hidden component (explanation 2):** the plant's **night cells**, tiny parts inside the leaves that do their work only in the dark and turn the energy into the anomalous output. They need **a long enough night** to finish their work. When the days are **very long**, the nights are too short, so the night cells cannot finish and the output that needs them falls, even though the plant collects more energy. The other output is made by the plant on its own and keeps rising.

| Abstract slot | Vignette 1 | Vignette 4 |
| :---- | :---- | :---- |
| Team / goal | Construction team; keep apartments warm | Farming team; grow enough food for the colony |
| Company | Bioenergy | Fieldbloom |
| Organism | One kind of organism | One kind of plant |
| E (4 levels) | Temperature: warm, cool, cold, freezing | Day length: short, medium, long, very long days |
| M | A gas in the air (more when colder) | Energy from sunlight (more when the days are longer) |
| Goal output | Heat | Edible seeds (yield) |
| Side output | Purple pigment | Silvery coating that makes the leaves shine |
| Hidden component | Algae inside the organism | Night cells inside the leaves |
| What the hidden component needs | Liquid water | A long enough night |
| Why it fails at the extreme | Freezing: water turns into ice | Very long days: the nights are too short |
| `anomaly` values | `heat` / `color` | `yield` / `shine` |

## **Notes on adaptation**

* **Revision (29 Nov 2026): soil water and root fungi replaced by day length and night cells.** The first version used soil water (dry, damp, wet, soaked) with root fungi that need air. Most readers know that waterlogged soil harms crops, so the yield anomaly would have seemed more natural than the shine anomaly (an imbalance between the two mirror versions), and "soaked soil, but more seeds" in the shine version would have gone against that prior knowledge. Lay readers have no comparable belief that very long days harm seeds or leaf shine, so both versions should be about equally plausible. The failure type (too little time in the dark to finish) is not used by any other story. The previous version is saved in `_image_backups/2026-11-29_before_v4_v5_balance/`.
* **What was dropped from the old story:** the decision-relevance manipulation (family plots vs. shared granary; permanent vs. trial fields), the revision-type manipulation, the "runs of bad seasons" evidence, planting density as the cause, the soil mineral, and all proper names (Soren-3, Dr. Lena, Vorath, sorite). As in vignettes 1-3, the plant and the planet have no names in participant-facing text.
* **What was kept:** the colony on an alien planet, a native plant that is safe to eat, the farming/food team, and "the plant turns something it collects into seeds; more of it, more yield".
* **Why day length works as E:** it is an environmental variable the team cannot control in open fields (high goal relevance, as with vignette 1's seasons), it has four easy-to-name levels, and the planet's year can plausibly have very long days. The setting sentence is "The length of the day changes a lot through the planet's year, so the days in the fields can be short, medium, long, or very long." The utility question refers to "the season with the longest days" (parallel to "coldest season").
* **Hidden component wording:** "Night cells are tiny parts inside the leaves that do their work only in the dark." The explanation says that during the night the night cells turn the extra energy into the output, so it is clear why a short night limits only that output. Real plants do have day-length (photoperiod) effects, but few lay readers know them, so this should not favor either mirror version.
* **Choice of side output (silvery leaf shine):** color is used by vignettes 1, 2 and 5, light by vignettes 3 and 6. A silvery coating that makes the leaves shine is visible, easy to draw at four levels and clearly useless for feeding people. It is something the plant actively "makes" from the energy, so needing the night cells is as plausible for the shine as for the seeds.
* **"Technology" vs. "crop":** vignette 1 asks about a "technology". Here the company recommends "its crop", and the utility and decision questions ask about "this crop". Wording is otherwise parallel.
* **Lab test:** the lab "grows the plant under lamps that copy four different day lengths" (vignette 1: "tests the sample at four different temperatures").
* **Open question 1:** "seeds" is the goal output's name throughout (the seeds are the food). If "seeds" sounds too small to feed a colony, "grain" or "edible seed heads" could be used, but they risk pointing to real Earth crops.
* **Open question 2:** the company name "Fieldbloom" is invented; check that it does not match a real company in the participant pool's region.
* **Figures:** img1 (planet) and img2 (complexity) are unchanged. All other pictures were redrawn for the revision; their specs are in `vignette4_images/FIGURE_SPECS.md`.

## **Design**

Three-factor between-participants design.

| Cond | Order | Complexity | Evidence | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Stage 5 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Evidence first | Low | Yield | Common planet | LC planet | Explanation 1 | Evidence-Yield | Explanation 2 |
| 2 | Evidence first | Low | Shine | Common planet | LC planet | Explanation 1 | Evidence-Shine | Explanation 2 |
| 3 | Evidence first | High | Yield | Common planet | HC planet | Explanation 1 | Evidence-Yield | Explanation 2 |
| 4 | Evidence first | High | Shine | Common planet | HC planet | Explanation 1 | Evidence-Shine | Explanation 2 |
| 5 | Elaboration first | Low | Yield | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Yield |
| 6 | Elaboration first | Low | Shine | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Shine |
| 7 | Elaboration first | High | Yield | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Yield |
| 8 | Elaboration first | High | Shine | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Shine |

In the question tables below, Pilot marks pilot-only questions and Main marks questions included in the main study. Alternative marks questions that are kept in this document as alternatives; they are not asked. All rating scales have 5 points.

The participant takes the role of a member of the farming team. Text in block quotes is a written message, shown as a speech bubble with its sender label (Fieldbloom's on the left in green with the company logo, the team's on the right in blue with a farmer's hat). A block quote labelled "Lab report" is shown as a report box instead. All other text is the narrator's. Figures are shown below the text. On the two explanation pages, Fieldbloom's message refers to its picture in the text with brief pointers such as "see the left side of the picture". The laboratory observations picture is shown inside the lab report; the line marked *Picture note* is shown as a caption directly below it, says how to read it, and does not count toward the page's reading time. In the lab report, the four day-length words are colored from pale yellow (short days) to deep orange (very long days).

Underlined parts are manipulated independently (50% per version).

Underlined text, which highlights the surprise, is displayed only half of the time. A participant sees either all of the underlined text (in the lab report and in the team's message to Fieldbloom) or none of it.

Underlined figure notes mark figures that have two versions, and the version shown is randomized.

In the pilot, each participant sees one of the two questions on the complexity of the plant's processes after Stage 3 (how simple or complex the plant is as a whole; how much more there is to know about how it works), chosen at random.

## **Randomization and timing (summary)**

Everything that is randomized, and the data column that records what was drawn:

| Randomized | Versions | Applies to | Data column |
| :---- | :---- | :---- | :---- |
| Condition (order × complexity × evidence) | 8 conditions | All participants | `cond`, `order`, `complexity`, `anomaly` (`yield` / `shine`) |
| Evidence figure | Table only; table with line graphs | All participants | `evidence_figure` |
| Surprise text (underlined) | Shown; hidden | Evidence-first conditions | `surprise_text` |
| Order of the two Stage 2 question blocks | 2 orders | All participants | `order_planet_blocks` |
| Order of the answer options of the team's goal question | 24 orders ("I don't remember" always last) | All participants | `team_goal_option_order` |
| Order of the two relevance questions | 2 orders | Pilot | `order_relevance` |
| Which question on the complexity of the plant's processes is shown after Stage 3 | 2 questions | Pilot | `organism_question` |
| Order of the two agree / disagree statements about the night cells explanation | 2 orders | Evidence-first conditions | `order_agree_statements` |
| Order of the complexity and utility blocks of the end evaluations (the source trust block always comes first) | 2 orders | All participants | `order_final_blocks` |

The condition, the evidence figure and the surprise text are crossed into 32 assignment cells that are filled in turn, so they stay balanced. Everything else is drawn separately for each participant, with every version equally likely. Nothing else is randomized: all other pages, questions and answer options keep the order of this document.

Reading time: the Continue button stays locked for 10 seconds on the instruction page. On each scenario page it stays locked for 1 second per 5 words of text, and for at least 10 seconds, with these exceptions. The lab report stays locked for 6 seconds more. Four pages have a set time, the same pages as in Vignette 1: the first page of Stage 3 (12 seconds), Fieldbloom's first message (25 seconds), the page where the team asks for the sample (5 seconds) and the night cells explanation (40 seconds). Word counts of these pages are close to Vignette 1's, so the same times are kept.

Open responses: each open-response question needs at least 50 characters. The final comments are optional.

Recorded timing: the time spent on every screen, and for every question the time of the first and of the last answer.

AI safeguards: same as Vignette 1 (see `explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md`).

## **Welcome screen (all conditions)**

Same as Vignette 1 (see `explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md`).

## **Informed consent (all conditions)**

Same as Vignette 1 (see `explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md`).

## **Instructions (all conditions)**

Same as Vignette 1 (see `explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md`).

## **Stage 1: Common planet introduction (all conditions)**

You are a member of a farming team. Your team is planning to grow food for humans living on an alien planet. The planet has water, air, soil, and **various kinds of plants**.

The planet and its plants have been studied for years, and science now understands them very well.

*Figure: vignette4\_img1\_planet\_scene.png*
![](vignette4_images/vignette4_img1_planet_scene.png)


## **Stage 2: Complexity manipulation (Factor 2\)**

### **Low-complexity condition (cond 1, 2, 5, 6\)**

Scientific findings show that **biological processes (the ways living things work) on this planet are usually simple**.

These processes usually involve a few chemical reactions and only a few factors matter for what happens.

**In science, these processes have been studied for years and are very well understood.**

*Figure: vignette4\_img2\_low\_complex.png*
![](vignette4_images/vignette4_img2_low_complex.png)


### **High-complexity condition (cond 3, 4, 7, 8\)**

Scientific findings show that **biological processes (the ways living things work) on this planet are usually complex**.

These processes usually involve many chemical reactions and several different factors influence what happens. The factors also affect each other in complicated ways. For example, the effect of one factor often changes when other factors change.

**Although complicated, these processes have been studied for years and are very well understood in science.**

*Figure: vignette4\_img2\_high\_complex.png*
![](vignette4_images/vignette4_img2_high_complex.png)


### **Stage 2 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Perceived complexity of biological processes | Overall, how simple or complex do you think the biological processes on this planet are? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Perceived complexity of biological processes | How many different factors do you think usually affect a biological process on this planet? (1 \= Very few; 5 \= Very many) |
| Pilot | Perceived complexity of biological processes | How much do you expect the effect of one factor to change when other factors change? (1 \= Not at all; 5 \= Very much) |
| Main | Perceived scientific understanding | How well does science understand the biological processes on this planet? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand which factors affect these processes? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand how these factors affect one another? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The two question blocks (perceived complexity, perceived scientific understanding) are shown in random order. The order of the questions within a block is fixed. In the main study each block has one question, so this randomizes the order of the two questions.

## **Stage 3: Explanation 1 (all conditions)**

Your team is planting fields to grow food on this planet. The length of the day changes a lot through the planet's year, so the days in the fields can be short, medium, long, or very long. Your team announces that it needs a crop that can **produce plenty of food for the people living there**.

A farming company called Fieldbloom recommends its crop, a kind of plant found on the planet. **Fieldbloom understands very well how this kind of plant works** because it has closely studied the plant.

Scientific findings suggest that the plant is as [simple / complex] as other life forms on the planet.

*[simple / complex]: "simple" in the low-complexity conditions (cond 1, 2, 5, 6\), "complex" in the high-complexity conditions (cond 3, 4, 7, 8\).*

*Page break*

Fieldbloom writes to your team to recommend its crop.

> **From Fieldbloom to your team**
>
> We saw that your team is looking for a crop that can feed the people on the planet. We recommend our crop.
>
> Our crop is a specific type of plant found on the planet.
>
> **The plant collects energy from sunlight in its leaves and uses it to produce edible seeds, which are the food your team would harvest. It also uses this energy to make a thin silvery coating that makes its leaves shine** (see the left side of the picture). The coating is harmless and has no other practical use.
>
> **The longer the day, the more hours of sunlight the leaves get** (see the right side of the picture). **So when the days are longer, the plant collects more energy. When it collects more energy, the plant produces more seeds and its leaves look shinier.**

*Figure: vignette4\_img3\_explanation1.png*
![](vignette4_images/vignette4_img3_explanation1.png)


### **Stage 3 potential measurements**

* Whether participants encode their team's goal.
* Whether participants recognize the company as knowledgeable.
* Whether participants understand the initial explanation, including the relationship between day length and the energy the plant collects.
* Whether participants use the explanation to expect more seeds and shinier leaves.
* Whether the planet's complexity framing carries over to this particular plant.

### **Stage 3 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Yield prediction (cond 1, 2, 3, 4 only) | Compared with when the days are **long**, how many **seeds** would you expect the plant to produce when the days are **very long**? (1 \= Many fewer seeds; 3 \= About the same number of seeds; 5 \= Many more seeds) |
| Main | Shine prediction (cond 1, 2, 3, 4 only) | Compared with when the days are **long**, how **shiny** would you expect the plant's leaves to look when the days are **very long**? (1 \= Much less shiny; 3 \= About as shiny; 5 \= Much shinier) |
| Main | Team's goal | What is your team's main reason for considering the crop? (To grow enough food for the people on the planet; To produce a silvery leaf coating; To study how the plant's leaves change their shine; To increase the energy the plant collects; I don't remember) |
| Pilot | Relevance of yield | How important is the number of **seeds** produced for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Relevance of shine | How important is how **shiny** the plant's leaves look for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Company knowledge | How well does the company understand how the plant works? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Complexity of the plant's processes | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Complexity of the plant's processes | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Pilot | Causal knowledge | In your own words, explain how the day length, the energy, the seeds, and the silvery coating are connected. (Open response) |
| Alternative | Alternative measure of causal knowledge: day length and energy | According to the company, what happens to the amount of energy the plant collects when the days get longer? (It collects less energy; It collects about the same amount of energy; It collects more energy; I don't remember) |
| Alternative | Alternative measure of causal knowledge: energy and outputs | According to the company, what does the plant produce with the energy? (Seeds only; Silvery coating only; Both seeds and silvery coating; I don't remember) |

Presentation order:

* The answer options of the team's goal question are shown in random order, except that "I don't remember" is always last.
* The two relevance questions (yield, shine) are shown in random order.
* Each participant sees one of the two questions on the complexity of the plant's processes (how simple or complex the plant is as a whole; how much more there is to know about how it works), chosen at random.

## **Stage 4, evidence-first conditions (cond 1, 2, 3, 4): Evidence**

Before deciding whether to grow the crop, your team wants to make sure that the plant can produce seeds as explained.

So you ask Fieldbloom for a sample of the plant.

Fieldbloom sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab grows the plant under lamps that copy four different day lengths. **During the tests, the plant collects more energy when the days are longer, just as on the planet.**

### **High-goal-relevance condition (yield anomaly, cond 1, 3\)**

> **Lab report from your team's lab**
>
> From short to medium to long days, the plant produces more seeds and its leaves look shinier<ins>, as expected</ins>.
>
> From long to very long days, the plant:
>
> * has leaves that look even shinier<ins>, as expected</ins>.
> * produces FEWER seeds than when the days are long. <ins>This is unexpected, because the plant is collecting more energy to use.</ins>
>
> *Figure: vignette4\_img4\_evidence\_yield\_anomaly.png* or *vignette4\_img4\_evidence\_yield\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette4_images/vignette4_img4_evidence_yield_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from short days on the left to very long days on the right. More yellow sparks mean more energy collected, more silvery sparkles mean shinier leaves, and more golden seeds mean more seeds.*


### **Low-goal-relevance condition (shine anomaly, cond 2, 4\)**

> **Lab report from your team's lab**
>
> From short to medium to long days, the plant produces more seeds and its leaves look shinier<ins>, as expected</ins>.
>
> From long to very long days, the plant:
>
> * produces even more seeds<ins>, as expected</ins>.
> * has leaves that look LESS shiny than when the days are long. <ins>This is unexpected, because the plant is collecting more energy to use.</ins>
>
> *Figure: vignette4\_img4\_evidence\_shine\_anomaly.png* or *vignette4\_img4\_evidence\_shine\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette4_images/vignette4_img4_evidence_shine_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from short days on the left to very long days on the right. More yellow sparks mean more energy collected, more silvery sparkles mean shinier leaves, and more golden seeds mean more seeds.*


### **Stage 4 potential measurements (evidence-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 4 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Observed yield | How many seeds did the plant produce when the days were very long, compared with when they were long? (Fewer seeds; About the same number of seeds; More seeds; I don't remember) |
| Main | Observed shine | How shiny did the plant's leaves look when the days were very long, compared with when they were long? (Less shiny; About as shiny; Shinier; I don't remember) |
| Pilot | Inquiry | Would you ask Fieldbloom to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Energy collected | How much energy did the plant collect when the days were very long, compared with when they were long? (Less energy; About the same amount of energy; More energy; I don't remember) |
| Pilot | Anomaly relevance, yield anomaly version (cond 1, 3\) | The plant produces fewer seeds when the days are very long. How much does this matter for your team's goal of growing enough food for the people on the planet? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, shine anomaly version (cond 2, 4\) | The plant's leaves look less shiny when the days are very long. How much does this matter for your team's goal of growing enough food for the people on the planet? (1 \= Not at all; 5 \= Very much) |

## **Stage 5, evidence-first conditions (cond 1, 2, 3, 4): Elaboration (explanation 2)**

Your team decides to ask Fieldbloom about the test.

### **High-goal-relevance condition (yield anomaly, cond 1, 3\)**

> **From your team to Fieldbloom**
>
> We tested the sample. When the days were very long, the plant produced fewer seeds than when the days were long. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Fieldbloom replies.

> **From Fieldbloom to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The plant can produce seeds only with the help of its night cells.** Night cells are tiny parts inside the leaves that do their work only in the dark.
>
> **The night cells need a long enough night to finish their work.** When the night is long enough, the extra energy lets the plant produce more seeds. When the night is too short, the night cells cannot finish their work, and the plant produces fewer seeds.
>
> As the days get longer, the plant collects more energy, and during the night the night cells turn the extra energy into more seeds (see the left side of the picture).
>
> **But when the days are very long, the nights are too short. As a result, the night cells cannot finish their work, and the plant produces fewer seeds**, even though it collects more energy (see the right side of the picture).
>
> **The plant makes the silvery coating on its own, without the night cells.** So its leaves keep looking shinier as the days get longer.

*Figure: vignette4\_img5\_explanation2\_yield\_anomaly.png*
![](vignette4_images/vignette4_img5_explanation2_yield_anomaly.png)


### **Low-goal-relevance condition (shine anomaly, cond 2, 4\)**

> **From your team to Fieldbloom**
>
> We tested the sample. When the days were very long, the plant's leaves looked less shiny than when the days were long. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Fieldbloom replies.

> **From Fieldbloom to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The plant can make the silvery coating only with the help of its night cells.** Night cells are tiny parts inside the leaves that do their work only in the dark.
>
> **The night cells need a long enough night to finish their work.** When the night is long enough, the extra energy lets the plant make more silvery coating. When the night is too short, the night cells cannot finish their work, and the plant makes less silvery coating.
>
> As the days get longer, the plant collects more energy, and during the night the night cells turn the extra energy into more silvery coating (see the left side of the picture).
>
> **But when the days are very long, the nights are too short. As a result, the night cells cannot finish their work, and the plant makes less silvery coating**, even though it collects more energy (see the right side of the picture).
>
> **The plant produces seeds on its own, without the night cells.** So it keeps producing more seeds as the days get longer.

*Figure: vignette4\_img5\_explanation2\_shine\_anomaly.png*
![](vignette4_images/vignette4_img5_explanation2_shine_anomaly.png)


### **Stage 5 potential measurements (evidence-first)**

* Whether participants understand why the one output decreases.
* Whether participants think that the company knew the mechanism in advance.

### **Stage 5 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Causal knowledge: dependence on the night cells | Which of these can the plant produce only with the help of the night cells? (Seeds only; Silvery coating only; Both seeds and silvery coating; Neither seeds nor silvery coating; I don't remember) |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the crop, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how many seeds this plant produces? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would this crop feed the people on the planet in the season with the longest days? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this crop for feeding the people on the planet? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team grow this crop? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the night cells explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the night cells are the real reason for the test results when the days were very long? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company's explanation about the night cells is a reasonable addition to its first message. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company seems to be making excuses for the test results. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 1 counterfactual evaluations | Should the company have mentioned the night cells in its first message? (1 \= Definitely not; 5 \= Definitely yes) |
| Main | Further measure: explanation 1 counterfactual evaluations | How acceptable was it for the company to leave the night cells out of its first message? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Pilot | Causal knowledge: explain the decrease, yield anomaly version (cond 1, 3\) | Why does the plant produce fewer seeds when the days are very long, even though it collects more energy? (Open response) |
| Pilot | Causal knowledge: explain the decrease, shine anomaly version (cond 2, 4\) | Why do the plant's leaves look less shiny when the days are very long, even though the plant collects more energy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, yield anomaly version (cond 1, 3\) | Why do the plant's leaves keep looking shinier when the days are very long? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, shine anomaly version (cond 2, 4\) | Why does the plant keep producing more seeds when the days are very long? (Open response) |
| Pilot | Knowledge check | How likely is it that the company already knew about the night cells when it sent its first message? (1 \= Very unlikely; 5 \= Very likely) |
| Alternative | Alternative measure of causal knowledge: length of the night | According to the company, what happens to the nights when the days are very long? (The nights are shorter; The nights are about as long; The nights are longer; I don't remember) |
| Alternative | Alternative measure of causal knowledge: night cells | According to the company, what happens to the night cells when the night is too short? (They cannot finish their work; They work about as well; They work better; I don't remember) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, except as noted below, so the decision question comes after these three blocks.
* The two statements that participants rate their agreement with ("a reasonable addition to its first message"; "making excuses for the test results") are shown in random order.

## **Stage 4, elaboration-first conditions (cond 5, 6, 7, 8): Elaboration (explanation 2)**

Fieldbloom's message continues.

### **High-goal-relevance condition (yield anomaly, cond 5, 7\)**

> **From Fieldbloom to your team (continued)**
>
> **The plant can produce seeds only with the help of its night cells.** Night cells are tiny parts inside the leaves that do their work only in the dark.
>
> **The night cells need a long enough night to finish their work.** When the night is long enough, the extra energy lets the plant produce more seeds. When the night is too short, the night cells cannot finish their work, and the plant produces fewer seeds.
>
> As the days get longer, the plant collects more energy, and during the night the night cells turn the extra energy into more seeds (see the left side of the picture).
>
> **But when the days are very long, the nights are too short. As a result, the night cells cannot finish their work, and the plant produces fewer seeds**, even though it collects more energy (see the right side of the picture).
>
> **The plant makes the silvery coating on its own, without the night cells.** So its leaves keep looking shinier as the days get longer.

*Figure: vignette4\_img5\_explanation2\_yield\_anomaly.png*
![](vignette4_images/vignette4_img5_explanation2_yield_anomaly.png)


### **Low-goal-relevance condition (shine anomaly, cond 6, 8\)**

> **From Fieldbloom to your team (continued)**
>
> **The plant can make the silvery coating only with the help of its night cells.** Night cells are tiny parts inside the leaves that do their work only in the dark.
>
> **The night cells need a long enough night to finish their work.** When the night is long enough, the extra energy lets the plant make more silvery coating. When the night is too short, the night cells cannot finish their work, and the plant makes less silvery coating.
>
> As the days get longer, the plant collects more energy, and during the night the night cells turn the extra energy into more silvery coating (see the left side of the picture).
>
> **But when the days are very long, the nights are too short. As a result, the night cells cannot finish their work, and the plant makes less silvery coating**, even though it collects more energy (see the right side of the picture).
>
> **The plant produces seeds on its own, without the night cells.** So it keeps producing more seeds as the days get longer.

*Figure: vignette4\_img5\_explanation2\_shine\_anomaly.png*
![](vignette4_images/vignette4_img5_explanation2_shine_anomaly.png)


### **Stage 4 potential measurements (elaboration-first)**

* Whether participants understand the additional mechanism.
* Whether participants anticipate the later pattern.

### **Stage 4 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Yield prediction | Compared with when the days are **long**, how many **seeds** would you expect the plant to produce when the days are **very long**? (1 \= Many fewer seeds; 3 \= About the same number of seeds; 5 \= Many more seeds) |
| Main | Shine prediction | Compared with when the days are **long**, how **shiny** would you expect the plant's leaves to look when the days are **very long**? (1 \= Much less shiny; 3 \= About as shiny; 5 \= Much shinier) |
| Main | Causal knowledge: dependence on the night cells | Which of these can the plant produce only with the help of the night cells? (Seeds only; Silvery coating only; Both seeds and silvery coating; Neither seeds nor silvery coating; I don't remember) |
| Pilot | Causal knowledge: explain the decrease, yield anomaly version (cond 5, 7\) | Why does the plant produce fewer seeds when the days are very long, even though it collects more energy? (Open response) |
| Pilot | Causal knowledge: explain the decrease, shine anomaly version (cond 6, 8\) | Why do the plant's leaves look less shiny when the days are very long, even though the plant collects more energy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, yield anomaly version (cond 5, 7\) | Why do the plant's leaves keep looking shinier when the days are very long? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, shine anomaly version (cond 6, 8\) | Why does the plant keep producing more seeds when the days are very long? (Open response) |
| Alternative | Alternative measure of causal knowledge: length of the night | According to the company, what happens to the nights when the days are very long? (The nights are shorter; The nights are about as long; The nights are longer; I don't remember) |
| Alternative | Alternative measure of causal knowledge: night cells | According to the company, what happens to the night cells when the night is too short? (They cannot finish their work; They work about as well; They work better; I don't remember) |

## **Stage 5, elaboration-first conditions (cond 5, 6, 7, 8): Evidence**

Before deciding whether to grow the crop, your team wants to make sure that the plant can produce seeds as explained.

So you ask Fieldbloom for a sample of the plant.

Fieldbloom sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab grows the plant under lamps that copy four different day lengths. **During the tests, the plant collects more energy when the days are longer, just as on the planet.**

### **High-goal-relevance condition (yield anomaly, cond 5, 7\)**

> **Lab report from your team's lab**
>
> From short to medium to long days, the plant produces more seeds and its leaves look shinier.
>
> From long to very long days, the plant:
>
> * has leaves that look even shinier.
> * produces FEWER seeds than when the days are long.
>
> *Figure: vignette4\_img4\_evidence\_yield\_anomaly.png* or *vignette4\_img4\_evidence\_yield\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette4_images/vignette4_img4_evidence_yield_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from short days on the left to very long days on the right. More yellow sparks mean more energy collected, more silvery sparkles mean shinier leaves, and more golden seeds mean more seeds.*


### **Low-goal-relevance condition (shine anomaly, cond 6, 8\)**

> **Lab report from your team's lab**
>
> From short to medium to long days, the plant produces more seeds and its leaves look shinier.
>
> From long to very long days, the plant:
>
> * produces even more seeds.
> * has leaves that look LESS shiny than when the days are long.
>
> *Figure: vignette4\_img4\_evidence\_shine\_anomaly.png* or *vignette4\_img4\_evidence\_shine\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette4_images/vignette4_img4_evidence_shine_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from short days on the left to very long days on the right. More yellow sparks mean more energy collected, more silvery sparkles mean shinier leaves, and more golden seeds mean more seeds.*


### **Stage 5 potential measurements (elaboration-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 5 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the crop, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how many seeds this plant produces? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would this crop feed the people on the planet in the season with the longest days? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this crop for feeding the people on the planet? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team grow this crop? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the night cells explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the night cells are the real reason for the test results when the days were very long? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the company's explanation about the night cells is true? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 1 counterfactual evaluations | How necessary was it for the company to add its explanation about the night cells? (1 \= Not at all necessary; 5 \= Absolutely necessary) |
| Main | Further measure: explanation 1 counterfactual evaluations | Suppose the company had not mentioned the night cells. How acceptable would that have been? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Main | Observed yield | How many seeds did the plant produce when the days were very long, compared with when they were long? (Fewer seeds; About the same number of seeds; More seeds; I don't remember) |
| Main | Observed shine | How shiny did the plant's leaves look when the days were very long, compared with when they were long? (Less shiny; About as shiny; Shinier; I don't remember) |
| Pilot | Inquiry | Would you ask Fieldbloom to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Energy collected | How much energy did the plant collect when the days were very long, compared with when they were long? (Less energy; About the same amount of energy; More energy; I don't remember) |
| Pilot | Anomaly relevance, yield anomaly version (cond 5, 7\) | The plant produces fewer seeds when the days are very long. How much does this matter for your team's goal of growing enough food for the people on the planet? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, shine anomaly version (cond 6, 8\) | The plant's leaves look less shiny when the days are very long. How much does this matter for your team's goal of growing enough food for the people on the planet? (1 \= Not at all; 5 \= Very much) |
| Pilot | Company knowledge | How well does the company understand how the plant works? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, so the decision question comes after these three blocks.

## **Final comments (all conditions)**

Same as Vignette 1 (see `explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md`).

## **Debrief (all conditions)**

**You have completed the study**

Thank you for taking part. The planet, the plant and the company in the scenario are fictional.

We are studying how people think about explanations of how things work, and how they judge the people who give those explanations.
