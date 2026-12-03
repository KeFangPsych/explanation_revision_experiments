# **Explanation revision vignette script — Vignette 6: Velori (message version)**

## **Story summary**

* **Domain:** trade with an alien society. An intelligent sea-dwelling species (the Velori) lives in groups on a water-covered planet; a human mission trades fresh food for sea crystals that one group collects.
* **Role:** a member of a mission team setting up a base on the planet.
* **Company:** Xenolink, a consulting company of experts on the species that recommends a plan (trading with one specific Velori group). Parallel to "Bioenergy".
* **E (4 levels, in order):** ocean weather: calm → choppy → rough → stormy ("getting rougher").
* **M:** how many members gather at the group's gathering place (they shelter there from the waves).
* **Goal output:** how many sea crystals the group trades with the team (crystals power the base).
* **Side output:** the size of the group's dance (members swim together in a large circle; harmless, no practical use for the team).
* **Hidden component (explanation 2):** the callers, a few older members who organize the group by calling out to the others. They need to be heard. In stormy weather the crashing waves make the water too noisy, so the callers cannot be heard, and the activity that needs them (the trading or the dance) shrinks, although more members are gathered. The other activity happens without the callers and keeps growing.

| Slot | Vignette 1 | Vignette 6 |
| :---- | :---- | :---- |
| Domain unit | Organism | One Velori group |
| E (4 levels) | Temperature: warm, cool, cold, freezing | Ocean weather: calm, choppy, rough, stormy |
| M | Gas available | Members gathered at the gathering place |
| Goal output | Heat | Crystals traded with the team |
| Side output | Purple pigment (organism looks purple) | Size of the group's dance circle |
| Hidden component | Algae (need liquid water) | Callers (need to be heard) |
| Why it fails at the extreme | Water freezes into ice | Storm waves make the water too noisy |
| Sample + lab test | Sample sent to the team's internal lab | Trial visits arranged by Xenolink, watched by the team's own observers |
| `anomaly` values | `heat` / `color` | `crystals` / `dance` |

## **Notes on adaptation**

* **Revision (29 Nov 2026): fair trade and a group dance.** The earlier draft had the group "share" crystals with the team and a blue light display as the side output. Two problems: (1) taking crystals from a cute, harmless species read as humans exploiting it; (2) a glow made by members' bodies has no clear reason to need callers, so "the callers cannot be heard, so the glow is dimmer" felt arbitrary. Now the Velori collect far more crystals than they need and are glad to trade them for fresh food that the team grows, and the side output is a group dance (members swim together in a large circle). Trading and dancing are both group activities that someone has to organize, so the callers fit either one, and the activity that does not need them is explained in one line (members bring crystals on their own; members join the dance when they see others dancing). The `anomaly` value `glow` became `dance`, and the figure files were renamed to match. The previous version is in `_image_backups/2026-11-29_before_v6_trade/`.
* **Source.** Old "Collective Resource Allocation: Velori" rows (Dr. Marsh, xenosociologist; scarcity → concentration of a resource in fewer units). As in vignettes 2-3, the decision-relevance manipulation (Totality / Reversibility) and the revision types are dropped. Kept: water-covered world, intelligent ocean-dwelling species living in groups, a mission that needs resources from them, experts on the society who propose the plan, the team's own observation program.
* **Why the source mechanism was replaced.** "Scarcity → concentration in fewer hands" has one output and is hard to picture. The new chain (rough sea → more members shelter at the gathering place → more crystals traded + a bigger dance) gives one mediator with two monotonic, easy-to-draw outputs, and an extreme level (storm) with a physical reason (noise) for one link to break.
* **Company.** Dr. Marsh's team became "a consulting company called Xenolink" so that all "the company" questions work unchanged.
* **Sample / lab test.** "Ask for a sample" became "ask Xenolink to arrange trial visits to the group"; "send the sample to your team's internal laboratory" became "send your team's own observers to watch the visits"; "Lab report from your team's lab" became "**Report from your team's observers**". The team observes E rather than setting it (weather cannot be controlled).
* **Stage 2.** "Biological processes (the ways living things work)" became "social processes (the ways groups live and work together)"; "chemical reactions" became "rules of behavior"; "as other life forms" became "as other groups".
* **Proper names.** The species is named once in Stage 1 ("the Velori") and in Stage 3, then mostly called "the group". Every mention of "Velori" can be replaced by "the species" if researchers prefer no names.
* **Weather words.** In the report the four weather words are colored (calm light blue, choppy teal, rough dark blue, stormy slate grey).
* **Team's message label.** The team's speech bubble icon is a diving helmet instead of a hard hat.
* **Utility question.** Vignette 1 asks about "the planet's coldest season"; here "the planet's stormiest weather".

