# **Explanation revision vignette script — Vignette 2: Alien construction material (message version)**

## **Story summary**

* **Domain:** a natural building material, a kind of fibrous rock found on an alien planet.
* **Role:** a member of a construction team building bridges and buildings on the planet.
* **Company:** Geomaterials, a materials company (the pictures label it "Materials company").
* **E (environment):** temperature, at four levels in order: Cool, Mild, Moderately warm, Very warm (getting warmer).
* **M (mediator):** the material's fibers tighten and move closer together as it gets warmer.
* **Goal output:** strength (how much weight the material can bear).
* **Side output:** how deeply green the material looks (the green pigment particles on the fibers move closer together). The structures will be covered, so the color has no practical use for the team.
* **Hidden component (explanation 2):** tiny crystals between the fibers that must keep their form to work. At very warm temperatures the heat makes the crystals change form, so the output that depends on them drops even though the fibers keep tightening. Strength anomaly: the crystals help the fibers share weight. Color anomaly: the crystals help the pigment keep its green color.

| Abstract slot | Vignette 1 (Bioenergy) | Vignette 2 (Geomaterials) |
| :---- | :---- | :---- |
| E, direction of change | Temperature, getting colder (warm, cool, cold, freezing) | Temperature, getting warmer (cool, mild, moderately warm, very warm) |
| M | Gas available to the organism | Fibers tighten and move closer together |
| Goal output | Heat | Strength (weight the material can bear) |
| Side output | Purple pigment (organism looks purple) | Green pigment (material looks more deeply green) |
| Hidden component | Algae | Tiny crystals that must keep their form |
| Why it fails at level 4 | Water freezes, too little liquid water for the algae | Very warm temperatures make the crystals change form |
| `anomaly` values | `heat` / `color` | `strength` / `color` |

## **Notes on adaptation**

