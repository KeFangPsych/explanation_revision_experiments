# **Explanation revision vignette script — Vignette 5: Water supply (message version)**

## **Story summary**

* **Domain:** drinking water for a new colony on an alien planet (adapted from the old "Water Supply: Velan" story: Keth-7 colony, Dr. Saan, a drinkable liquid found underground that is refilled by rain seeping down through the ground).
* **Role:** "You are a member of a water supply team."
* **Company:** a water company called **Biowater** (the counterpart of Bioenergy).
* **E (environmental variable), 4 levels in order:** amount of rain: **light rain → moderate rain → heavy rain → very heavy rain** (extreme = very heavy rain).
* **M (mediator):** the amount of **rainwater that seeps down through the soil and reaches the plant's roots**. Heavier rain → more rainwater reaches the roots.
* **Goal output:** the amount of **drinkable water** the plant makes from the rainwater and stores in round pods on its stem.
* **Side output:** how **pink** the plant's leaves look (a harmless pink pigment that stays in the leaves and has no practical use for the team).
* **Hidden component (explanation 2):** **a small chamber in the plant's roots** where the anomalous output is made. The chamber needs to **stay warm enough** to work. Rainwater is colder than the ground, so in **very heavy rain** so much cold rainwater seeps down that the ground around the roots **gets cold**, the chamber stops working, and the output made there falls even though more rainwater reaches the roots. The other output is made by the plant on its own and keeps rising.