### Open questions for the researchers

1. **Social reading.** Lay readers may read the group's behavior as choices and moods (e.g., "they trade less in storms because they are upset"). The callers explanation gives a non-mood reason, but check the open responses in the pilot.
2. **Side output relevance leakage.** A smaller dance might be read as a sign that the group is less friendly, which could make the dance anomaly feel relevant to future trade. The text says the dance "is harmless and has no practical use for your team"; consider adding "and does not show how the group feels about the team" if the pilot shows leakage.
3. **Delivery confound.** Some readers may think storms make trading hard for practical reasons. The observers record what the group trades at its gathering place during each visit; if needed, add "Your observers stay safely inside the gathering place during every visit."
4. **Name.** Keep "the Velori" or replace with "the species" everywhere.

## **Design**

Three-factor between-participants design.

| Cond | Order | Complexity | Evidence | Stage 1 | Stage 2 | Stage 3 | Stage 4 | Stage 5 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Evidence first | Low | Crystals | Common planet | LC planet | Explanation 1 | Evidence-Crystals | Explanation 2 |
| 2 | Evidence first | Low | Dance | Common planet | LC planet | Explanation 1 | Evidence-Dance | Explanation 2 |
| 3 | Evidence first | High | Crystals | Common planet | HC planet | Explanation 1 | Evidence-Crystals | Explanation 2 |
| 4 | Evidence first | High | Dance | Common planet | HC planet | Explanation 1 | Evidence-Dance | Explanation 2 |
| 5 | Elaboration first | Low | Crystals | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Crystals |
| 6 | Elaboration first | Low | Dance | Common planet | LC planet | Explanation 1 | Explanation 2 | Evidence-Dance |
| 7 | Elaboration first | High | Crystals | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Crystals |
| 8 | Elaboration first | High | Dance | Common planet | HC planet | Explanation 1 | Explanation 2 | Evidence-Dance |

In the question tables below, Pilot marks pilot-only questions and Main marks questions included in the main study. Alternative marks questions that are kept in this document as alternatives; they are not asked. All rating scales have 5 points.

The participant takes the role of a member of the mission team. Text in block quotes is a written message, shown as a speech bubble with its sender label (Xenolink's on the left in green with the company logo, the team's on the right in blue with a diving helmet). A block quote labelled "Report from your team's observers" is shown as a report box instead. All other text is the narrator's. Figures are shown below the text. On the two explanation pages, Xenolink's message refers to its picture in the text with brief pointers such as "see the left side of the picture". The observers' results picture is shown inside the report; the line marked *Picture note* is shown as a caption directly below it, says how to read it, and does not count toward the page's reading time. In the report, the four weather words are colored: calm in light blue, choppy in teal, rough in dark blue and stormy in slate grey.

Underlined parts are manipulated independently (50% per version).

Underlined text, which highlights the surprise, is displayed only half of the time. A participant sees either all of the underlined text (in the report and in the team's message to Xenolink) or none of it.

Underlined figure notes mark figures that have two versions, and the version shown is randomized.

In the pilot, each participant sees one of the two questions on the complexity of the group's processes after Stage 3 (how simple or complex the group is as a whole; how much more there is to know about how it works), chosen at random.

## **Randomization and timing (summary)**

Everything that is randomized, and the data column that records what was drawn:

| Randomized | Versions | Applies to | Data column |
| :---- | :---- | :---- | :---- |
| Condition (order × complexity × evidence) | 8 conditions | All participants | `cond`, `order`, `complexity`, `anomaly` (`crystals` / `dance`) |
| Evidence figure | Table only; table with line graphs | All participants | `evidence_figure` |
| Surprise text (underlined) | Shown; hidden | Evidence-first conditions | `surprise_text` |
| Order of the two Stage 2 question blocks | 2 orders | All participants | `order_planet_blocks` |
| Order of the answer options of the team's goal question | 24 orders ("I don't remember" always last) | All participants | `team_goal_option_order` |
| Order of the two relevance questions | 2 orders | Pilot | `order_relevance` |
| Which question on the complexity of the group's processes is shown after Stage 3 | 2 questions | Pilot | `group_question` |
| Order of the two agree / disagree statements about the callers explanation | 2 orders | Evidence-first conditions | `order_agree_statements` |
| Order of the complexity and utility blocks of the end evaluations (the source trust block always comes first) | 2 orders | All participants | `order_final_blocks` |

The condition, the evidence figure and the surprise text are crossed into 32 assignment cells that are filled in turn, so they stay balanced. Everything else is drawn separately for each participant, with every version equally likely. Nothing else is randomized: all other pages, questions and answer options keep the order of this document.

Reading time: the Continue button stays locked for 10 seconds on the instruction page. On each scenario page it stays locked for 1 second per 5 words of text, and for at least 10 seconds, with these exceptions. The observers' report stays locked for 6 seconds more (vignette 1: the lab report). Four pages have a set time, matching vignette 1's four set-time pages: the first page of Stage 3 (12 seconds), Xenolink's first message (25 seconds; vignette 1: Bioenergy's first message), the page where the team asks for trial visits (5 seconds; vignette 1: the page where the team asks for the sample) and the callers explanation (40 seconds; vignette 1: the algae explanation).