* **Revision (29 Nov 2026): the material is now a natural rock, and the protein is now tiny crystals.** The docx describes the material as "a hard material produced by a small organism on the planet". A building material made by living things read as unpleasant, so the material is now a kind of fibrous rock found on the planet, and the company is renamed Geomaterials. A protein does not fit a rock, so the hidden component is now tiny crystals between the fibers that change form when it is very warm. Crystals are as plausibly linked to strength as to color, so the two mirror versions stay balanced. Fibers, pigment, temperature and all outputs are unchanged. The previous version is in `_image_backups/2026-11-29_before_v2_rock/`.
* Source: the first (current) part of `alien-construction.docx`. The "pure text" part is an older wording (a "network of connected fibers" whose connections tighten, and a protein that "holds the fibers together"); it was ignored. The current version's mechanism (fibers tighten and move closer together; pigment particles attached to the fibers move closer together; a protein that helps spread weight across the fibers, or helps the pigment keep its color) is kept.
* Recast into Vignette 1's message format: the participant is "a member of a construction team"; the company is named **Geomaterials** (originally Geomaterials, parallel to "Bioenergy"; renamed for the rock version); the company's explanations are messages in quote blocks; the evidence is a lab report from the team's own lab; the team asks the company in its own message.
* The source's role sentence ("Scientists are planning bridges and buildings") was replaced by Vignette 1's role sentence. The source's "Some small organisms on the planet produce hard substances that can be used as building materials" became "Some of these rocks are made of hard fibers that can be used for building" in Stage 1 (see the revision note above).
* Stage 2 says "the processes inside these materials (the ways these materials get their properties)" in place of "biological processes (the ways living things work)". The source says "the properties of these materials usually depend on simple / complex processes". The Stage 2 questions were reworded to match.
* The source's low-complexity text says the factors "affect each other in only a few simple ways"; the high-complexity text says "many complicated ways". Vignette 1's wording ("only a few factors matter"; "the effect of one factor often changes when other factors change") was used instead, for cross-story parallelism.
* The four temperature levels are introduced in Stage 3 as four seasons ("cool, mild, moderately warm, and very warm"), parallel to Vignette 1's four seasons. The source does not name the levels in the text (the pictures do).
* Explanation 1 picture: the temperature and the fibers are on the left and the two outputs are on the right. This is the reverse of Vignette 1's picture, so the pointers are "see the right side of the picture" for the outputs and "see the left side of the picture" for temperature and fibers.
* The source says the fibers tighten "as the surrounding temperature rises". In the explanation 2 messages, the very-warm failure is phrased "the heat makes the crystals change form" (the source's protein version: "at very warm temperatures, the protein loses its shape").
* The crystals are introduced as "tiny grains that sit between the fibers", parallel to Vignette 1's one-sentence gloss of algae.
* The lab report's anchor sentence ("During the tests, the fibers tighten and move closer together as it gets warmer, just as the company described") follows the source ("the fibers tighten more at higher temperatures, as the company described").
* Surprise text: "This is unexpected, because the fibers are even tighter." The source says "because its fibers have tightened further".
* Lab report temperature-word colors (suggested): cool in light blue, mild in yellow, moderately warm in orange, very warm in red.
* Team goal distractor "To make the fibers tighter" replaces Vignette 1's "To increase the amount of gas in the air" (both name the mediator).
* Data columns: `anomaly` takes the values `strength` / `color`; `organism_question` was renamed `material_question`.

Open questions for the researchers:

1. **The evidence pictures have no mediator row.** Vignette 1's evidence picture has a "Gas available" row; Vignette 2's has only "Weight supported" and "Material color" (no fiber row). So the picture does not show the fibers tightening, and only the text says it. Should a "Fiber tightness" row be added (to both evidence pictures and to the line-graph versions)? The picture note is written for the pictures as they are.
2. **The Very warm cells.** In `vignette2_img4_evidence_strength_anomaly.png`, the very warm stack has fewer weights than moderately warm, but about as many as mild. In `vignette2_img4_evidence_color_anomaly.png`, the very warm block is about as light as mild. Both drops are large. Vignette 1's drop is the same size (freezing heat = cool heat), so this is probably fine.
3. **The weight blocks are grey.** In the evidence pictures, the blocks under the weights are grey rather than green. This is fine for reading, but they could be green to show that it is the same material.
4. **The explanation 2 pictures do not show the fibers getting tighter.** In both, the "Fibers tighten" panels for moderately warm and very warm look the same. The text says that at very warm temperatures the fibers are even tighter.
5. **Planet picture (redrawn 29 Nov 2026).** The docx planet picture showed an organism turning into the material and green, uncovered bridges and buildings (which contradicted "the structures will be covered"). It was redrawn with a rock-to-block inset and grey-clad structures.
6. **The company's name is not in the pictures.** The pictures say "Materials company", not "Geomaterials". Check whether Vignette 1's pictures name "Bioenergy", for consistency.
7. **The line-graph versions of the evidence figure do not exist yet.** Specs are in `vignette2_images/FIGURE_SPECS.md`.

## **Design**

Three-factor between-participants design.

| Cond | Order | Complexity | Evidence | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Stage 5 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Evidence first | Low | Strength | Common planet | LC planet | Explanation 1 | Evidence-Strength | Explanation 2 |
| 2 | Evidence first | Low | Color | Common planet | LC planet | Explanation 1 | Evidence-Color | Explanation 2 |
| 3 | Evidence first | High | Strength | Common planet | HC planet | Explanation 1 | Evidence-Strength | Explanation 2 |
| 4 | Evidence first | High | Color | Common planet | HC planet | Explanation 1 | Evidence-Color | Explanation 2 |
| 5 | Elaboration first | Low | Strength | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Strength |
| 6 | Elaboration first | Low | Color | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Color |
| 7 | Elaboration first | High | Strength | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Strength |
| 8 | Elaboration first | High | Color | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Color |

In the question tables below, Pilot marks pilot-only questions and Main marks questions included in the main study. Alternative marks questions that are kept in this document as alternatives; they are not asked. All rating scales have 5 points.

The participant takes the role of a member of the construction team. Text in block quotes is a written message, shown as a speech bubble with its sender label (Geomaterials' on the left in green with the company logo, the team's on the right in blue with a hard hat). A block quote labelled "Lab report" is shown as a report box instead. All other text is the narrator's. Figures are shown below the text. On the two explanation pages, Geomaterials' message refers to its picture in the text with brief pointers such as "see the left side of the picture". The laboratory observations picture is shown inside the lab report; the line marked *Picture note* is shown as a caption directly below it, says how to read it, and does not count toward the page's reading time. In the lab report, the four temperature words are colored: cool in light blue, mild in yellow, moderately warm in orange and very warm in red.

Underlined parts are manipulated independently (50% per version).

Underlined text, which highlights the surprise, is displayed only half of the time. A participant sees either all of the underlined text (in the lab report and in the team's message to Geomaterials) or none of it.

Underlined figure notes mark figures that have two versions, and the version shown is randomized.

In the pilot, each participant sees one of the two questions on the complexity of the material's processes after Stage 3 (how simple or complex the material is as a whole; how much more there is to know about how it works), chosen at random.

## **Randomization and timing (summary)**

Everything that is randomized, and the data column that records what was drawn:

| Randomized | Versions | Applies to | Data column |
| :---- | :---- | :---- | :---- |
| Condition (order × complexity × evidence) | 8 conditions | All participants | `cond`, `order`, `complexity`, `anomaly` (`strength` / `color`) |
| Evidence figure | Table only; table with line graphs | All participants | `evidence_figure` |
| Surprise text (underlined) | Shown; hidden | Evidence-first conditions | `surprise_text` |
| Order of the two Stage 2 question blocks | 2 orders | All participants | `order_planet_blocks` |
| Order of the answer options of the team's goal question | 24 orders ("I don't remember" always last) | All participants | `team_goal_option_order` |
| Order of the two relevance questions | 2 orders | Pilot | `order_relevance` |
| Which question on the complexity of the material's processes is shown after Stage 3 | 2 questions | Pilot | `material_question` |
| Order of the two agree / disagree statements about the crystals explanation | 2 orders | Evidence-first conditions | `order_agree_statements` |
| Order of the complexity and utility blocks of the end evaluations (the source trust block always comes first) | 2 orders | All participants | `order_final_blocks` |

The condition, the evidence figure and the surprise text are crossed into 32 assignment cells that are filled in turn, so they stay balanced. Everything else is drawn separately for each participant, with every version equally likely. Nothing else is randomized: all other pages, questions and answer options keep the order of this document.

Reading time: the Continue button stays locked for 10 seconds on the instruction page. On each scenario page it stays locked for 1 second per 5 words of text, and for at least 10 seconds, with these exceptions. The lab report stays locked for 6 seconds more. Four pages have a set time, the same pages as in Vignette 1: the first page of Stage 3 (12 seconds), Geomaterials' first message (25 seconds), the page where the team asks for the sample (5 seconds) and the crystals explanation (40 seconds; Vignette 1's algae explanation).

Open responses: each open-response question needs at least 50 characters. The final comments are optional.

Recorded timing: the time spent on every screen, and for every question the time of the first and of the last answer.

AI safeguards: Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Welcome screen (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Informed consent (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Instructions (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Stage 1: Common planet introduction (all conditions)**

You are a member of a construction team. Your team is planning to create a place for humans to live on an alien planet. The planet has water, air, and **many kinds of rock**. Some of these rocks are made of **hard fibers that can be used for building**.

The planet, its rocks and these materials have been studied for years, and science now understands them very well.

*Figure: vignette2\_img1\_planet\_scene.png*
![](vignette2_images/vignette2_img1_planet_scene.png)

## **Stage 2: Complexity manipulation (Factor 2\)**

### **Low-complexity condition (cond 1, 2, 5, 6\)**

Scientific findings show that **the processes inside these materials (the ways these materials get their properties) are usually simple**.

These processes usually involve a few components and only a few factors matter for what happens.

**In science, these processes have been studied for years and are very well understood.**

*Figure: vignette2\_img2\_low\_complex.png*
![](vignette2_images/vignette2_img2_low_complex.png)

### **High-complexity condition (cond 3, 4, 7, 8\)**

Scientific findings show that **the processes inside these materials (the ways these materials get their properties) are usually complex**.

These processes usually involve many components and several different factors influence what happens. The factors also affect each other in complicated ways. For example, the effect of one factor often changes when other factors change.

**Although complicated, these processes have been studied for years and are very well understood in science.**

*Figure: vignette2\_img2\_high\_complex.png*
![](vignette2_images/vignette2_img2_high_complex.png)

### **Stage 2 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Perceived complexity of material processes | Overall, how simple or complex do you think the processes inside the materials on this planet are? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Perceived complexity of material processes | How many different factors do you think usually affect a process inside these materials? (1 \= Very few; 5 \= Very many) |
| Pilot | Perceived complexity of material processes | How much do you expect the effect of one factor to change when other factors change? (1 \= Not at all; 5 \= Very much) |
| Main | Perceived scientific understanding | How well does science understand the processes inside the materials on this planet? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand which factors affect these processes? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand how these factors affect one another? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The two question blocks (perceived complexity, perceived scientific understanding) are shown in random order. The order of the questions within a block is fixed. In the main study each block has one question, so this randomizes the order of the two questions.

## **Stage 3: Explanation 1 (all conditions)**

Your team is building bridges and buildings on this planet. The planet has four seasons: cool, mild, moderately warm, and very warm. Your team announces that it needs a building material that can **bear the weight of bridges and buildings**.

A materials company called Geomaterials recommends its building material, a kind of rock found on the planet. **Geomaterials understands very well how this material works** because it has closely studied the material.

Scientific findings suggest that the material is as [simple / complex] as other materials on the planet.

*[simple / complex]: "simple" in the low-complexity conditions (cond 1, 2, 5, 6\), "complex" in the high-complexity conditions (cond 3, 4, 7, 8\).*

*Page break*

Geomaterials writes to your team to recommend its material.

> **From Geomaterials to your team**
>
> We saw that your team is looking for a material that can bear the weight of bridges and buildings. We recommend our material.
>
> Our material is a specific type of rock found on the planet.
>
> The material contains fibers with small particles of a green substance called a pigment attached to them. **The fibers allow the material to bear weight. The pigment makes the material look green** (see the right side of the picture). The pigment does not add to the material's strength. Your structures will be covered, so how the material looks has no practical use for your team.
>
> **When the temperature rises, the fibers tighten and move closer together** (see the left side of the picture). **So in warmer weather, the fibers are tighter. When the fibers are tighter, the material can bear more weight and looks more deeply green**, because the pigment particles are also closer together.

*Figure: vignette2\_img3\_explanation1.png*
![](vignette2_images/vignette2_img3_explanation1.png)

### **Stage 3 potential measurements**

* Whether participants encode their team's goal.
* Whether participants recognize the company as knowledgeable.
* Whether participants understand the initial explanation, including the relationship between the temperature and the fibers.
* Whether participants use the explanation to expect increasing strength and a more deeply green material.
* Whether the planet's complexity framing carries over to this particular material.

### **Stage 3 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Strength prediction (cond 1, 2, 3, 4 only) | Compared with when it is **moderately warm**, how much **weight** would you expect the material to bear when it is **very warm**? (1 \= Much less weight; 3 \= About the same amount of weight; 5 \= Much more weight) |
| Main | Color prediction (cond 1, 2, 3, 4 only) | Compared with when it is **moderately warm**, how deeply **green** would you expect the material to look when it is **very warm**? (1 \= Much less green; 3 \= About as green; 5 \= Much more green) |
| Main | Team's goal | What is your team's main reason for considering the material? (To bear the weight of bridges and buildings; To produce green pigment; To study how the material changes color; To make the fibers tighter; I don't remember) |
| Pilot | Relevance of strength | How important is how much **weight** the material can bear for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Relevance of color | How important is how deeply **green** the material looks for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Company knowledge | How well does the company understand how the material works? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Complexity of the material's processes | Thinking about this material as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Complexity of the material's processes | Besides what the company has said, how much more do you think there is to know about how this material works? (1 \= Nothing more; 5 \= A great deal more) |
| Pilot | Causal knowledge | In your own words, explain how the temperature, the fibers, the strength, and the green color are connected. (Open response) |
| Alternative | Alternative measure of causal knowledge: temperature and fibers | According to the company, what happens to the fibers when the temperature rises? (They loosen and move apart; They stay about the same; They tighten and move closer together; I don't remember) |
| Alternative | Alternative measure of causal knowledge: fibers and outputs | According to the company, what do tighter fibers lead to? (Greater strength only; A deeper green color only; Both greater strength and a deeper green color; I don't remember) |

Presentation order:

* The answer options of the team's goal question are shown in random order, except that "I don't remember" is always last.
* The two relevance questions (strength, color) are shown in random order.
* Each participant sees one of the two questions on the complexity of the material's processes (how simple or complex the material is as a whole; how much more there is to know about how it works), chosen at random.

## **Stage 4, evidence-first conditions (cond 1, 2, 3, 4): Evidence**

Before deciding whether to use the material, your team wants to make sure that the material can bear weight as explained.

So you ask Geomaterials for a sample of the material.

Geomaterials sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab tests the sample at four different temperatures. **During the tests, the fibers tighten and move closer together as it gets warmer, just as the company described.**

### **High-goal-relevance condition (strength anomaly, cond 1, 3\)**

> **Lab report from your team's lab**
>
> From cool to mild to moderately warm, the material bears more weight and looks more deeply green<ins>, as expected</ins>.
>
> From moderately warm to very warm, the material:
>
> * looks even more deeply green<ins>, as expected</ins>.
> * bears LESS weight than when it is moderately warm. <ins>This is unexpected, because the fibers are even tighter.</ins>
>
> *Figure: vignette2\_img4\_evidence\_strength\_anomaly.png* or *vignette2\_img4\_evidence\_strength\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
>
> ![](vignette2_images/vignette2_img4_evidence_strength_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from cool on the left to very warm on the right. More weights mean the material can bear more weight, and a darker green block means the material looks more deeply green.*

### **Low-goal-relevance condition (color anomaly, cond 2, 4\)**

> **Lab report from your team's lab**
>
> From cool to mild to moderately warm, the material bears more weight and looks more deeply green<ins>, as expected</ins>.
>
> From moderately warm to very warm, the material:
>
> * bears even more weight<ins>, as expected</ins>.
> * looks LESS deeply green than when it is moderately warm. <ins>This is unexpected, because the fibers are even tighter.</ins>
>
> *Figure: vignette2\_img4\_evidence\_color\_anomaly.png* or *vignette2\_img4\_evidence\_color\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
>
> ![](vignette2_images/vignette2_img4_evidence_color_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from cool on the left to very warm on the right. More weights mean the material can bear more weight, and a darker green block means the material looks more deeply green.*

### **Stage 4 potential measurements (evidence-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 4 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Observed strength | How much weight did the material bear when it was very warm, compared with when it was moderately warm? (Less weight; About the same amount of weight; More weight; I don't remember) |
| Main | Observed color | How deeply green did the material look when it was very warm, compared with when it was moderately warm? (Less green; About as green; More green; I don't remember) |
| Pilot | Inquiry | Would you ask Geomaterials to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Fiber tightness | How tight were the fibers when it was very warm, compared with when it was moderately warm? (Less tight; About as tight; Tighter; I don't remember) |
| Pilot | Anomaly relevance, strength anomaly version (cond 1, 3\) | The material bears less weight when it is very warm. How much does this matter for your team's goal of bearing the weight of bridges and buildings? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, color anomaly version (cond 2, 4\) | The material looks less deeply green when it is very warm. How much does this matter for your team's goal of bearing the weight of bridges and buildings? (1 \= Not at all; 5 \= Very much) |

## **Stage 5, evidence-first conditions (cond 1, 2, 3, 4): Elaboration (explanation 2)**

Your team decides to ask Geomaterials about the test.

### **High-goal-relevance condition (strength anomaly, cond 1, 3\)**

> **From your team to Geomaterials**
>
> We tested the sample. When it was very warm, the material bore less weight than when it was moderately warm. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Geomaterials replies.

> **From Geomaterials to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The fibers can share the weight placed on the material only with the help of tiny crystals.** The crystals are tiny grains that sit between the fibers.
>
> **The crystals need to keep their form to work.** When the crystals keep their form, tighter fibers share the weight better, so the material bears more weight. When the crystals change form, the fibers cannot share the weight as well, and the material bears less weight.
>
> As it gets warmer, the fibers tighten and move closer together. When it is moderately warm, the crystals keep their form, and the tighter fibers let the material bear more weight (see the left side of the picture).
>
> **But when it is very warm, the heat makes the crystals change form. As a result, the fibers cannot share the weight as well, and the material bears less weight**, even though the fibers are even tighter (see the right side of the picture).
>
> **The pigment keeps its green color on its own, without the crystals.** As the fibers move closer together, the pigment particles also move closer together. So the material keeps looking more deeply green as it gets warmer.

*Figure: vignette2\_img5\_explanation2\_strength\_anomaly.png*
![](vignette2_images/vignette2_img5_explanation2_strength_anomaly.png)

### **Low-goal-relevance condition (color anomaly, cond 2, 4\)**

> **From your team to Geomaterials**
>
> We tested the sample. When it was very warm, the material looked less deeply green than when it was moderately warm. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Geomaterials replies.

> **From Geomaterials to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The pigment can keep its green color only with the help of tiny crystals.** The crystals are tiny grains that sit between the fibers.
>
> **The crystals need to keep their form to work.** When the crystals keep their form, the pigment particles keep their green color, so particles that are closer together make the material look more deeply green. When the crystals change form, the pigment particles lose some of their color, and the material looks less deeply green.
>
> As it gets warmer, the fibers tighten and bring the pigment particles closer together. When it is moderately warm, the crystals keep their form, and the closer pigment particles make the material look more deeply green (see the left side of the picture).
>
> **But when it is very warm, the heat makes the crystals change form. As a result, the pigment particles lose some of their color, and the material looks less deeply green**, even though the fibers are even tighter (see the right side of the picture).
>
> **The fibers share the weight on their own, without the crystals.** So the material keeps bearing more weight as it gets warmer.

*Figure: vignette2\_img5\_explanation2\_color\_anomaly.png*
![](vignette2_images/vignette2_img5_explanation2_color_anomaly.png)

### **Stage 5 potential measurements (evidence-first)**

* Whether participants understand why the one output decreases.
* Whether participants think that the company knew the mechanism in advance.

### **Stage 5 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Causal knowledge: dependence on the crystals | Which of these needs the help of the crystals? (Strength only; Green color only; Both strength and green color; Neither strength nor green color; I don't remember) |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the material, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this material as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this material works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how much weight this material can bear? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the material bear the weight of bridges and buildings in the planet's warmest season? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this material for building bridges and buildings? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this material? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the crystals explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the crystals changing form are the real reason for the test results when it was very warm? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company's explanation about the crystals is a reasonable addition to its first message. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company seems to be making excuses for the test results. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 1 counterfactual evaluations | Should the company have mentioned the crystals in its first message? (1 \= Definitely not; 5 \= Definitely yes) |
| Main | Further measure: explanation 1 counterfactual evaluations | How acceptable was it for the company to leave the crystals out of its first message? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Pilot | Causal knowledge: explain the decrease, strength anomaly version (cond 1, 3\) | Why does the material bear less weight when it is very warm, even though the fibers are even tighter? (Open response) |
| Pilot | Causal knowledge: explain the decrease, color anomaly version (cond 2, 4\) | Why does the material look less deeply green when it is very warm, even though the fibers are even tighter? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, strength anomaly version (cond 1, 3\) | Why does the material keep looking more deeply green when it is very warm? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, color anomaly version (cond 2, 4\) | Why does the material keep bearing more weight when it is very warm? (Open response) |
| Pilot | Knowledge check | How likely is it that the company already knew about the crystals when it sent its first message? (1 \= Very unlikely; 5 \= Very likely) |
| Alternative | Alternative measure of causal knowledge: crystal form | According to the company, what happens to the crystals when it is very warm? (They change form; They keep about the same form; They hold their form more firmly; I don't remember) |
| Alternative | Alternative measure of causal knowledge: crystal needs | According to the company, what do the crystals need in order to work? (To keep their form; To change their form often; Nothing in particular; I don't remember) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, except as noted below, so the decision question comes after these three blocks.
* The two statements that participants rate their agreement with ("a reasonable addition to its first message"; "making excuses for the test results") are shown in random order.

## **Stage 4, elaboration-first conditions (cond 5, 6, 7, 8): Elaboration (explanation 2)**

Geomaterials' message continues.

### **High-goal-relevance condition (strength anomaly, cond 5, 7\)**

> **From Geomaterials to your team (continued)**
>
> **The fibers can share the weight placed on the material only with the help of tiny crystals.** The crystals are tiny grains that sit between the fibers.
>
> **The crystals need to keep their form to work.** When the crystals keep their form, tighter fibers share the weight better, so the material bears more weight. When the crystals change form, the fibers cannot share the weight as well, and the material bears less weight.
>
> As it gets warmer, the fibers tighten and move closer together. When it is moderately warm, the crystals keep their form, and the tighter fibers let the material bear more weight (see the left side of the picture).
>
> **But when it is very warm, the heat makes the crystals change form. As a result, the fibers cannot share the weight as well, and the material bears less weight**, even though the fibers are even tighter (see the right side of the picture).
>
> **The pigment keeps its green color on its own, without the crystals.** As the fibers move closer together, the pigment particles also move closer together. So the material keeps looking more deeply green as it gets warmer.

*Figure: vignette2\_img5\_explanation2\_strength\_anomaly.png*
![](vignette2_images/vignette2_img5_explanation2_strength_anomaly.png)

### **Low-goal-relevance condition (color anomaly, cond 6, 8\)**

> **From Geomaterials to your team (continued)**
>
> **The pigment can keep its green color only with the help of tiny crystals.** The crystals are tiny grains that sit between the fibers.
>
> **The crystals need to keep their form to work.** When the crystals keep their form, the pigment particles keep their green color, so particles that are closer together make the material look more deeply green. When the crystals change form, the pigment particles lose some of their color, and the material looks less deeply green.
>
> As it gets warmer, the fibers tighten and bring the pigment particles closer together. When it is moderately warm, the crystals keep their form, and the closer pigment particles make the material look more deeply green (see the left side of the picture).
>
> **But when it is very warm, the heat makes the crystals change form. As a result, the pigment particles lose some of their color, and the material looks less deeply green**, even though the fibers are even tighter (see the right side of the picture).
>
> **The fibers share the weight on their own, without the crystals.** So the material keeps bearing more weight as it gets warmer.

*Figure: vignette2\_img5\_explanation2\_color\_anomaly.png*
![](vignette2_images/vignette2_img5_explanation2_color_anomaly.png)

### **Stage 4 potential measurements (elaboration-first)**

* Whether participants understand the additional mechanism.
* Whether participants anticipate the later pattern.

### **Stage 4 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Strength prediction | Compared with when it is **moderately warm**, how much **weight** would you expect the material to bear when it is **very warm**? (1 \= Much less weight; 3 \= About the same amount of weight; 5 \= Much more weight) |
| Main | Color prediction | Compared with when it is **moderately warm**, how deeply **green** would you expect the material to look when it is **very warm**? (1 \= Much less green; 3 \= About as green; 5 \= Much more green) |
| Main | Causal knowledge: dependence on the crystals | Which of these needs the help of the crystals? (Strength only; Green color only; Both strength and green color; Neither strength nor green color; I don't remember) |
| Pilot | Causal knowledge: explain the decrease, strength anomaly version (cond 5, 7\) | Why does the material bear less weight when it is very warm, even though the fibers are even tighter? (Open response) |
| Pilot | Causal knowledge: explain the decrease, color anomaly version (cond 6, 8\) | Why does the material look less deeply green when it is very warm, even though the fibers are even tighter? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, strength anomaly version (cond 5, 7\) | Why does the material keep looking more deeply green when it is very warm? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, color anomaly version (cond 6, 8\) | Why does the material keep bearing more weight when it is very warm? (Open response) |
| Alternative | Alternative measure of causal knowledge: crystal form | According to the company, what happens to the crystals when it is very warm? (They change form; They keep about the same form; They hold their form more firmly; I don't remember) |
| Alternative | Alternative measure of causal knowledge: crystal needs | According to the company, what do the crystals need in order to work? (To keep their form; To change their form often; Nothing in particular; I don't remember) |

## **Stage 5, elaboration-first conditions (cond 5, 6, 7, 8): Evidence**

Before deciding whether to use the material, your team wants to make sure that the material can bear weight as explained.

So you ask Geomaterials for a sample of the material.

Geomaterials sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab tests the sample at four different temperatures. **During the tests, the fibers tighten and move closer together as it gets warmer, just as the company described.**

### **High-goal-relevance condition (strength anomaly, cond 5, 7\)**

> **Lab report from your team's lab**
>
> From cool to mild to moderately warm, the material bears more weight and looks more deeply green.
>
> From moderately warm to very warm, the material:
>
> * looks even more deeply green.
> * bears LESS weight than when it is moderately warm.
>
> *Figure: vignette2\_img4\_evidence\_strength\_anomaly.png* or *vignette2\_img4\_evidence\_strength\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
>
> ![](vignette2_images/vignette2_img4_evidence_strength_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from cool on the left to very warm on the right. More weights mean the material can bear more weight, and a darker green block means the material looks more deeply green.*

### **Low-goal-relevance condition (color anomaly, cond 6, 8\)**

> **Lab report from your team's lab**
>
> From cool to mild to moderately warm, the material bears more weight and looks more deeply green.
>
> From moderately warm to very warm, the material:
>
> * bears even more weight.
> * looks LESS deeply green than when it is moderately warm.
>
> *Figure: vignette2\_img4\_evidence\_color\_anomaly.png* or *vignette2\_img4\_evidence\_color\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
>
> ![](vignette2_images/vignette2_img4_evidence_color_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from cool on the left to very warm on the right. More weights mean the material can bear more weight, and a darker green block means the material looks more deeply green.*

### **Stage 5 potential measurements (elaboration-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 5 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the material, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this material as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this material works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how much weight this material can bear? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the material bear the weight of bridges and buildings in the planet's warmest season? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this material for building bridges and buildings? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this material? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the crystals explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the crystals changing form are the real reason for the test results when it was very warm? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the company's explanation about the crystals is true? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 1 counterfactual evaluations | How necessary was it for the company to add its explanation about the crystals? (1 \= Not at all necessary; 5 \= Absolutely necessary) |
| Main | Further measure: explanation 1 counterfactual evaluations | Suppose the company had not mentioned the crystals. How acceptable would that have been? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Main | Observed strength | How much weight did the material bear when it was very warm, compared with when it was moderately warm? (Less weight; About the same amount of weight; More weight; I don't remember) |
| Main | Observed color | How deeply green did the material look when it was very warm, compared with when it was moderately warm? (Less green; About as green; More green; I don't remember) |
| Pilot | Inquiry | Would you ask Geomaterials to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Fiber tightness | How tight were the fibers when it was very warm, compared with when it was moderately warm? (Less tight; About as tight; Tighter; I don't remember) |
| Pilot | Anomaly relevance, strength anomaly version (cond 5, 7\) | The material bears less weight when it is very warm. How much does this matter for your team's goal of bearing the weight of bridges and buildings? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, color anomaly version (cond 6, 8\) | The material looks less deeply green when it is very warm. How much does this matter for your team's goal of bearing the weight of bridges and buildings? (1 \= Not at all; 5 \= Very much) |
| Pilot | Company knowledge | How well does the company understand how the material works? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, so the decision question comes after these three blocks.

## **Final comments (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Debrief (all conditions)**

**You have completed the study**

Thank you for taking part. The planet, the material and the company in the scenario are fictional.

We are studying how people think about explanations of how things work, and how they judge the people who give those explanations.