| Abstract slot | Vignette 1 (Bioenergy) | Vignette 5 (Biowater) |
| :---- | :---- | :---- |
| Team | Construction team | Water supply team |
| Goal | Keep apartments warm | Produce drinkable water for the people who will live there |
| E (4 levels) | Temperature: warm, cool, cold, freezing | Rain: light, moderate, heavy, very heavy |
| M | Gas available in the air | Rainwater that seeps down through the soil and reaches the plant's roots |
| Goal output | Heat | Drinkable water |
| Side output | Purple pigment (organism looks purple) | Pink pigment (the plant's leaves look pink) |
| Hidden component | Algae (live inside the organism) | A small chamber in the plant's roots |
| What the component needs | Liquid water | To stay warm enough |
| Why it fails at the extreme | Freezing: water turns into ice | Very heavy rain: so much cold rainwater seeps down that the ground gets cold |
| `anomaly` values | `heat` / `color` | `water` / `color` |

## **Notes on adaptation**

* **Dropped from the old story:** the decision-relevance manipulation (Totality / Reversibility: one well per settlement vs. a shared reservoir; permanent pipelines vs. portable pumps), the revision types (Topology / Variable_adding), the proper names (Keth-7, Dr. Saan, Velan), the field-monitoring setting and the "runs of low-flow weeks" evidence. As in vignettes 2-3, the new version uses the shared E → M → {goal, side} structure, a 4-level lab test and a company.
* **Kept from the old story:** the domain (a colony's first drinking-water supply), rain as the driver, and rainwater seeping down through the ground as the mechanism ("more rain, more seepage, more flow"). So the extreme level of the same cause (rain) sets off the failure, as in the old story and as in vignette 1 (cold → freezing → ice). The old story's Topology revision (silt washed down by a downpour clogs channels) was used in an earlier draft but dropped for balance (see the next note).
* **Why a plant (revised 29 Nov 2026):** the old story had no living thing. A living thing lets Stage 2 keep vignette 1's "biological processes" wording and gives a harmless visible side output. An earlier draft used an organism living under the soil that turns rainwater into drinkable water; that read as too strange, so it is now a native plant that takes in rainwater through its roots and stores clean drinkable water in round pods on its stem (like a cactus storing water). The side output is the pink color of its leaves. Vignette 4 is also about a plant, but a food crop with a different look; if the two stories are shown to the same participants, consider whether this overlap matters.
* **Why a cold chamber (revised twice on 29 Nov 2026):** the first draft used microbes that need clean water, the second draft used channels that mud clogs. Both relied on mud, and mud feels more obviously linked to the amount of drinkable water than to the pink color, so the water-anomaly version would have seemed more plausible than the color-anomaly version (an imbalance between the two mirror versions). Cold has no such link to either output. The hidden component is a non-living part (a chamber) on one output's branch only, so the shared input keeps rising and the other output is unaffected. The previous version is saved in `_image_backups/2026-11-29_before_v4_v5_balance/`.
* **Mirror plausibility:** the chamber is described only as "the part of the plant's roots where X is made", so it can serve drinkable water or pink pigment with the same wording, and "cold" does not suggest either output more than the other.
* **Added sentences (not in vignette 1):** (1) "Rain often falls on the planet, but the rainwater is not safe for humans to drink." (explains why technology is needed although the planet has water); (2) "The plant grows in the soil, and its roots reach deep into the ground." (sets up the ground that the cold rainwater cools); (3) "stays in the leaves" in the pigment sentence (so participants do not think pink water would matter for drinking); (4) in the lab, "Your team's lab grows the sample in the planet's soil" (so explanation 2, which needs the ground around the roots, fits the lab test); (5) in the lab, "As on the planet, the rainwater used in the tests is colder than the ground" (so the lab test matches explanation 2's cold rainwater; it states a plain fact and does not say what the cold does). Each adds a few words to the page; the set reading times may need a check.
* **Planet description:** Stage 1 says "The planet has water, air, and various kinds of plants" (vignette 1: "various kinds of small living things called organisms").
* **Company name:** "Biowater" was chosen to mirror "Bioenergy". It is a generic word; please check it does not clash with a real company you care about.
* **Lab test of E:** rain amounts are simulated in the lab ("tests it with four different amounts of rain"). In the lab report, the four rain words are colored from pale blue to navy.
* **Figures:** the specs for all pictures except img2 are in `vignette5_images/FIGURE_SPECS.md`. The evidence figures do not show the chamber or the temperature of the ground (they are only revealed in explanation 2).

**Open questions for the researchers**

1. Is a plant acceptable for this story, given that vignette 4 is also about a plant?
2. Is the mirror balance OK? Cold was chosen because it is not linked to either output; please check the plausibility ratings by version in the pilot.
3. Pink is used as the side-output color (vignette 1 purple, vignette 2 green, vignette 3 glow). Fine, or prefer another color or a shimmer?
4. Should the extreme level be called "very heavy rain" or "downpour"? "Very heavy rain" keeps the four labels on one scale; "downpour" is more vivid but less clearly ordered.
5. The goal question option "To increase the amount of rainwater that seeps into the ground" replaces "To increase the amount of gas in the air". OK?

## **Design**

Three-factor between-participants design.

| Cond | Order | Complexity | Evidence | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Stage 5 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Evidence first | Low | Water | Common planet | LC planet | Explanation 1 | Evidence-Water | Explanation 2 |
| 2 | Evidence first | Low | Color | Common planet | LC planet | Explanation 1 | Evidence-Color | Explanation 2 |
| 3 | Evidence first | High | Water | Common planet | HC planet | Explanation 1 | Evidence-Water | Explanation 2 |
| 4 | Evidence first | High | Color | Common planet | HC planet | Explanation 1 | Evidence-Color | Explanation 2 |
| 5 | Elaboration first | Low | Water | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Water |
| 6 | Elaboration first | Low | Color | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Color |
| 7 | Elaboration first | High | Water | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Water |
| 8 | Elaboration first | High | Color | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Color |

In the question tables below, Pilot marks pilot-only questions and Main marks questions included in the main study. Alternative marks questions that are kept in this document as alternatives; they are not asked. All rating scales have 5 points.

The participant takes the role of a member of the water supply team. Text in block quotes is a written message, shown as a speech bubble with its sender label (Biowater's on the left in green with the company logo, the team's on the right in blue with a water-drop badge). A block quote labelled "Lab report" is shown as a report box instead. All other text is the narrator's. Figures are shown below the text. On the two explanation pages, Biowater's message refers to its picture in the text with brief pointers such as "see the left side of the picture". The laboratory observations picture is shown inside the lab report; the line marked *Picture note* is shown as a caption directly below it, says how to read it, and does not count toward the page's reading time. In the lab report, the four rain words are colored: light in pale blue, moderate in blue, heavy in dark blue and very heavy in navy.

Underlined parts are manipulated independently (50% per version).

Underlined text, which highlights the surprise, is displayed only half of the time. A participant sees either all of the underlined text (in the lab report and in the team's message to Biowater) or none of it.

Underlined figure notes mark figures that have two versions, and the version shown is randomized.

In the pilot, each participant sees one of the two questions on the complexity of the plant's processes after Stage 3 (how simple or complex the plant is as a whole; how much more there is to know about how it works), chosen at random.

## **Randomization and timing (summary)**

Everything that is randomized, and the data column that records what was drawn:

| Randomized | Versions | Applies to | Data column |
| :---- | :---- | :---- | :---- |
| Condition (order × complexity × evidence) | 8 conditions | All participants | `cond`, `order`, `complexity`, `anomaly` (`water` / `color`) |
| Evidence figure | Table only; table with line graphs | All participants | `evidence_figure` |
| Surprise text (underlined) | Shown; hidden | Evidence-first conditions | `surprise_text` |
| Order of the two Stage 2 question blocks | 2 orders | All participants | `order_planet_blocks` |
| Order of the answer options of the team's goal question | 24 orders ("I don't remember" always last) | All participants | `team_goal_option_order` |
| Order of the two relevance questions | 2 orders | Pilot | `order_relevance` |
| Which question on the complexity of the plant's processes is shown after Stage 3 | 2 questions | Pilot | `organism_question` |
| Order of the two agree / disagree statements about the chamber explanation | 2 orders | Evidence-first conditions | `order_agree_statements` |
| Order of the complexity and utility blocks of the end evaluations (the source trust block always comes first) | 2 orders | All participants | `order_final_blocks` |

The condition, the evidence figure and the surprise text are crossed into 32 assignment cells that are filled in turn, so they stay balanced. Everything else is drawn separately for each participant, with every version equally likely. Nothing else is randomized: all other pages, questions and answer options keep the order of this document.

Reading time: the Continue button stays locked for 10 seconds on the instruction page. On each scenario page it stays locked for 1 second per 5 words of text, and for at least 10 seconds, with these exceptions. The lab report stays locked for 6 seconds more. Four pages have a set time, matching vignette 1's four set-time pages: the first page of Stage 3 (12 seconds; vignette 1's first page of Stage 3), Biowater's first message (25 seconds; vignette 1's first Bioenergy message), the page where the team asks for the sample (5 seconds; same page) and the chamber explanation (40 seconds; vignette 1's algae explanation). The first page of Stage 3 and Biowater's first message are a little longer than in vignette 1 (see Notes on adaptation); the researchers may want to add 2-3 seconds to each.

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

You are a member of a water supply team. Your team is planning to create a place for humans to live on an alien planet. The planet has water, air, and **various kinds of plants**.

The planet and its plants have been studied for years, and science now understands them very well.

*Figure: vignette5\_img1\_planet\_scene.png*
![](vignette5_images/vignette5_img1_planet_scene.png)

## **Stage 2: Complexity manipulation (Factor 2\)**

### **Low-complexity condition (cond 1, 2, 5, 6\)**

Scientific findings show that **biological processes (the ways living things work) on this planet are usually simple**.

These processes usually involve a few chemical reactions and only a few factors matter for what happens.

**In science, these processes have been studied for years and are very well understood.**

*Figure: vignette5\_img2\_low\_complex.png*
![](vignette5_images/vignette5_img2_low_complex.png)

*Figure spec: Same layout, labels and style as vignette1\_img2\_low\_complex.png (light-blue rounded frame; left panel: astronauts studying charts and books in front of the alien landscape; arrow to the right panel). Right panel: three rows separated by dashed lines, labelled in bold navy text with the same words as vignette 1's low-complexity picture. Only two factor icons on the left: a rain cloud with drops labelled "Rain" and a thermometer labelled "Temperature", each with one dashed arrow. Few organisms, few molecules, few element balls, a few single straight arrows, lots of white space. The left-panel landscape shows light rain in the distance.*

### **High-complexity condition (cond 3, 4, 7, 8\)**

Scientific findings show that **biological processes (the ways living things work) on this planet are usually complex**.

These processes usually involve many chemical reactions and several different factors influence what happens. The factors also affect each other in complicated ways. For example, the effect of one factor often changes when other factors change.

**Although complicated, these processes have been studied for years and are very well understood in science.**

*Figure: vignette5\_img2\_high\_complex.png*
![](vignette5_images/vignette5_img2_high_complex.png)

*Figure spec: Same layout, labels and style as vignette1\_img2\_high\_complex.png: right panel with three rows labelled "Complex organisms", "Complex chemistry", "Diverse elements"; many organisms, molecules and element balls, connected by many solid and dashed arrows, including arrows that loop back. Four factor icons on the left with dashed arrows into the network: "Light" (sun rays), "Temperature" (thermometer), "Rain" (rain cloud with drops; replaces vignette 1's "Pressure") and "Electric field" (plus and minus). Left panel: two astronauts studying charts, books and screens in front of the alien landscape with light rain in the distance.*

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

Your team is setting up the water supply on this planet. Rain often falls on the planet, but the rainwater is not safe for humans to drink. The rain on the planet can be light, moderate, heavy, or very heavy. Your team announces that it needs technology that can **produce drinkable water for the people who will live there**.

A water company called Biowater recommends its water technology that uses one kind of plant found on the planet. **Biowater understands very well how this kind of plant works** because it has closely studied the plant.

Scientific findings suggest that the plant is as [simple / complex] as other life forms on the planet.

*[simple / complex]: "simple" in the low-complexity conditions (cond 1, 2, 5, 6\), "complex" in the high-complexity conditions (cond 3, 4, 7, 8\).*

*Page break*

Biowater writes to your team to recommend its technology.

> **From Biowater to your team**
>
> We saw that your team is looking for a way to produce drinkable water. We recommend our technology.
>
> Our technology uses part of the biological process found in a specific type of plant. The plant grows in the soil, and its roots reach deep into the ground.
>
> In this process, **the plant's roots take in rainwater that seeps down through the soil, and the plant turns it into drinkable water, which it stores in round pods on its stem. It also uses this rainwater to produce a pink substance called a pigment that makes its leaves look pink** (see the left side of the picture). The pigment is harmless, stays in the leaves, and has no other practical use.
>
> **More rainwater seeps down through the soil when the rain is heavier** (see the right side of the picture). **So in heavier rain, more rainwater reaches the plant's roots. When more rainwater is available, the plant produces more drinkable water and looks more pink.**

*Figure: vignette5\_img3\_explanation1.png*
![](vignette5_images/vignette5_img3_explanation1.png)

### **Stage 3 potential measurements**

* Whether participants encode their team's goal.
* Whether participants recognize the company as knowledgeable.
* Whether participants understand the initial explanation, including the relationship between the rain and the rainwater that reaches the plant.
* Whether participants use the explanation to expect increasing drinkable water and a more pink plant.
* Whether the planet's complexity framing carries over to this particular plant.

### **Stage 3 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Drinkable water prediction (cond 1, 2, 3, 4 only) | Compared with when the rain is **heavy**, how much **drinkable water** would you expect the plant to produce when the rain is **very heavy**? (1 \= Much less drinkable water; 3 \= About the same amount of drinkable water; 5 \= Much more drinkable water) |
| Main | Color prediction (cond 1, 2, 3, 4 only) | Compared with when the rain is **heavy**, how **pink** would you expect the plant to look when the rain is **very heavy**? (1 \= Much less pink; 3 \= About as pink; 5 \= Much more pink) |
| Main | Team's goal | What is your team's main reason for considering the technology? (To produce drinkable water for the people who will live there; To produce pink pigment; To study how the plant changes color; To increase the amount of rainwater that seeps into the ground; I don't remember) |
| Pilot | Relevance of drinkable water | How important is the amount of **drinkable water** produced for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Relevance of color | How important is how **pink** the plant looks for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Company knowledge | How well does the company understand how the plant works? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Complexity of the plant's processes | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Complexity of the plant's processes | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Pilot | Causal knowledge | In your own words, explain how the rain, the rainwater, the drinkable water, and the pink pigment are connected. (Open response) |
| Alternative | Alternative measure of causal knowledge: rain and rainwater | According to the company, what happens to the amount of rainwater that reaches the plant when the rain gets heavier? (Less rainwater reaches it; About the same amount of rainwater reaches it; More rainwater reaches it; I don't remember) |
| Alternative | Alternative measure of causal knowledge: rainwater and outputs | According to the company, what does the plant produce from the rainwater? (Drinkable water only; Pink pigment only; Both drinkable water and pink pigment; I don't remember) |

Presentation order:

* The answer options of the team's goal question are shown in random order, except that "I don't remember" is always last.
* The two relevance questions (drinkable water, color) are shown in random order.
* Each participant sees one of the two questions on the complexity of the plant's processes (how simple or complex the plant is as a whole; how much more there is to know about how it works), chosen at random.

## **Stage 4, evidence-first conditions (cond 1, 2, 3, 4): Evidence**

Before deciding whether to use the technology, your team wants to make sure that the plant can produce drinkable water as explained.

So you ask Biowater for a sample of the plant.

Biowater sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab grows the sample in the planet's soil and tests it with four different amounts of rain. As on the planet, the rainwater used in the tests is colder than the ground. **During the tests, more rainwater reaches the plant's roots when the rain is heavier, just as on the planet.**

### **High-goal-relevance condition (water anomaly, cond 1, 3\)**

> **Lab report from your team's lab**
>
> From light to moderate to heavy rain, the plant produces more drinkable water and looks more pink<ins>, as expected</ins>.
>
> From heavy to very heavy rain, the plant:
>
> * looks even more pink<ins>, as expected</ins>.
> * produces LESS drinkable water than in heavy rain. <ins>This is unexpected, because more rainwater is there for the plant to use.</ins>
>
> *Figure: vignette5\_img4\_evidence\_water\_anomaly.png* or *vignette5\_img4\_evidence\_water\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette5_images/vignette5_img4_evidence_water_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from light rain on the left to very heavy rain on the right. More blue drops mean more rainwater, pinker leaves mean more pink, and a fuller jug means more drinkable water.*

### **Low-goal-relevance condition (color anomaly, cond 2, 4\)**

> **Lab report from your team's lab**
>
> From light to moderate to heavy rain, the plant produces more drinkable water and looks more pink<ins>, as expected</ins>.
>
> From heavy to very heavy rain, the plant:
>
> * produces even more drinkable water<ins>, as expected</ins>.
> * looks LESS pink than in heavy rain. <ins>This is unexpected, because more rainwater is there for the plant to use.</ins>
>
> *Figure: vignette5\_img4\_evidence\_color\_anomaly.png* or *vignette5\_img4\_evidence\_color\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette5_images/vignette5_img4_evidence_color_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from light rain on the left to very heavy rain on the right. More blue drops mean more rainwater, pinker leaves mean more pink, and a fuller jug means more drinkable water.*

### **Stage 4 potential measurements (evidence-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 4 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Observed drinkable water | How much drinkable water did the plant produce when the rain was very heavy, compared with when the rain was heavy? (Less drinkable water; About the same amount of drinkable water; More drinkable water; I don't remember) |
| Main | Observed color | How pink did the plant look when the rain was very heavy, compared with when the rain was heavy? (Less pink; About as pink; More pink; I don't remember) |
| Pilot | Inquiry | Would you ask Biowater to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Rainwater availability | How much rainwater reached the plant when the rain was very heavy, compared with when the rain was heavy? (Less rainwater; About the same amount of rainwater; More rainwater; I don't remember) |
| Pilot | Anomaly relevance, water anomaly version (cond 1, 3\) | The plant produces less drinkable water when the rain is very heavy. How much does this matter for your team's goal of producing drinkable water? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, color anomaly version (cond 2, 4\) | The plant looks less pink when the rain is very heavy. How much does this matter for your team's goal of producing drinkable water? (1 \= Not at all; 5 \= Very much) |

## **Stage 5, evidence-first conditions (cond 1, 2, 3, 4): Elaboration (explanation 2)**

Your team decides to ask Biowater about the test.

### **High-goal-relevance condition (water anomaly, cond 1, 3\)**

> **From your team to Biowater**
>
> We tested the sample. When the rain was very heavy, the plant produced less drinkable water than when the rain was heavy. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Biowater replies.

> **From Biowater to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The plant can produce drinkable water only with the help of a small chamber in its roots.** The chamber is the part of the roots where the drinkable water is made.
>
> **The chamber needs to stay warm enough to work.** When the chamber is warm enough, more rainwater leads the plant to produce more drinkable water. When the chamber gets cold, it stops working, and the plant produces less drinkable water.
>
> As the rain gets heavier, more rainwater reaches the plant, and the chamber turns the extra rainwater into more drinkable water (see the left side of the picture).
>
> **But rainwater is colder than the ground. When the rain is very heavy, so much cold rainwater seeps down that the ground around the plant's roots gets cold, and so does the chamber. As a result, the chamber stops working and the plant produces less drinkable water**, even though more rainwater reaches the plant (see the right side of the picture).
>
> **The plant produces pink pigment on its own, without the chamber.** So it keeps looking more pink as the rain gets heavier.

*Figure: vignette5\_img5\_explanation2\_water\_anomaly.png*
![](vignette5_images/vignette5_img5_explanation2_water_anomaly.png)

### **Low-goal-relevance condition (color anomaly, cond 2, 4\)**

> **From your team to Biowater**
>
> We tested the sample. When the rain was very heavy, the plant looked less pink than when the rain was heavy. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Biowater replies.

> **From Biowater to your team**
>
> Thank you for reaching out about your test. This is because:
>
> **The plant can produce pink pigment only with the help of a small chamber in its roots.** The chamber is the part of the roots where the pink pigment is made.
>
> **The chamber needs to stay warm enough to work.** When the chamber is warm enough, more rainwater leads the plant to produce more pink pigment. When the chamber gets cold, it stops working, and the plant produces less pink pigment.
>
> As the rain gets heavier, more rainwater reaches the plant, and the chamber turns the extra rainwater into more pink pigment (see the left side of the picture).
>
> **But rainwater is colder than the ground. When the rain is very heavy, so much cold rainwater seeps down that the ground around the plant's roots gets cold, and so does the chamber. As a result, the chamber stops working and the plant produces less pink pigment**, even though more rainwater reaches the plant (see the right side of the picture).
>
> **The plant produces drinkable water on its own, without the chamber.** So it keeps producing more drinkable water as the rain gets heavier.

*Figure: vignette5\_img5\_explanation2\_color\_anomaly.png*
![](vignette5_images/vignette5_img5_explanation2_color_anomaly.png)

### **Stage 5 potential measurements (evidence-first)**

* Whether participants understand why the one output decreases.
* Whether participants think that the company knew the mechanism in advance.

### **Stage 5 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Causal knowledge: dependence on the chamber | Which of these can the plant produce only with the help of the chamber? (Drinkable water only; Pink pigment only; Both drinkable water and pink pigment; Neither drinkable water nor pink pigment; I don't remember) |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the technology, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how much drinkable water this plant produces? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the technology produce drinkable water in the planet's heaviest rain? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this technology for producing drinkable water? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this technology? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the chamber explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the cold chamber is the real reason for the test results when the rain was very heavy? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company's explanation about the chamber is a reasonable addition to its first message. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company seems to be making excuses for the test results. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 1 counterfactual evaluations | Should the company have mentioned the chamber in its first message? (1 \= Definitely not; 5 \= Definitely yes) |
| Main | Further measure: explanation 1 counterfactual evaluations | How acceptable was it for the company to leave the chamber out of its first message? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Pilot | Causal knowledge: explain the decrease, water anomaly version (cond 1, 3\) | Why does the plant produce less drinkable water when the rain is very heavy, even though more rainwater is available? (Open response) |
| Pilot | Causal knowledge: explain the decrease, color anomaly version (cond 2, 4\) | Why does the plant look less pink when the rain is very heavy, even though more rainwater is available? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, water anomaly version (cond 1, 3\) | Why does the plant keep looking more pink when the rain is very heavy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, color anomaly version (cond 2, 4\) | Why does the plant keep producing more drinkable water when the rain is very heavy? (Open response) |
| Pilot | Knowledge check | How likely is it that the company already knew about the chamber when it sent its first message? (1 \= Very unlikely; 5 \= Very likely) |
| Alternative | Alternative measure of causal knowledge: cold ground | According to the company, what happens to the ground around the plant's roots when the rain is very heavy? (It gets colder; It stays about as warm; It gets warmer; I don't remember) |
| Alternative | Alternative measure of causal knowledge: chamber function | According to the company, what happens to the chamber when it gets cold? (It stops working; It keeps working about as well; It works better; I don't remember) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, except as noted below, so the decision question comes after these three blocks.
* The two statements that participants rate their agreement with ("a reasonable addition to its first message"; "making excuses for the test results") are shown in random order.

## **Stage 4, elaboration-first conditions (cond 5, 6, 7, 8): Elaboration (explanation 2)**

Biowater's message continues.

### **High-goal-relevance condition (water anomaly, cond 5, 7\)**

> **From Biowater to your team (continued)**
>
> **The plant can produce drinkable water only with the help of a small chamber in its roots.** The chamber is the part of the roots where the drinkable water is made.
>
> **The chamber needs to stay warm enough to work.** When the chamber is warm enough, more rainwater leads the plant to produce more drinkable water. When the chamber gets cold, it stops working, and the plant produces less drinkable water.
>
> As the rain gets heavier, more rainwater reaches the plant, and the chamber turns the extra rainwater into more drinkable water (see the left side of the picture).
>
> **But rainwater is colder than the ground. When the rain is very heavy, so much cold rainwater seeps down that the ground around the plant's roots gets cold, and so does the chamber. As a result, the chamber stops working and the plant produces less drinkable water**, even though more rainwater reaches the plant (see the right side of the picture).
>
> **The plant produces pink pigment on its own, without the chamber.** So it keeps looking more pink as the rain gets heavier.

*Figure: vignette5\_img5\_explanation2\_water\_anomaly.png*
![](vignette5_images/vignette5_img5_explanation2_water_anomaly.png)

### **Low-goal-relevance condition (color anomaly, cond 6, 8\)**

> **From Biowater to your team (continued)**
>
> **The plant can produce pink pigment only with the help of a small chamber in its roots.** The chamber is the part of the roots where the pink pigment is made.
>
> **The chamber needs to stay warm enough to work.** When the chamber is warm enough, more rainwater leads the plant to produce more pink pigment. When the chamber gets cold, it stops working, and the plant produces less pink pigment.
>
> As the rain gets heavier, more rainwater reaches the plant, and the chamber turns the extra rainwater into more pink pigment (see the left side of the picture).
>
> **But rainwater is colder than the ground. When the rain is very heavy, so much cold rainwater seeps down that the ground around the plant's roots gets cold, and so does the chamber. As a result, the chamber stops working and the plant produces less pink pigment**, even though more rainwater reaches the plant (see the right side of the picture).
>
> **The plant produces drinkable water on its own, without the chamber.** So it keeps producing more drinkable water as the rain gets heavier.

*Figure: vignette5\_img5\_explanation2\_color\_anomaly.png*
![](vignette5_images/vignette5_img5_explanation2_color_anomaly.png)

### **Stage 4 potential measurements (elaboration-first)**

* Whether participants understand the additional mechanism.
* Whether participants anticipate the later pattern.

### **Stage 4 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Drinkable water prediction | Compared with when the rain is **heavy**, how much **drinkable water** would you expect the plant to produce when the rain is **very heavy**? (1 \= Much less drinkable water; 3 \= About the same amount of drinkable water; 5 \= Much more drinkable water) |
| Main | Color prediction | Compared with when the rain is **heavy**, how **pink** would you expect the plant to look when the rain is **very heavy**? (1 \= Much less pink; 3 \= About as pink; 5 \= Much more pink) |
| Main | Causal knowledge: dependence on the chamber | Which of these can the plant produce only with the help of the chamber? (Drinkable water only; Pink pigment only; Both drinkable water and pink pigment; Neither drinkable water nor pink pigment; I don't remember) |
| Pilot | Causal knowledge: explain the decrease, water anomaly version (cond 5, 7\) | Why does the plant produce less drinkable water when the rain is very heavy, even though more rainwater is available? (Open response) |
| Pilot | Causal knowledge: explain the decrease, color anomaly version (cond 6, 8\) | Why does the plant look less pink when the rain is very heavy, even though more rainwater is available? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, water anomaly version (cond 5, 7\) | Why does the plant keep looking more pink when the rain is very heavy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, color anomaly version (cond 6, 8\) | Why does the plant keep producing more drinkable water when the rain is very heavy? (Open response) |
| Alternative | Alternative measure of causal knowledge: cold ground | According to the company, what happens to the ground around the plant's roots when the rain is very heavy? (It gets colder; It stays about as warm; It gets warmer; I don't remember) |
| Alternative | Alternative measure of causal knowledge: chamber function | According to the company, what happens to the chamber when it gets cold? (It stops working; It keeps working about as well; It works better; I don't remember) |

## **Stage 5, elaboration-first conditions (cond 5, 6, 7, 8): Evidence**

Before deciding whether to use the technology, your team wants to make sure that the plant can produce drinkable water as explained.

So you ask Biowater for a sample of the plant.

Biowater sends the sample, and **you send the sample to your team's internal laboratory for testing**.

*Page break*

Your team's lab grows the sample in the planet's soil and tests it with four different amounts of rain. As on the planet, the rainwater used in the tests is colder than the ground. **During the tests, more rainwater reaches the plant's roots when the rain is heavier, just as on the planet.**

### **High-goal-relevance condition (water anomaly, cond 5, 7\)**

> **Lab report from your team's lab**
>
> From light to moderate to heavy rain, the plant produces more drinkable water and looks more pink.
>
> From heavy to very heavy rain, the plant:
>
> * looks even more pink.
> * produces LESS drinkable water than in heavy rain.
>
> *Figure: vignette5\_img4\_evidence\_water\_anomaly.png* or *vignette5\_img4\_evidence\_water\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette5_images/vignette5_img4_evidence_water_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from light rain on the left to very heavy rain on the right. More blue drops mean more rainwater, pinker leaves mean more pink, and a fuller jug means more drinkable water.*

### **Low-goal-relevance condition (color anomaly, cond 6, 8\)**

> **Lab report from your team's lab**
>
> From light to moderate to heavy rain, the plant produces more drinkable water and looks more pink.
>
> From heavy to very heavy rain, the plant:
>
> * produces even more drinkable water.
> * looks LESS pink than in heavy rain.
>
> *Figure: vignette5\_img4\_evidence\_color\_anomaly.png* or *vignette5\_img4\_evidence\_color\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette5_images/vignette5_img4_evidence_color_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from light rain on the left to very heavy rain on the right. More blue drops mean more rainwater, pinker leaves mean more pink, and a fuller jug means more drinkable water.*

### **Stage 5 potential measurements (elaboration-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 5 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the technology, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this plant as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this plant works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how much drinkable water this plant produces? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the technology produce drinkable water in the planet's heaviest rain? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this technology for producing drinkable water? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this technology? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the chamber explain the test results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the cold chamber is the real reason for the test results when the rain was very heavy? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the company's explanation about the chamber is true? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 1 counterfactual evaluations | How necessary was it for the company to add its explanation about the chamber? (1 \= Not at all necessary; 5 \= Absolutely necessary) |
| Main | Further measure: explanation 1 counterfactual evaluations | Suppose the company had not mentioned the chamber. How acceptable would that have been? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Main | Observed drinkable water | How much drinkable water did the plant produce when the rain was very heavy, compared with when the rain was heavy? (Less drinkable water; About the same amount of drinkable water; More drinkable water; I don't remember) |
| Main | Observed color | How pink did the plant look when the rain was very heavy, compared with when the rain was heavy? (Less pink; About as pink; More pink; I don't remember) |
| Pilot | Inquiry | Would you ask Biowater to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Rainwater availability | How much rainwater reached the plant when the rain was very heavy, compared with when the rain was heavy? (Less rainwater; About the same amount of rainwater; More rainwater; I don't remember) |
| Pilot | Anomaly relevance, water anomaly version (cond 5, 7\) | The plant produces less drinkable water when the rain is very heavy. How much does this matter for your team's goal of producing drinkable water? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, color anomaly version (cond 6, 8\) | The plant looks less pink when the rain is very heavy. How much does this matter for your team's goal of producing drinkable water? (1 \= Not at all; 5 \= Very much) |
| Pilot | Company knowledge | How well does the company understand how the plant works? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, so the decision question comes after these three blocks.

## **Final comments (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Debrief (all conditions)**

**You have completed the study**

Thank you for taking part. The planet, the plant and the company in the scenario are fictional.

We are studying how people think about explanations of how things work, and how they judge the people who give those explanations.