Open responses: each open-response question needs at least 50 characters. The final comments are optional.

Recorded timing: the time spent on every screen, and for every question the time of the first and of the last answer.

AI safeguards: same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Welcome screen (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Informed consent (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Instructions (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Stage 1: Common planet introduction (all conditions)**

You are a member of a mission team. Your team is planning to create a place for humans to live on an alien planet. The planet is covered by ocean. It is home to **an intelligent sea-dwelling species called the Velori, who live together in many groups**.

The planet and its Velori groups have been studied for years, and science now understands them very well.

*Figure: vignette6\_img1\_planet\_scene.png*
![](vignette6_images/vignette6_img1_planet_scene.png)

> *Figure spec (no image yet):* Wide planet scene split horizontally by the ocean surface. Top third: a water-covered alien planet (only ocean to the horizon, one or two pale ringed planets/moons in a light sky), a small floating human base (white rounded domes on a platform) with a small human team waving. Bottom two-thirds: a bright underwater scene with coral, sea plants and a few gathering-place domes in the distance; several Velori (small, friendly, rounded teal-blue sea creatures with large eyes, small fin-arms and round light spots on the body) swimming in small groups, one or two carrying gold six-sided crystals; a few small glowing blue spots. Optionally a human observer in a light-blue diving suit with a tablet watching from a distance. Cute cartoon style as in vignettes 1-3. No text. (Shared style notes in vignette6\_images/FIGURE\_SPECS.md.)

## **Stage 2: Complexity manipulation (Factor 2\)**

### **Low-complexity condition (cond 1, 2, 5, 6\)**

Scientific findings show that **social processes (the ways groups live and work together) on this planet are usually simple**.

These processes usually involve a few rules of behavior and only a few factors matter for what happens.

**In science, these processes have been studied for years and are very well understood.**

*Figure: vignette6\_img2\_low\_complex.png*
![](vignette6_images/vignette6_img2_low_complex.png)

> *Figure spec (no image yet):* Two panels side by side, as in vignette 2's img2. Left panel (about 1/3 width): two human observers in light-blue diving suits behind a large round underwater window, looking at Velori outside with interest; one points, one writes on a tablet. Right panel (about 2/3 width), title bar **"Simple social processes"**: three simple icons in a row (one Velori, one gold crystal, one wave symbol) joined by two or three straight one-way arrows that lead down to a small group of four Velori. Lots of empty space, very clean.

### **High-complexity condition (cond 3, 4, 7, 8\)**

Scientific findings show that **social processes (the ways groups live and work together) on this planet are usually complex**.

These processes usually involve many rules of behavior and several different factors influence what happens. The factors also affect each other in complicated ways. For example, the effect of one factor often changes when other factors change.

**Although complicated, these processes have been studied for years and are very well understood in science.**

*Figure: vignette6\_img2\_high\_complex.png*
![](vignette6_images/vignette6_img2_high_complex.png)

> *Figure spec (no image yet):* Same left panel as the low-complexity version. Right panel, title bar **"Complex social processes"**: eight or nine icons spread over the panel (a Velori, an older Velori with a shell crest, a young Velori, a crystal, a wave, a sea-plant/food icon, a sound-wave icon, a small dome, a light spot), connected by many curved two-headed arrows that cross each other; three arrows lead down into a small group of four Velori at the bottom. Same density of arrows as vignette 2's high-complexity picture.

### **Stage 2 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Perceived complexity of social processes | Overall, how simple or complex do you think the social processes on this planet are? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Perceived complexity of social processes | How many different factors do you think usually affect a social process on this planet? (1 \= Very few; 5 \= Very many) |
| Pilot | Perceived complexity of social processes | How much do you expect the effect of one factor to change when other factors change? (1 \= Not at all; 5 \= Very much) |
| Main | Perceived scientific understanding | How well does science understand the social processes on this planet? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand which factors affect these processes? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Perceived scientific understanding | How well does science understand how these factors affect one another? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The two question blocks (perceived complexity, perceived scientific understanding) are shown in random order. The order of the questions within a block is fixed. In the main study each block has one question, so this randomizes the order of the two questions.

## **Stage 3: Explanation 1 (all conditions)**

Your team is building a base on this planet. The planet's ocean has four kinds of weather: calm, choppy, rough, and stormy. Your team announces that it needs a way to **get sea crystals to power the base**. The Velori collect far more sea crystals than they need, and they are glad to trade them for fresh food that your team grows.

A consulting company called Xenolink recommends its plan to trade with one group of Velori. **Xenolink understands very well how this group works** because it has closely studied the group.

Scientific findings suggest that the group is as [simple / complex] as other groups on the planet.

*[simple / complex]: "simple" in the low-complexity conditions (cond 1, 2, 5, 6\), "complex" in the high-complexity conditions (cond 3, 4, 7, 8\).*

*Page break*

Xenolink writes to your team to recommend its plan.

> **From Xenolink to your team**
>
> We saw that your team is looking for a way to get sea crystals. We recommend our plan.
>
> Our plan uses part of the way of life of a specific group.
>
> In this group, **members bring the crystals they have collected to their gathering place and trade them for the food your team brings. When they gather, they also do a group dance: members swim together in a large circle** (see the left side of the picture). The dance is harmless and has no practical use for your team.
>
> **More members come to the gathering place when the sea is rougher**, because they shelter there from the waves (see the right side of the picture). **So in rougher weather, more members gather. When more members gather, the group trades more crystals and its dance circle is bigger.**

*Figure: vignette6\_img3\_explanation1.png*
![](vignette6_images/vignette6_img3_explanation1.png)

### **Stage 3 potential measurements**

* Whether participants encode their team's goal.
* Whether participants recognize the company as knowledgeable.
* Whether participants understand the initial explanation, including the relationship between the ocean weather and the number of members gathered.
* Whether participants use the explanation to expect more crystals traded and a bigger dance circle.
* Whether the planet's complexity framing carries over to this particular group.

### **Stage 3 questions**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Crystals prediction (cond 1, 2, 3, 4 only) | Compared with when the sea is **rough**, how many **crystals** would you expect the group to trade when the sea is **stormy**? (1 \= Many fewer crystals; 3 \= About the same number of crystals; 5 \= Many more crystals) |
| Main | Dance prediction (cond 1, 2, 3, 4 only) | Compared with when the sea is **rough**, how **big** would you expect the group's dance circle to be when the sea is **stormy**? (1 \= Much smaller; 3 \= About the same size; 5 \= Much bigger) |
| Main | Team's goal | What is your team's main reason for considering the plan? (To get sea crystals to power the base; To watch the group's dance; To study how the group's dance changes; To bring more members to the gathering place; I don't remember) |
| Pilot | Relevance of crystals | How important is the number of **crystals** traded for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Relevance of dance | How important is the **size of the group's dance** for your team's goal? (1 \= Not at all important; 5 \= Extremely important) |
| Pilot | Company knowledge | How well does the company understand how the group works? (1 \= Not well at all; 5 \= Very well) |
| Pilot | Complexity of the group's processes | Thinking about this group as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Pilot | Complexity of the group's processes | Besides what the company has said, how much more do you think there is to know about how this group works? (1 \= Nothing more; 5 \= A great deal more) |
| Pilot | Causal knowledge | In your own words, explain how the ocean weather, the number of members gathered, the crystals traded, and the dance are connected. (Open response) |
| Alternative | Alternative measure of causal knowledge: weather and members | According to the company, what happens to the number of members at the gathering place when the sea gets rougher? (Fewer members gather; About the same number of members gather; More members gather; I don't remember) |
| Alternative | Alternative measure of causal knowledge: members and outputs | According to the company, what happens when more members gather? (The group trades more crystals only; The dance circle gets bigger only; Both the group trades more crystals and the dance circle gets bigger; I don't remember) |

Presentation order:

* The answer options of the team's goal question are shown in random order, except that "I don't remember" is always last.
* The two relevance questions (crystals, dance) are shown in random order.
* Each participant sees one of the two questions on the complexity of the group's processes (how simple or complex the group is as a whole; how much more there is to know about how it works), chosen at random.

## **Stage 4, evidence-first conditions (cond 1, 2, 3, 4): Evidence**

Before deciding whether to use the plan, your team wants to make sure that the group trades crystals as explained.

So you ask Xenolink to arrange trial visits to the group.

Xenolink arranges the visits, and **you send your team's own observers to watch the visits**.

*Page break*

Your team's observers visit the group in four different kinds of ocean weather. **During the visits, more members gather when the sea is rougher, just as Xenolink described.**

### **High-goal-relevance condition (crystals anomaly, cond 1, 3\)**

> **Report from your team's observers**
>
> From calm to choppy to rough, the group trades more crystals and its dance circle is bigger<ins>, as expected</ins>.
>
> From rough to stormy, the group:
>
> * has an even bigger dance circle<ins>, as expected</ins>.
> * trades FEWER crystals than when the sea is rough. <ins>This is unexpected, because more members are gathered.</ins>
>
> *Figure: vignette6\_img4\_evidence\_crystals\_anomaly.png* or *vignette6\_img4\_evidence\_crystals\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette6_images/vignette6_img4_evidence_crystals_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from calm on the left to stormy on the right. More small creatures mean more members gathered, more dancers in the ring mean a bigger dance circle, and more gold crystals mean more crystals traded.*

>

### **Low-goal-relevance condition (dance anomaly, cond 2, 4\)**

> **Report from your team's observers**
>
> From calm to choppy to rough, the group trades more crystals and its dance circle is bigger<ins>, as expected</ins>.
>
> From rough to stormy, the group:
>
> * trades even more crystals<ins>, as expected</ins>.
> * has a SMALLER dance circle than when the sea is rough. <ins>This is unexpected, because more members are gathered.</ins>
>
> *Figure: vignette6\_img4\_evidence\_dance\_anomaly.png* or *vignette6\_img4\_evidence\_dance\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette6_images/vignette6_img4_evidence_dance_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from calm on the left to stormy on the right. More small creatures mean more members gathered, more dancers in the ring mean a bigger dance circle, and more gold crystals mean more crystals traded.*

>

### **Stage 4 potential measurements (evidence-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 4 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Observed crystals traded | How many crystals did the group trade when the sea was stormy, compared with when it was rough? (Fewer crystals; About the same number of crystals; More crystals; I don't remember) |
| Main | Observed dance | How big was the group's dance circle when the sea was stormy, compared with when it was rough? (Smaller; About the same size; Bigger; I don't remember) |
| Pilot | Inquiry | Would you ask Xenolink to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Members gathered | How many members gathered when the sea was stormy, compared with when it was rough? (Fewer members; About the same number of members; More members; I don't remember) |
| Pilot | Anomaly relevance, crystals anomaly version (cond 1, 3\) | The group trades fewer crystals when the sea is stormy. How much does this matter for your team's goal of getting crystals to power the base? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, dance anomaly version (cond 2, 4\) | The group's dance circle is smaller when the sea is stormy. How much does this matter for your team's goal of getting crystals to power the base? (1 \= Not at all; 5 \= Very much) |

## **Stage 5, evidence-first conditions (cond 1, 2, 3, 4): Elaboration (explanation 2)**

Your team decides to ask Xenolink about the visits.

### **High-goal-relevance condition (crystals anomaly, cond 1, 3\)**

> **From your team to Xenolink**
>
> We watched the visits. When the sea was stormy, the group traded fewer crystals than when it was rough. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Xenolink replies.

> **From Xenolink to your team**
>
> Thank you for reaching out about your visits. This is because:
>
> **The group can trade crystals only with the help of the callers.** Callers are a few older members who organize the group by calling out to the others.
>
> **The callers need to be heard to do their job.** When the callers can be heard, a larger gathering lets them organize more trading. When the water is too noisy, the callers cannot be heard, and the group trades fewer crystals.
>
> As the sea gets rougher, more members gather, and the callers organize the extra members to bring more crystals to trade (see the left side of the picture).
>
> **But when the sea is stormy, the crashing waves make the water too noisy, so the callers cannot be heard. As a result, the callers cannot organize the trading, and the group trades fewer crystals**, even though more members are gathered (see the right side of the picture).
>
> **The group's dance does not need the callers.** Members join the dance on their own when they see others dancing. So the dance circle keeps getting bigger as the sea gets rougher.

*Figure: vignette6\_img5\_explanation2\_crystals\_anomaly.png*
![](vignette6_images/vignette6_img5_explanation2_crystals_anomaly.png)

### **Low-goal-relevance condition (dance anomaly, cond 2, 4\)**

> **From your team to Xenolink**
>
> We watched the visits. When the sea was stormy, the group's dance circle was smaller than when it was rough. <ins>This is not what we expected.</ins> Can you explain why?

*Page break*

Xenolink replies.

> **From Xenolink to your team**
>
> Thank you for reaching out about your visits. This is because:
>
> **The group can form its dance circle only with the help of the callers.** Callers are a few older members who organize the group by calling out to the others.
>
> **The callers need to be heard to do their job.** When the callers can be heard, a larger gathering lets them bring more members into the dance. When the water is too noisy, the callers cannot be heard, and the dance circle is smaller.
>
> As the sea gets rougher, more members gather, and the callers bring the extra members into the dance (see the left side of the picture).
>
> **But when the sea is stormy, the crashing waves make the water too noisy, so the callers cannot be heard. As a result, the callers cannot organize the dance, and the dance circle is smaller**, even though more members are gathered (see the right side of the picture).
>
> **The group's trading does not need the callers.** Members bring crystals to trade on their own. So the group keeps trading more crystals as the sea gets rougher.

*Figure: vignette6\_img5\_explanation2\_dance\_anomaly.png*
![](vignette6_images/vignette6_img5_explanation2_dance_anomaly.png)

### **Stage 5 potential measurements (evidence-first)**

* Whether participants understand why the one output decreases.
* Whether participants think that the company knew the mechanism in advance.

### **Stage 5 questions (evidence-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Causal knowledge: dependence on callers | Which of these can the group do only with the help of the callers? (Trade crystals only; Form the dance circle only; Both trade crystals and form the dance circle; Neither; I don't remember) |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the plan, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this group as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this group works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how many crystals this group trades? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the plan supply crystals to the base in the planet's stormiest weather? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this plan for getting crystals to power the base? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this plan? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the callers explain the observers' results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the callers are the real reason for the results when the sea was stormy? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company's explanation about the callers is a reasonable addition to its first message. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 2 evaluations | How much do you agree or disagree with this statement? The company seems to be making excuses for the observers' results. (1 \= Strongly disagree; 5 \= Strongly agree) |
| Main | Further measure: explanation 1 counterfactual evaluations | Should the company have mentioned the callers in its first message? (1 \= Definitely not; 5 \= Definitely yes) |
| Main | Further measure: explanation 1 counterfactual evaluations | How acceptable was it for the company to leave the callers out of its first message? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Pilot | Causal knowledge: explain the decrease, crystals anomaly version (cond 1, 3\) | Why does the group trade fewer crystals when the sea is stormy, even though more members are gathered? (Open response) |
| Pilot | Causal knowledge: explain the decrease, dance anomaly version (cond 2, 4\) | Why is the group's dance circle smaller when the sea is stormy, even though more members are gathered? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, crystals anomaly version (cond 1, 3\) | Why does the group's dance circle keep getting bigger when the sea is stormy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, dance anomaly version (cond 2, 4\) | Why does the group keep trading more crystals when the sea is stormy? (Open response) |
| Pilot | Knowledge check | How likely is it that the company already knew about the callers when it sent its first message? (1 \= Very unlikely; 5 \= Very likely) |
| Alternative | Alternative measure of causal knowledge: noise | According to the company, how noisy is the water when the sea is stormy, compared with when it is rough? (Less noisy; About as noisy; Noisier; I don't remember) |
| Alternative | Alternative measure of causal knowledge: callers heard | According to the company, what happens to the callers when the water is too noisy? (They cannot be heard; They are heard about as well; They are heard better; I don't remember) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, except as noted below, so the decision question comes after these three blocks.
* The two statements that participants rate their agreement with ("a reasonable addition to its first message"; "making excuses for the observers' results") are shown in random order.

## **Stage 4, elaboration-first conditions (cond 5, 6, 7, 8): Elaboration (explanation 2)**

Xenolink's message continues.

### **High-goal-relevance condition (crystals anomaly, cond 5, 7\)**

> **From Xenolink to your team (continued)**
>
> **The group can trade crystals only with the help of the callers.** Callers are a few older members who organize the group by calling out to the others.
>
> **The callers need to be heard to do their job.** When the callers can be heard, a larger gathering lets them organize more trading. When the water is too noisy, the callers cannot be heard, and the group trades fewer crystals.
>
> As the sea gets rougher, more members gather, and the callers organize the extra members to bring more crystals to trade (see the left side of the picture).
>
> **But when the sea is stormy, the crashing waves make the water too noisy, so the callers cannot be heard. As a result, the callers cannot organize the trading, and the group trades fewer crystals**, even though more members are gathered (see the right side of the picture).
>
> **The group's dance does not need the callers.** Members join the dance on their own when they see others dancing. So the dance circle keeps getting bigger as the sea gets rougher.

*Figure: vignette6\_img5\_explanation2\_crystals\_anomaly.png*
![](vignette6_images/vignette6_img5_explanation2_crystals_anomaly.png)

### **Low-goal-relevance condition (dance anomaly, cond 6, 8\)**

> **From Xenolink to your team (continued)**
>
> **The group can form its dance circle only with the help of the callers.** Callers are a few older members who organize the group by calling out to the others.
>
> **The callers need to be heard to do their job.** When the callers can be heard, a larger gathering lets them bring more members into the dance. When the water is too noisy, the callers cannot be heard, and the dance circle is smaller.
>
> As the sea gets rougher, more members gather, and the callers bring the extra members into the dance (see the left side of the picture).
>
> **But when the sea is stormy, the crashing waves make the water too noisy, so the callers cannot be heard. As a result, the callers cannot organize the dance, and the dance circle is smaller**, even though more members are gathered (see the right side of the picture).
>
> **The group's trading does not need the callers.** Members bring crystals to trade on their own. So the group keeps trading more crystals as the sea gets rougher.

*Figure: vignette6\_img5\_explanation2\_dance\_anomaly.png*
![](vignette6_images/vignette6_img5_explanation2_dance_anomaly.png)

### **Stage 4 potential measurements (elaboration-first)**

* Whether participants understand the additional mechanism.
* Whether participants anticipate the later pattern.

### **Stage 4 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Crystals prediction | Compared with when the sea is **rough**, how many **crystals** would you expect the group to trade when the sea is **stormy**? (1 \= Many fewer crystals; 3 \= About the same number of crystals; 5 \= Many more crystals) |
| Main | Dance prediction | Compared with when the sea is **rough**, how **big** would you expect the group's dance circle to be when the sea is **stormy**? (1 \= Much smaller; 3 \= About the same size; 5 \= Much bigger) |
| Main | Causal knowledge: dependence on callers | Which of these can the group do only with the help of the callers? (Trade crystals only; Form the dance circle only; Both trade crystals and form the dance circle; Neither; I don't remember) |
| Pilot | Causal knowledge: explain the decrease, crystals anomaly version (cond 5, 7\) | Why does the group trade fewer crystals when the sea is stormy, even though more members are gathered? (Open response) |
| Pilot | Causal knowledge: explain the decrease, dance anomaly version (cond 6, 8\) | Why is the group's dance circle smaller when the sea is stormy, even though more members are gathered? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, crystals anomaly version (cond 5, 7\) | Why does the group's dance circle keep getting bigger when the sea is stormy? (Open response) |
| Pilot | Causal knowledge: explain the continuing increase, dance anomaly version (cond 6, 8\) | Why does the group keep trading more crystals when the sea is stormy? (Open response) |
| Alternative | Alternative measure of causal knowledge: noise | According to the company, how noisy is the water when the sea is stormy, compared with when it is rough? (Less noisy; About as noisy; Noisier; I don't remember) |
| Alternative | Alternative measure of causal knowledge: callers heard | According to the company, what happens to the callers when the water is too noisy? (They cannot be heard; They are heard about as well; They are heard better; I don't remember) |

## **Stage 5, elaboration-first conditions (cond 5, 6, 7, 8): Evidence**

Before deciding whether to use the plan, your team wants to make sure that the group trades crystals as explained.

So you ask Xenolink to arrange trial visits to the group.

Xenolink arranges the visits, and **you send your team's own observers to watch the visits**.

*Page break*

Your team's observers visit the group in four different kinds of ocean weather. **During the visits, more members gather when the sea is rougher, just as Xenolink described.**

### **High-goal-relevance condition (crystals anomaly, cond 5, 7\)**

> **Report from your team's observers**
>
> From calm to choppy to rough, the group trades more crystals and its dance circle is bigger.
>
> From rough to stormy, the group:
>
> * has an even bigger dance circle.
> * trades FEWER crystals than when the sea is rough.
>
> *Figure: vignette6\_img4\_evidence\_crystals\_anomaly.png* or *vignette6\_img4\_evidence\_crystals\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette6_images/vignette6_img4_evidence_crystals_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from calm on the left to stormy on the right. More small creatures mean more members gathered, more dancers in the ring mean a bigger dance circle, and more gold crystals mean more crystals traded.*

### **Low-goal-relevance condition (dance anomaly, cond 6, 8\)**

> **Report from your team's observers**
>
> From calm to choppy to rough, the group trades more crystals and its dance circle is bigger.
>
> From rough to stormy, the group:
>
> * trades even more crystals.
> * has a SMALLER dance circle than when the sea is rough.
>
> *Figure: vignette6\_img4\_evidence\_dance\_anomaly.png* or *vignette6\_img4\_evidence\_dance\_anomaly\_line.png <ins>(randomize the two versions)</ins>.*
> ![](vignette6_images/vignette6_img4_evidence_dance_anomaly.png)
>
> *Picture note (shown below the picture): In the picture above, the results go from calm on the left to stormy on the right. More small creatures mean more members gathered, more dancers in the ring mean a bigger dance circle, and more gold crystals mean more crystals traded.*

### **Stage 5 potential measurements (elaboration-first)**

* Whether participants find the evidence surprising.
* Whether participants see the evidence as relevant to their team's goal.

### **Stage 5 questions (elaboration-first)**

| Use | Measure | Question |
| :---- | :---- | :---- |
| Main | Source trust / Cooperativeness (primary) | How much do you **trust** the company to tell your team what it needs to know? (1 \= Not at all; 5 \= Completely) |
| Main | Source trust / Cooperativeness (primary), reverse-coded | When explaining the plan, how much did the company **fail to explain** what is best for your team? (1 \= Not at all; 5 \= Very much) |
| Main | Source trust / Cooperativeness (primary) | When the company chose what to explain, how much was it **trying to help** your team make a good decision? (1 \= Not at all; 5 \= Very much) |
| Main | Complexity (primary) | Thinking about this group as a whole, not just what the company has said, how simple or complex do you expect it to be? (1 \= Very simple; 5 \= Very complex) |
| Main | Complexity (primary) | Besides what the company has said, how much more do you think there is to know about how this group works? (1 \= Nothing more; 5 \= A great deal more) |
| Main | Complexity (primary) | Besides what the company has said, how likely is it that other factors affect how many crystals this group trades? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Utility (secondary control) | How well would the plan supply crystals to the base in the planet's stormiest weather? (1 \= Not well at all; 5 \= Very well) |
| Main | Utility (secondary control) | How good is this plan for getting crystals to power the base? (1 \= Not at all good; 5 \= Very good) |
| Main | Decision | How likely would you be to recommend that your team use this plan? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How well does the company's explanation about the callers explain the observers' results? (1 \= Not well at all; 5 \= Very well) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the callers are the real reason for the results when the sea was stormy? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 2 evaluations | How likely is it that the company's explanation about the callers is true? (1 \= Very unlikely; 5 \= Very likely) |
| Main | Further measure: explanation 1 counterfactual evaluations | How necessary was it for the company to add its explanation about the callers? (1 \= Not at all necessary; 5 \= Absolutely necessary) |
| Main | Further measure: explanation 1 counterfactual evaluations | Suppose the company had not mentioned the callers. How acceptable would that have been? (1 \= Not at all acceptable; 5 \= Completely acceptable) |
| Main | Observed crystals traded | How many crystals did the group trade when the sea was stormy, compared with when it was rough? (Fewer crystals; About the same number of crystals; More crystals; I don't remember) |
| Main | Observed dance | How big was the group's dance circle when the sea was stormy, compared with when it was rough? (Smaller; About the same size; Bigger; I don't remember) |
| Pilot | Inquiry | Would you ask Xenolink to explain this result further? (Yes; No) |
| Pilot | Difference from expectations / Surprise | How different are these results from what you expected based on the company's message? (1 \= Not at all different; 5 \= Extremely different) |
| Pilot | Members gathered | How many members gathered when the sea was stormy, compared with when it was rough? (Fewer members; About the same number of members; More members; I don't remember) |
| Pilot | Anomaly relevance, crystals anomaly version (cond 5, 7\) | The group trades fewer crystals when the sea is stormy. How much does this matter for your team's goal of getting crystals to power the base? (1 \= Not at all; 5 \= Very much) |
| Pilot | Anomaly relevance, dance anomaly version (cond 6, 8\) | The group's dance circle is smaller when the sea is stormy. How much does this matter for your team's goal of getting crystals to power the base? (1 \= Not at all; 5 \= Very much) |
| Pilot | Company knowledge | How well does the company understand how the group works? (1 \= Not well at all; 5 \= Very well) |

Presentation order:

* The Source trust / Cooperativeness (primary) block is always shown first. The Complexity (primary) and Utility (secondary control) blocks follow it in random order. The order of the questions within a block is fixed. All other questions follow the order of the table, so the decision question comes after these three blocks.

## **Final comments (all conditions)**

Same as Vignette 1 (see explanation_revision_pilot1/explanation_revision_pilot1_vignette1_script.md).

## **Debrief (all conditions)**

**You have completed the study**

Thank you for taking part. The planet, the Velori, the group and the company in the scenario are fictional.

We are studying how people think about explanations of how things work, and how they judge the people who give those explanations.
