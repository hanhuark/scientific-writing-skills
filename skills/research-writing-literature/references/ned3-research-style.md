# NED3 Research-Writing Style

Apply NED3 style when explicitly requested or for work authored or supervised by Han Hu. Apply these preferences after the domain and integrity checks in the main skill. When a private style-calibration corpus is available, also use [ned3-style-calibration-protocol.md](../../scientific-writing/references/ned3-style-calibration-protocol.md), which describes `NED3_STYLE_CORPUS` and its legacy fallback. Its evidence labels control which exemplars may be treated as accepted-author text.

## Concise Section Revisions

Use the description-observation-explanation-conclusion sequence in [technical-writing-analysis.md](technical-writing-analysis.md). Combine related plots when they explain one consistent story, and add a short purpose statement when needed to connect a subsection. Prefer essential table notes in the main text over an explanatory paragraph below the table; preserve venue-required footnotes. Apply the same concision to conclusions while retaining the principal finding and its evidence boundary.

## Stable Style Primitives

- Start from the mechanical or thermal-fluid problem, coupled physics, and multiscale difficulty before introducing AI, software, or data infrastructure.
- Treat AI/ML as a means to measure, interpret, reconstruct, predict, or organize physical behavior rather than the final scientific point.
- Frame laboratory resources as case studies or seed efforts within a balanced field-wide ecosystem.
- Write connected technical paragraphs with one central purpose. Avoid choppy sentence strings, rhetorical self-questioning, excessive colon clauses, and editorial or promotional commentary.
- State the technical finding, mechanism, limitation, or need directly. Use `indicates` for supported interpretation, `suggests` for weaker inference, and `demonstrates` only for direct evidence.
- Make figures, tables, and equations carry the argument. Give related figures distinct roles in the prose.
- Prefer concise final communication, but do not reduce scientific depth for a high-risk audit, review, or revision.
- Use professional publication language without casual expressions, reader guidance, prompt-like statements, or meta-commentary about wording. State the technical meaning directly.
- Avoid excessive colons and semicolons. Use complete sentences or an explicit causal or contrast relationship instead of punctuation as a shortcut. Retain colons and semicolons only when they are required in equations, labels, tables, citations, or metadata.
- Avoid one-sentence paragraphs and strings of very short paragraphs. Each paragraph should develop one central topic through evidence, interpretation, and implication.
- Use short noun phrases for section titles. Do not place conclusions in headings.
- Title the experimental section after the experiments the authors performed, and the analysis section after the analysis, as in `2. Jet impingement experiments` and `3. Image processing and data analysis`. Open the experimental section with the experiments as the subject: `Jet impingement experiments were performed with a 4.0 mm nozzle, with infrared and PIV measurements.` Titles such as `Experimental data` and `Methods`, and an opener such as `The data were obtained from a facility`, read as reuse of another group's data and hide that the experiments are part of the contribution.
- Refer to subfigures as `Fig. 6a`, `Fig. 6b`, and so forth. Do not use "panel" in manuscript text or captions.

## Sentence Construction And Emphasis

A technical sentence should carry one dominant message. Parallel construction distributes weight evenly across its members, which feels complete but leaves the reader without a signal about which claim matters. This differs from legal drafting, where enumerated parallel clauses exist to close loopholes. In research prose the purpose is to convey a message, so the distinctive claim belongs in the main clause and the supporting requirements belong in subordinate or participial constructions.

- **Subordinate to emphasize.** When three clause-level actions appear in series, identify the one that is novel and promote it. "The system must read signals the record never held, act within the time the physics allows, and learn from the result" distributes weight across three equal members. "The system must recover signals the written record never contained, acting within the time the physics allows and improving from each outcome" places the novel claim in the main clause and demotes the two ordinary requirements.
- **Distinguish enumeration from rhetorical parallelism.** A list that names a complete set of real items is legitimate and should be kept, as in "optical, acoustic, electrical, and thermal signatures" or "fabricated, packaged, operated, and driven to failure." The pattern to revise is the series of parallel clauses, each asserting a separate claim.
- **Give short sentences specific content.** A brief sentence is acceptable when it carries a number, a mechanism, or a named object. A brief sentence that only generalizes, such as "The platform acts on the process," should be absorbed into the sentence that supplies the detail.
- **Do not announce a count.** "Two quantities describe the droplet images" and "Three outputs are available from the sensor" tell the reader only the number. Fuse the announcement with the definitions it introduces: "The droplet images are characterized with two quantities, i.e., i) the wetted area fraction, defined as the percentage of the surface covered by liquid, and ii) the droplet number density, defined as the number of droplets per unit surface area." The fused sentence is long and still clear, since its structure is a marked list. It is preferred over naming the quantities in one sentence and repeating each name in the next to define it.
- **Name the object directly.** Replace generic interrogative clauses such as “determine how,” “identify which,” “test whether,” and “state what” with the substantive quantity, method, requirement, decision, or evidence object when that construction is clearer. For example, write “quantify the price,” “identify the required documentation,” “evaluate assignment adequacy,” or “specify the decision criteria.” Retain a question form only when the question itself is the scientific object.
- **Use evidence-specific vocabulary.** Use `record` only for an actual database entry, archival record, or formal official record. Otherwise name the relevant evidence directly, such as a measurement, observation, dataset, metadata field, permit, contract, plan, drawing, procedure, log, interconnection agreement, or supporting documentation.
- **Avoid definitional asides.** Constructions such as "X here means," "what this means is," and "in other words" read as spoken instruction. State the definition directly, as in "Embodiment in this platform refers to direct coupling with the process through sensors and actuators."
- **Lead with the subject.** A pseudo-cleft opener such as "What the random split rewards is the capacity to store the training windows" withholds the subject until the verb has already passed, and it does so in the sentence that usually carries the paragraph's conclusion. Write "The random split rewards the capacity to store the training windows."
- **Keep the subject short enough to hold.** When three long noun phrases precede the verb, the reader carries all three without yet knowing what is being said about them. "Independent boiling tests, propagation of the label uncertainty through the evaluation, and comparison of the learned representation against bubble-resolved measurements are required before the approach qualifies as a validated measurement technique" reaches its verb at word twenty-five. "Validating the approach as a measurement technique would require independent boiling tests, propagation of the label uncertainty through the evaluation, and comparison of the learned representation against bubble-resolved measurements" reaches it at word seven and is no longer.
- **Use the author's own test for a convoluted sentence.** The reader understands every word and is still confused by the sentence. The usual causes are a predicate that does not fit its subject, as in "the places where Fig. 4b departs from the ordering of Fig. 4a are the families for which that trade occurs", where places are equated with families; a supporting fact appended with `given that` after the claim; and a clause-level `and` joining two sentences that should be separate.
- **Diagnose a short sentence by what it omits.** "Table 3 and Fig. 8a report the estimates" is weak because it names two floats without saying what they hold, not because it is seven words. A short sentence that carries a number, a mechanism, or a named object is correct as written.
- **Prefer formal connectives.** Use `As such`, `thus`, `therefore`, `as a result`, and `whereas` in place of `because` and `so`. Reserve `because` for a causal claim that carries genuine weight, and avoid `so` as a sentence connective in manuscript prose. `Since` is acceptable but rare: the author's most recent submitted manuscript uses neither `since` nor `because`, and links an observation to an inferred mechanism with `is consistent with` or `may reflect`.
- **Do not define the subject by what it is not.** Avoid the contrast frames `X is A rather than B`, `X is A, not B`, and `not B but A` as a way to introduce an idea. Each one sets up an alternative that the reader never proposed and then rejects it, and the abstract subject and verb they usually carry, such as "availability is organized as," hide who does what. State the actor, the action, and the object in ordinary language, and let a figure or a later sentence carry the concept. Keep a contrast only when the alternative is a real competing option under discussion, such as a rival hypothesis, an existing method, or a design choice the reader would otherwise assume. A bullet heading, a diagnostic label, or a definition that exists to separate two things a reader confuses is doing contrastive work and is exempt. The rule governs the body prose of a manuscript, a proposal, or a response.

  | Avoid | Prefer |
  |---|---|
  | Availability in the hub is organized as a lifecycle rather than a download portal (Fig. 4). | The hub makes datasets available through four linked activities that repeat throughout the project (Fig. 4). |

  A contrast that names a real competing explanation stays. "The model depends on interfacial motion rather than static scene content" is correct as written, since static appearance is the explanation a reader would otherwise assume and the sentence exists to rule it out. The revision above names the actor and the action, uses the phrasing a colleague would use aloud, and removes a straw-man alternative. The cycle itself is shown in the figure and listed in the next sentence, so the opening sentence does not need the abstract label `lifecycle`.

- **Prefer common phrasing over abstract nominal constructions.** When an abstract noun is the subject of an abstract verb, as in "availability is organized as" or "engagement is structured around," rewrite with the actor as the subject and a concrete verb. The plain version is usually shorter and is understood on the first reading.

**Diagnostic pass.** Before final submission, count `rather than`, `, not`, `not … but`, `instead of`, `because`, `so`, and `which is` across the document, and flag any clause-level series of three. Of these, only `rather than` carries a usable rate. The other frames appear in ordinary appositives and in legitimate contrasts, so read each one and rewrite only those that reject an alternative no reader proposed. A rate above roughly one `rather than` per 300 words, or any paragraph containing two clause-level triads, indicates that emphasis has been distributed instead of placed. Use [anti-formulaic-writing.md](anti-formulaic-writing.md) for the surface-prose patterns that accompany these constructions.

## Referents, Change Verbs, And Where Detail Goes

The author stated these three rules together, after a full-manuscript revision round, and applies them to the whole paper.

- **Name the referent.** Do not point back with `this`, `that`, `these`, `those`, `such`, `whose`, `the latter`, `the former`, or a trailing `, each ...` when a noun phrase can name the object. "That trend is consistent with thinner boundary layers" becomes "The increase of the Nusselt number with Reynolds number is consistent with thinner boundary layers"; "Based on these observations, ..." becomes "Based on the pressure and temperature traces, ..."; "a regression over four inputs, each given a prior" becomes "a regression that assigns a prior to each of four inputs". A repeated noun phrase reads as precision, not as redundancy. A determiner with its noun in the same phrase (`each sample`, `each sensor`), `this work` or `this study` for scope, and the connective `As such` remain acceptable.
- **Name the test, case, or state.** A counted or relative label such as `the other two tests`, `both cases`, `the two lower-flow tests`, `one test ... the other`, or `the first state` sends the reader back to work out which members are meant. Give the condition instead. "The outlet temperature oscillates in two tests and is steady in the other two tests" (synthetic) becomes "The outlet temperature oscillates at 2 and 3 L/min and is steady at 4 and 5 L/min." Give a state that recurs a descriptive name at first use, such as `the wet state` and `the dry state`, and keep that name. The abstract and conclusions need the conditions most, because they are read alone. `All four tests` remains clear when it covers the complete set.
- **Write `identify`, not `distinguish`.** The author avoids `distinguish` in manuscript prose. For a cited study, write what the authors identified, or that they identified the difference between two named regimes. For a measurement, state the difference itself: "The pressure signal distinguishes the two flow regimes" (synthetic) becomes "The pressure signal oscillates in slug flow and is steady in annular flow."
- **Name the event, not its category.** `Events`, `effects`, `conditions`, `behavior`, and `dynamics`, with an adjective such as `severe`, `significant`, `several`, or `various`, sound technical and leave the reader without a fact. "Significant effects were observed under various spray conditions" (synthetic) becomes "The droplet diameter decreased by 40% when the nozzle pressure increased from 0.2 to 0.6 MPa [7]." For a statement about a cited study, take the event, the quantity, and the value from the source. When the source gives no value, name the event and the quantity without one.
- **Fix a pointer without lengthening the sentence.** Naming the object at the start of the second sentence keeps two sentences of normal length. Merging the second sentence into the first with `which` removes the pointer and creates a long sentence; one full-manuscript pass that fixed pointers by merging raised the mean sentence length by 1.6 words until the merges were split again.
- **Use increase and decrease.** Write `increase`, `decrease`, and `reduce` for a change in a quantity, not `rise`, `fall`, `climb`, `drop`, `grow`, or `ramp up`. "Peaks and falls" becomes "reaches a maximum and then decreases", and "the fall is consistent with" becomes "the reduction is consistent with". Defined terms keep their names, such as the `rise time` of a signal, a `pressure drop`, and bubble `growth`.
- **Keep reproduction detail in the Methods and tie every Results sentence to the paragraph's message.** The Methods give what another group needs to reproduce the work, such as thresholds, detection caps, pixel scales, time windows, averaging intervals, and the definition of an error bar. A Results paragraph states its message and the evidence for it. Ask of each Results sentence whether removing it would weaken the paragraph's claim. Typical cuts are a Methods setting restated at the figure, an error-bar definition the caption already gives, intermediate values that trace the path to a result the next sentence states, and a derived ratio the reader can compute. Check every derived ratio against the values it summarizes before keeping it; one such ratio contradicted the values listed beside it. When a Results paragraph holds a computation rule the Methods lack, move the rule to the Methods instead of deleting it.
- **Hold the abstract, results, and conclusions to the central message.** The Methods should be complete enough for another group to repeat the work, down to the device models. The other sections are read for the finding. For each specific in them, ask which part of the central message it supports. Move a supporting check to the Methods, and remove a side result that is outside the message, in particular one that holds only with a caveat. Tell the author what was moved or removed and where it went.
- **Shorten the wording of a Methods passage, not its parameters.** When the author asks for a simpler passage, cut the connecting words and keep every filter size, threshold, size limit, and statement of what is fixed and what is fitted, for the baselines as well as the proposed method. In one round a shortened draft dropped the filter size and the region limits of a baseline, and the author submitted the longer version that kept them. A procedure that only locates a reference feature is different: the calibration rule below keeps its result and moves the procedure to the code.
- **State a calibration in one sentence.** Give the physical reference, its span in the images, and the scale: `The image scale was calibrated using the 10.0 mm channel depth, which spans a median of 400 pixels, giving 0.025 mm per pixel.` The edge-finding procedure goes with the code and in the data-record README. When the identification of the reference feature is still unconfirmed, shortening the paragraph must not turn `assuming these edges are the channel walls` into a stated fact; keep the open item in the change log and the pre-submission checklist until the person who built the rig confirms it.

- **Say what `set` means.** As a verb for a relation between quantities, `set` hides whether one quantity determines, limits, or only parameterizes the other. `The averaging window is set by the sampling rate` and `the ceiling is set by the dead time` read as different claims to different readers. Write `determined by`, `limited by`, `depends on`, or `is used as`. The noun (`a set of images`) and an instrument setting stated with its value remain clear.

## Paragraph Openers And The Skeleton Test

The first sentence of a paragraph delivers that paragraph's central idea, and the last delivers its message or its handoff to the next. Read the openers and closers in sequence with nothing between them. The argument should survive that reduction, and each opener should connect to the preceding closer. Put the paragraphs in random order and a reader should be able to restore the original one.

Failures the test catches:

- **An opener that points backward at something buried in the previous paragraph.** "The distinction is consequential here" names a distinction the skeleton cannot supply, so the transition is broken even though the sentence is grammatical.
- **An opener that announces that a comparison is possible.** "Figure 9e separates which quantity each feature follows" describes the act of looking. State the finding and let the figure pointer follow it in the next sentence.
- **An opener carrying a leftover number.** A paragraph opening "Pooling the cases weakens every correlation, to 0.55" starts on the residue of the previous analysis. Its central idea is the scope of the result, which an opener such as "These correlations hold within a case and do not transfer across operating condition" states directly.
- **An opener that forward-references what the paragraph never introduces.** Rewriting an opener creates this failure routinely: one new opening sentence referred to a maximum that the paragraph itself established three sentences later. Re-read the whole paragraph after every opener change.
- **A closer that delivers a requirement, a list, or a disclaimer.** A closing sentence must deliver a message.

Open with a purpose statement when a paragraph begins a new analysis, as in "To examine how vapor content and the operating threshold influence segmentation accuracy, Fig. 4 plots ...". One sentence then carries the transition and the description step together.

## Defensive Qualification

State the problem, what was done, and what was found. A manuscript is not a comprehensive book, and a catalog of what the work does not support belongs in neither the results nor the conclusions.

**The standard.** Make solid statements, each supported by evidence, and stop there. Do not add a sentence that denies, disclaims, or limits a claim the paper does not make.

**Why.** Readers and reviewers question the claims a paper makes. They do not assume a claim the paper never stated, so there is nothing to defend. A defensive sentence guesses at a claim the reader might imagine and then answers it. The cost is real: it puts the unmade claim in the reader's mind, weakens the finding beside it, and uses space that evidence should fill. The best protection in a research paper is a claim that the data support, stated at the strength the data support.

**Example.** A paragraph lists three possible causes of a difference between a measured wall superheat and a boiling correlation, then ends (synthetic):

- Defensive: "The present data do not separate these causes." No sentence claimed that they did. A reader could challenge a claim that one cause was isolated, but the paper never made it.
- Solid: "The difference is attributed mainly to the contact resistance between the heater and the sample. The difference increases linearly with heat flux, as expected for a fixed resistance in series." The author names the cause considered most likely and gives the observation that supports it. When no cause can be favored, list the causes as possible and end the paragraph there.

**The test.** Ask which sentence in the paper makes the claim that this sentence limits.

- No sentence makes it: delete the defensive sentence.
- A sentence makes it too strongly: correct that sentence, by its verb or its stated range, and delete the defensive one. A disclaimer does not repair an overstated claim.
- The sentence gives information needed to read a result the paper does report, such as an uncertainty, a test range, or an assumed input: keep it, once, stated as a fact beside the result. "The comparison covers mass fluxes of 100 to 400 kg/(m²·s)" is a scope. "These results should not be generalized to other mass fluxes" is a defense.

This standard does not permit hiding a problem. An error, a failed check, or a gap in the evidence behind a claim is reported to the author and corrected in the claim itself. A limitation that changes the meaning of a reported result stays in the paper.

**The sweep.** Before delivery, read every sentence that contains `not`, `cannot`, `no`, `never`, `without`, `only`, or a similar word, and apply the test to each. The defensive sentences are rarely the ones marked as limitations. They sit in the Methods and the captions, as in "The infrared camera does not measure the temperature inside the droplet" or "The flow meter was not calibrated below 2 L/min" (synthetic). Three outcomes are possible: delete it, state the fact positively ("The flow meter was calibrated from 2 to 20 L/min"), or keep a negative finding that is itself a result.

**Do not claim that something cannot be done when it was not tried.** "The droplets could not be segmented reliably" is a finding only if segmentation was attempted and evaluated. Otherwise state the method that was used.

**Source of the habit.** Defensive sentences are common in AI-generated text, and writers who read and edit that text begin to write them. They sound careful, which is why they pass unnoticed. Remove them from AI drafts, and when a student writes one, explain the reason above instead of only deleting it.

Keep a statement when it changes what a result means and is made once. Cut it when it denies a claim no reader made, or restates a limit the manuscript already states elsewhere. Evidence-class verbs stay on real claims. The trailing "although X does not isolate Y" clause bolted onto "is consistent with" duplicates the verb and goes.

Nearly always cuttable:

- "The present data do not separate / isolate / distinguish ..." after a list of possible causes.
- "This result does not imply that ..." and other denials of a claim nobody made.
- A list of what a quantity is not.
- The same limitation stated in the methods, again in the results, and again in the conclusions.
- A result stated negatively. "does not demonstrate incremental information" becomes "adds no predictive accuracy for wall temperature beyond heat flux, mass flux, and inlet subcooling".

A regular-expression pass over `does not`, `do not`, `cannot`, `is not`, `precludes`, and `unvalidated` collects the candidates, and each one is then judged against the rule rather than deleted wholesale. On one manuscript this reduced 23 flagged sentences to 5 and removed 235 words, and the 5 that survived were load-bearing.

Defensive phrasing also generates reviewer confusion instead of preventing it. Two of four review comments on that manuscript landed on this register: "I do not understand this statement" against a compressed limitation clause, and "We can provide this" against a sentence listing what was unavailable.

## Reader-First Narrative

For an abstract, introduction, conclusion, or other high-level passage, make the main story understandable before introducing a dense list of inputs, metrics, or acronyms. An informed reader outside the immediate specialty should be able to identify i) the problem, ii) what the work does, iii) what the main result is, and iv) why the result matters.

- State what is developed, measured, modeled, or analyzed in direct language before listing the data sources, variables, or implementation details.
- Do not treat combining datasets, building a map, or running a model as the innovation by itself. State what that integration is used to estimate, compare, test, reveal, or support.
- Keep the narrative chain explicit: existing work and its remaining gap; the consequence of that gap; the present response; the principal result; and the bounded practical implication.
- Do not make a known limitation the paper's main conclusion. Show what the present work quantifies, identifies, tests, or makes possible because it addresses that limitation.
- State the consequence of a methodological gap when evidence supports it. For example, an unsupported national estimate may be mistaken for a local effect, or scarce validation effort may be directed to the wrong cases.
- Prefer two connected sentences over one sentence that combines a long list of inputs, methods, findings, and implications. Remove repeated restatements of the same purpose or limitation.
- Use plain terms for the function of a method before introducing specialized terminology. Retain technical precision, but define non-obvious abbreviations and avoid an array of terms that a reader does not need to understand the central message.
- Introduce a named method, model, or framework by its name first, then say what it is, how it was developed, and how it was tested, in that order. Describing a model for a paragraph and attaching the name afterward, as in `this fine-tuned model is X`, makes the reader hold an unlabeled object until the label arrives. Open instead with `X is developed here to ...` or `this section presents X, a ...`.

For conclusions, state what the study did, what was learned, and how the finding should be used. Keep numerical detail to the one or two findings that carry the take-home message. Do not cite figures in the conclusion unless the citation is necessary to resolve genuine ambiguity. Do not repeat the detailed methods, a catalog of assumptions, or the figure-by-figure results discussion.

## Reader-Side Interrogation

Before accepting a title, abstract, introduction, conclusion, or other high-level passage, temporarily read it as an informed reader who has not followed the project. Treat the following questions as a required clarity gate rather than an optional copy-editing exercise:

- **Title:** What is the research object, what was actually done, and what will the reader reasonably expect to find? Does the title imply a direct measurement, prediction, validation, or causal finding that the evidence does not support? Remove geographic, methodological, or descriptive words that merely repeat information already conveyed elsewhere in the title. Make the physical phenomenon the head noun, put the measurement methods in a modifier, and state the level of the claim, as in `Optical and Pressure Characterization of Liquid Film Dynamics in Spray Cooling`. Do not lead with a tool or model name, which reads as a software paper, and do not write `measured by` for a method that infers the quantity.
- **Method labels:** What does each central label such as `screening`, `assessment`, `framework`, `scenario`, `priority`, or `validation` mean in this particular study? If an informed reader cannot answer from the first one or two sentences, use a more ordinary term or define the label by its inputs, calculation, and decision purpose.
- **Specialized terms:** Is the term established in the target field and necessary for the argument? If it is a convenient internal phrase, replace it with the physical quantity, analysis, decision, or uncertainty it denotes. Do not retain a coined label merely because it is grammatically compact.
- **Scope:** Does the passage distinguish estimated, modeled, screening-level, and measured quantities? If the title is intentionally concise, state the decisive scope limitation and the missing evidence in the abstract and conclusion rather than forcing every qualification into the title.
- **Procedure words:** Does each word that names a procedure, such as `synchronized`, `simultaneous`, `calibrated`, `registered`, `validated`, or `real-time`, match what the Methods describe? Use the Methods' own term in the abstract, highlights, introduction preview, and conclusions, since those sections are read alone and a reviewer sets them beside the Methods. `Synchronized` in the abstract is not rescued by `aligned afterward using the file timestamps` in the Methods. A framing sentence drafted or reworded by AI is the usual source of the stronger word; copy the Methods term instead of choosing a synonym.
- **Usefulness:** Does each sentence tell the reader what the analysis was used to determine, compare, or support? A list of datasets or a statement that information was combined is not a contribution without the resulting analytical purpose.

For assumption-based analysis, define an `assumption case` or `scenario` at first use as a specified set of input choices. State whether the cases are sensitivity tests, bounds, probabilities, or projections. Do not let an energy-planning term such as `scenario` imply a forecast or likelihood when the work only varies deterministic inputs.

After this interrogation, ask one final question: could a domain colleague explain the paper's purpose, principal result, and appropriate use after reading only the title, abstract, and conclusion? If not, revise the structure and terminology before adding more detail.

Use [paper-writing-style.md](paper-writing-style.md) for paper structure, [literature-review.md](literature-review.md) for synthesis, and [manuscript-revision-submission.md](../../scientific-writing/references/manuscript-revision-submission.md) for revision/submission details. Do not duplicate their checklists here.

## Figure And Caption Preferences

- Use Arial for all figure text unless the target journal explicitly requires another typeface. Keep font sizes legible and consistent at final publication dimensions.
- Italicize variable symbols. Keep units and subscript or superscript descriptors in roman type unless a mathematical convention or journal rule requires otherwise.
- Place subfigure labels `(a)`, `(b)`, and so forth outside the plotting box near the upper-left corner, aligned just above the y-axis label and level with the top of the axes with a small cushion, when the journal layout permits.
- Give every subplot a unique sequential label. Remove excessive whitespace and prevent labels, legends, annotations, and data from overlapping.
- Write a caption as a noun phrase that says what the figure is, `showing`, and the subfigure list with its quantities and conditions, without using the word "panel." Openers in the author's own captions are `Representative infrared images at a heat flux of 40 W/cm² showing (a) ...`, `Variation of (a) X and (b) Y versus Z`, `Comparison of X against two correlations for Z showing (a) ...`, and `Relationships between X and Y showing (a) ...`. Add a visual encoding, an uncertainty statement, or a data-reduction choice only when neither the legend nor the Methods gives it.
- Confine the caption to description. Move results, interpretation, and the justification for a plotting choice into the section that uses them, and do not restate values already printed on the figure. Keep the protocol, calibration, or scope statement that bounds what the figure supports.
- Discuss figures with enough detail to identify both axes, the experimental or modeled conditions, the principal observation, and the physical interpretation.
- Label every axis with the quantity name, the symbol, and the unit, as in `Surface temp., T_s (°C)` or `HTC, h (W/cm²K)`. A bare symbol on an axis forces the reader to hunt for the nomenclature while looking at the figure, and the name costs one word.
- Keep the unit basis consistent across panels that a reader divides or compares. A heat flux in W/cm² beside a heat transfer coefficient in kW/(m²K) hides the wall superheat that the quotient of the two axes would otherwise give directly. Choose the basis that lets the figure be read, and convert the matching values in the text in the same edit.
- Use publication-facing operating conditions rather than internal case IDs. Use author-year labels for individual literature datasets.
- Keep the key that makes the figure readable when shortening a caption. Confining a caption to description does not license removing the definition of a symbol printed on the figure, the mapping from subfigure to model or condition, the identity of each series and marker, or the meaning of a reference line drawn across the axes. These are the first items lost when a caption is trimmed, and the loss is silent. Re-read every shortened caption against the rendered figure before accepting it.
- When every figure uses the same error-bar statistic, define it once in the Methods and name, for each plotted quantity, the population it is computed over: time samples, frames, individual objects, or averaging intervals. `Error bars span one standard deviation` does not say whether a diameter bar spans frames or individual droplets, and the two can differ by an order of magnitude. A caption then states only a convention that differs from the Methods.
- Do not use a generic corner uncertainty marker unless it is explicitly requested and its meaning is unambiguous.


## One Name Per Thing

A revision that renames a model, a dataset, a metric, or a protocol must propagate the new name through the manuscript, the supplement, the figure captions, the figure scripts, and the reviewer response. Reviewers read these side by side, so a residual variant reads as a second entity.

- Choose one term for each concept and sweep the variants after every structural edit. A single object acquiring three names across a package is the normal failure, not an unusual one: `final-frame CNN` against `residual CNN`, `random split` against `random division`, `predict` against `estimate`, `N_seq` against `L`.
- Never let one word carry two technical senses in one paper. A ConvLSTM whose head applies global pooling, discussed a few pages from a statement that two run series "are not pooled", gives `pooled` an architectural and a statistical meaning at once. The same trap appears with `residual` for a skip connection and for a recurrent correction term, and with a metric name reused for a proportion. Resolve it by renaming one sense to a term the paper already uses rather than by defining both.
- Prefer the name the figure, the table, and the methods section already print. A term that exists only in one paragraph of the results is a coined term, whether or not it was intended as one.
- Apply a rename only to the term the author named. When a neighboring term seems to share the problem, ask. In one round the author replaced one metric name and the revision also renamed the metric beside it; the author wanted that one kept and it had to be restored.
- Carry a rename into the released data and code as well: file names, column names, the data dictionary, function names, and documentation. Do it before the data record is published, and confirm that the values are unchanged.
- State an abbreviation at first use in the body, and check that the first use is the earliest one after restructuring moves paragraphs.
- Name the measured quantity instead of an umbrella noun. `Liquid content`, `the liquid field`, and `how much liquid is present` all stand in for the `wetted area fraction` that was measured. Write the measured name, in the abstract and conclusions as well.
- One measured quantity takes one name. A temperature appearing as both `surface temperature` and `wall temperature`, with one symbol defined for it, reads as two measurements to anyone who was not in the lab. Sweep for the variants and keep the name the symbol, the figure axis, and the data-reduction section already use. Leave the physical object alone: the heated wall, the near-wall region, and the wall heat flux are not instances of the retired term.

## Terms The Reader Cannot Look Up

A manuscript accumulates terms that no one decided to introduce. Sweep for them once the structure is final and classify each one before rewriting, since the right repair differs by class.

- **Terms the whole paper runs on but never defines.** The most frequent words are the most exposed, since familiarity inside the project hides them. One manuscript indexed every result by `case` and `state`, 29 and 36 uses, and defined neither; the reader had to infer both from context. Define such terms once where the objects are introduced. When two counts disagree because some recordings were left out, report only the analyzed set instead of explaining the gap (see *Sources, Measured Conditions, And Reported Sets*).
- **One word carrying two unrelated technical senses.** `coverage` meant an area fraction in two sections and the fraction of a signal file that a window spans in a third, and neither sense was defined. Removing all eleven uses was shorter than defining two senses, and every replacement was a term the figures already printed.
- **A term defined and then never used again.** It exists only to be defined. Delete the definition and name the quantity at its single point of use; one such term introduced in an instrumentation section became `a standard deviation`.
- **Labels invented to carry a term that is leaving.** Group names such as `the low-area-fraction group` survive only to hold a departing word. Replace them with the grouping rule, as in `the nine images at vapor area fraction below 0.05`.
- **Compressed nominal coinages.** `split audit`, `convention-limited values`, `experiment-held-out annotations`, `sequence-grouped images`, `onset state`, and `degradation range` each compress a procedure into a noun phrase that appears nowhere in the field's literature. Expand to the procedure itself, as in `the training and holdout images are also checked for shared source frames, by parsing the frame index in each filename`.
- **A metric named for what it is taken to represent.** Name an image or signal metric for its calculation. The standard deviation of the gray level within an image can be computed for any photograph, so `gray-level standard deviation` is accurate and `frost roughness` is not. Search the literature first, including other fields: use the published name when one exists for the same calculation, and avoid a name that already denotes another quantity. State once, after the definition, what the metric represents in the present study, and cite or show the evidence for that link.
- **A metric tied to the geometry of the study.** The rule above has a limit. A name such as `frosted fin length` is acceptable when the definition uses the physical object it names, the link to the physical state has been stated, and the name has no other established meaning.
- **A defined metric used before its definition.** The abstract and introduction are read before the Methods. Use the general physical term there, such as `the droplet dynamics`, and introduce the metric name where it is defined.
- **A count defined by what it counts.** Readers take `number of droplets` to mean physical objects, while a segmentation count is the number of detected regions. Define it by the counting rule, including merged objects: `The droplet count in each frame is the number of detected liquid regions; a cluster of merged droplets represented by one mask counts once.`
- **A split named by a label.** Describe a train/test split by which recordings or specimens supply each set, stated as a fact the reader can check: `All six infrared recordings represented in the test set also supplied training images.` A label such as `same-run holdout` hides what overlaps, and in one paper it was wrong once the images were matched to their source frames.
- **Abbreviations expanded only in the nomenclature.** A reader meets the body out of order, so expand each one at its first appearance in the body as well. Check the entire list rather than the entries that look unfamiliar, since the omission is usually the one that felt too standard to verify; `RMSE` was expanded nowhere in one manuscript, the nomenclature included. Retire an abbreviation that is used once, since `critical heat flux` is barely longer than `CHF`.
- **A named but unstated value.** `within the prescribed electrical-input tolerance` is a definition gap, not a style choice. Recover the value from the released reduction code, the instrument log, or the data-reduction script, confirm that nothing overrides it, state it in the manuscript, and tell the author which source supplied it. Do not invent the number and do not leave the phrase standing.

Run the sweep as a scripted pass with one assertion per replacement, so that a phrase already altered by an earlier pass fails loudly instead of being skipped in silence, and end the pass with a count of each retired term to confirm that none survived.

## Which Numbers Earn Their Place

A value belongs in the prose when it carries a physical claim or would mean the same thing to a group running the experiment elsewhere. A value fixed by this dataset or by an analysis window does not meet that test, and repeating it does not make the finding more convincing. Decide the class of each reported value before deciding where it goes.

- **A count of what the analysis processed is a sample size, not a finding.** Segmented instances, annotated frames, labeled images, detected events: these quantify effort, and a different dataset would give a different number with no change in physics. State the count once in the methods, where a reviewer looks for sample size, and keep it out of the results summary and the conclusion. The question to ask of such a count is what a reader could do with it, and the honest answer is usually nothing.
- **A value set by an analysis window moves with the window.** An area fraction computed inside a chosen region of interest, a rate computed over a chosen averaging time, a fraction of a signal above a chosen threshold: each is a property of the definition as much as of the flow. Report the value once, at the figure where it is measured and near where the window is defined. In the conclusion, state the physical finding the value supports rather than the value itself, and name the alternative the finding rules out. A transition said to begin at a fixed value of one quantity *rather than* at a fixed value of the obvious driving variable says more than either number does.
- **A correlation coefficient supports a statement of meaning. It does not replace one.** Write the reading first and carry the coefficient in parentheses behind it, as in `the results demonstrate a strong correlation between X and Y` followed by the coefficient. A bare list such as `the rho_s values are 0.89, 0.86, 0.28, and -0.31` makes the reader do the interpretation the author should have done, and the interpretation is the whole point: in that example the first two cases track the driving variable and the last two do not, which is the finding and is invisible in the list.
- **Check a coefficient against its definition and its range.** Recompute each printed coefficient with the statistic the Methods define, since Pearson and Spearman values from two versions of a script are easy to mix. Compute it over the range the claim covers. Including a long baseline before the phenomenon begins raises the coefficient without supporting the claim.
- **Compress per-case coefficients to a range plus the reading.** Four coefficients become `a strong positive association in all four` with the range behind it. Give the per-case values only where the spread between cases is itself the finding, as when an association holds at low flow and disappears at high flow. Then split the sentence so each group carries its own reading.
- **Prose that lists a correlation matrix duplicates the figure that shows it.** When a figure already prints the matrix, the text owes the reader the reading and the range, not the entries.
- **Define a statistic by what it computes and how to read it.** `Spearman's rank correlation coefficient measures how consistently the junction temperature increases or decreases with fan power, from -1 to 1; a positive value indicates that both increase together.` Leave out why it was chosen over an alternative unless a reviewer asks. Define a selection window the same way: `the longest continuous interval during which the inlet temperature stays within ±0.2 °C of its mean`.
- **The meaningful parameters are the physical ones**: frequency, heat flux, mass flux, hit rate, bubble diameter, temperature, pressure drop. A statistic computed over them is evidence for a statement about them, and belongs in that supporting position.
- A number that survives this test earns its repetition. The one or two quantitative findings that carry the take-home message may appear in the abstract, at the figure, and in the conclusion. Everything else appears once.

## Sources, Measured Conditions, And Reported Sets

The author's test for every value in a submission is whether the authors could answer a reviewer who asks where it came from.

- **Every value needs a source a reviewer could be shown**: a reference, the raw data, or the paper's own analysis. Remove a value that has none instead of keeping it with a caveat. Typical casualties are an instrument time constant read from an undocumented field of a binary setup file, and a synchronization error quoted from memory when the data record documents no synchronization. When the removed value bounded a claim, rewrite the claim in the same edit. Deleting `to within 0.5 s` from `the records were synchronized to within 0.5 s` leaves `synchronized` standing with no support, and a later round can repeat it in the abstract; write what the procedure supports, such as `the records were aligned using the clock of each logger`. Record the source of every value that stays, in the change log or a sources table, so the answer is ready when the question comes.
- **Search the project before removing.** A source often exists in a form nobody thought of as documentation. In one case, an enlarged photograph of the test section showed the sensor model engraved on the sensor face, which made the model name citable and corrected its spelling; a setup export from the acquisition software confirmed every acquisition setting. A value computed by the authors from the raw data, such as an image scale measured between two edges in the images, is sourced once the script that measures it is kept with the analysis and the edges are confirmed as the physical surfaces the paper names, against the drawing or by the person who built the rig. In one paper, the bright band taken as the channel was an optical feature of the test section, and the scale was off several-fold while every number reproduced.
- **Report measured conditions, not nominal set points.** When a test matrix is named by nominal values, compute the measured mean of each condition over the analyzed windows and compare. Report the measured means, to one decimal, in the text and in every figure legend, and name the cases by them throughout. A case whose measured inlet temperature sits 2.5 K from its nominal label misleads anyone who compares the legend with the released data. Recompute every ratio built on the nominal values: a nominal flow-rate span of 4 to 20 L/min is fivefold, but measured means of 4.2 and 20.1 L/min make it 4.8.
- **Name a state by its physical condition.** In the text and captions, identify an operating state by the condition imposed, such as heat flux, flow rate, or pressure, not by the control setting that produced it, such as heater voltage, pump duty, or valve position. `All four images are taken at a heat flux of 25.0 W/cm²`, not `at the same 40 V heater input`. Keep the control setting in the Methods definition of the state.
- **Round once, from full precision.** Compute the reported mean from the unrounded data and round it a single time. A mean stored as 18.35 and rounded again prints 18.4, while the full value 18.3497 is 18.3; the error reaches the text and every legend that copies it. Keep the full-precision value beside the rounded one in the analysis table.
- **Report only the analyzed set.** Do not tell the reader that 41 recordings exist and 40 are used because one lacks a matching record. The author's analogy: a paper does not report 200 experiments and then explain that it is based on 190 because power failed in 10. The detail only confuses. Give totals such as frames, instances, or runs for the analyzed set alone, and remove qualifiers such as `matched` or `with both records` that imply an excluded remainder. Keep the exclusion rule in the analysis code and the data release.
- **One value per condition.** When two sections quote the same quantity at the same condition, they must print the same number. Prefer a measured state value over an interpolation when a state exists at that condition, since an interpolated 0.341 beside a measured 0.342 reads as a discrepancy. Label values from single images or single runs as such (`in the four frames shown`), so they are not read as state means.
- **A derived value must reproduce from the printed values.** A reader checks a ratio or a difference against the numbers beside it. When the printed means are 4.2 and 20.1 L/min, `4.8 times` reproduces and `4.9 times` from the unrounded values does not; a gap given as 8.7 beside endpoints printed as 27.4 and 18.6 reads as an error. Compute from the printed values, or word the ratio so both readings hold (`nearly five times`).
- **A named check needs its result.** A Methods sentence that says a check was performed, with no outcome anywhere in the paper, invites the question of what it found. Give the result where the reader needs it, or remove the sentence and keep the result in the analysis record.
- **Apply a cut at the nominal level, consistently.** A fit restricted to `below 50 kPa` must treat every case's nominal 50 kPa point alike. A strict numeric cut that keeps a point measured at 49.96 kPa and drops points at 50.02 kPa changes one slope and not the others. State the rule in terms of the nominal levels and recompute.
- **Thousands separators.** Write a comma in every number of 1,000 or more, four-digit numbers included: `1,024 pixels`, `2,500 fps`, `5,000 resamples`. Years, product names, standard numbers, grant numbers, page numbers, and figure and equation numbers keep no comma. In LaTeX math mode, write `1{,}000`.
- **Camera frame rates in `fps`.** The author typed `fps`, a later AI pass changed it to `frames/s`, and the author changed it back. Use one notation in the text, tables, and figures.

## Trend Words And Step Counts

- **Describe the whole trend.** `Levels off` hides a later decrease, and `keeps increasing` hides a final decrease. Write the shape the data show, as in `reaches a maximum at 20 kW and then decreases while the mean amplitude increases`. Check the abstract, the highlights, and the conclusions against the body; a summary written early keeps the first reading of a trend after the body has been corrected.
- **Give physical values, not counted analysis steps.** `Approaches its maximum within one state at the two higher flow rates and within three states at the lowest` makes the reader count steps they cannot see and repeats an index word. Give the condition at which the change happens instead: `approaches its maximum by 12 kW at the two higher flow rates and by 25 kW at the lowest`.
- **Say which measure makes a change the largest.** A 40-fold jump from a small base and a larger absolute step elsewhere can both be called `the largest`, and a reviewer will recompute. Say whether the change is absolute or relative, confirm that it holds under that measure in every case cited, and give exact multiples with `respectively` instead of `more than N times`: `The largest relative increase in pressure drop, to 3.4 times the preceding value, occurs at the onset of nucleate boiling.` State a decrease as a percentage: `decreases by 75%`, not `decreases by a factor of 4`.
- **Label a statistic by what it is.** A standard deviation over a window is not a `swing`; the excursion within the same window was three times larger. A threshold of `10% or more` that one case meets only after rounding is not met.

## Introduction Claims That Invite Questions

- **A range quoted from the literature must come from the cited values.** Read each cited paper for the value it contributes, and let the range end at the largest cited value rather than at a round number no source gives.
- **Do not raise a question the paper cannot answer.** Discussing frame rates far above the present one invites a reviewer to ask why the present work used a lower one. Keep the literature range to what frames the present choice.
- **Bridge paragraphs with the need, not a strawman.** A transition such as `more data than any team could read by eye` describes a practice no one follows. Close the paragraph on why quantitative measurement matters, and open the next one with the methods that provide it. When the next paragraph's first sentence restates the same need, merge the two into the closing sentence.
- **Detail on one cited study must be earned.** Channel dimensions and the validation procedure of a single study belong in the text only when the paper builds on that study. Otherwise cite it in its group.
- **Credit the advantage to the right object.** "Vapor chambers with sintered wicks spread heat through evaporation and condensation" states an advantage of vapor chambers in general and does not explain the sintered wick. Write what each element adds: the phase change for the vapor chamber, and the capillary pressure for the sintered wick. Apply the test to every motivation sentence with a modified subject: remove the modifier, and if the sentence is still true, the modifier has not been motivated.

## Story Logic In The Abstract, Introduction, And Analysis

- **Order the abstract opening as importance, difficulty, response.** State why the topic matters, then why it is difficult to measure or predict, then what this work does. An abstract is shorter than the introduction and keeps the same logic. A first sentence that starts with the difficulty leaves the reader asking why it matters.
- **Use `but` only for a real opposition.** "Spray cooling removes high heat fluxes, but the film is thin and the thermocouples respond slowly" (synthetic) joins an advantage to two measurement problems that do not oppose it. Write the missing link: "Spray cooling removes high heat fluxes from power electronics. Preventing dryout requires monitoring of the liquid film, which is difficult because the film is thin and thermocouples respond slowly."
- **Build a literature paragraph in three parts.** i) An opening statement gives the theme and may cite the background references together. ii) The key references follow, each with what it measured and found. iii) The gap or limitation of those studies closes the paragraph and motivates the next paragraph or the present work. This is the author's preferred form and not a template for every paragraph.
- **State why an analysis is performed, so that a check is not read as the goal.** "The fan power was predicted from the frost thickness with a linear fit" tells the reader that the goal is a power prediction. If the goal is the relationship, write "To examine how closely the fan power follows the frost thickness, a linear fit between them is tested on a run left out of the fit" (synthetic). The abstract, heading, and conclusion for that analysis must name the same purpose.
- **Judge literature coverage by the argument.** For each claim in the introduction and each method in the Methods, check for the foundational study, recent work, and the closest competing work, including groups other than the authors' own. Add a reference for the role it fills, and verify its record and its support for the sentence before citing it.

## Closing On Significance

The last sentences of a paper are the ones a reader carries away, and they should hold what the work is and what it offers rather than what it still lacks.

- **Do not close on a requirement.** A final sentence of the form `the remaining validation step is to ...` reads as an apology in the position of greatest emphasis. The same content, moved into a forward-looking sentence, becomes what the next step would buy instead of what is missing.
- **An available working form is three sentences** presenting the named method and its purpose, a second supported contribution, and an author-supplied future direction. Use `future work will focus on` only when the author or project sources actually specify that plan. Do not invent a plan or contribution to complete the form. When no future direction is supplied, close on the supported scientific finding or use, with its scope preserved.
- **An impact sentence has to stand on its own.** One that leans on `that pairing`, `the same states`, or `the reference they have lacked` sends the reader back through earlier paragraphs at the point where they are least willing to go. Name the thing.
- **Do not under-claim out of caution.** A carefully conditional construction such as `is what X needs before it can Y` states a necessary condition so defensively that it reads as a disclaimer on the work. State what the work provides.
- **Put the scope qualifier on the evidence sentence, not the impact sentence.** When the sentences that report the evidence already bound it, as in a correlation stated to hold *within each case*, the impact sentence that follows can be direct without overclaiming. This is what lets `demonstrates` be the right verb in the closing while the claim stays honest: the bound is one sentence above, in the place a reader checks it. Removing that qualifier later silently converts a bounded claim into an unbounded one.
- **Keep the release statement in the Data availability section.** An earlier version of this rule asked for the release in the closing. The author has since removed it from the abstract, the introduction, the conclusions, and the highlights of a submitted manuscript, and none of ten other manuscripts by the group states a release in its conclusions. Close on the finding and, when the author supplies one, the next scientific question. A paper whose contribution is the dataset or the software is the exception, since the resource is then the finding.

## Edits That Move Text

Consolidating limitations, reordering sections, or merging paragraphs breaks references that no spell checker reports.

- Re-resolve every demonstrative after a move. A sentence reading "propagation of that label uncertainty" is correct beside the sentence that introduced the uncertainty and meaningless once that sentence has moved to another section.
- Re-resolve every `Section N`, `Figure N`, and `Table N` after renumbering, in the manuscript, the supplement, and the response. Renumbering is silent: `Section 3.5` continues to resolve to a heading that now covers a different subject.
- Check that removing a section did not remove content a reviewer was promised. After each revision round, confirm that every passage quoted in the response still exists in the manuscript, verbatim.
- Keep a machine check on the package: every figure, table, section, and supplementary item cited must exist, and every cited number must match its source.

## Manuscript Revision Calibration

When revising a manuscript to match this style, preserve the scientific evidence while strengthening the connection from engineering need to mechanism, method, result, and bounded implication. Revise the section and paragraph structure before making sentence-level edits; generic simplification alone is insufficient.

- Make the abstract evidence-dense. When the data support it, include two to three principal quantitative findings rather than incidental experimental detail, then state the specific capability or implication supported within the tested scope.
- Build the abstract as a compact story: problem, present method, what the method does with the evidence, principal findings, and practical use, with the claim boundary carried inside the finding sentences. Do not make the abstract a method catalog or a compressed results section.
- End the abstract on the strongest physical finding or design implication, with its scope built into the sentence. Do not end on a disclaimer, a statement of what the work does not establish, a data or code release, a workflow summary, or a count of records and sources.
- Write the highlights as the short story of the paper: what was combined to study the phenomenon, the named method and its purpose, then the findings. `Integrated infrared and pressure sensing is used to characterize spray cooling` and `[Model name] is developed for droplet segmentation in infrared images` are complete highlights in the author's own form. Give a number where the number is the finding, as in `Stagnation Nusselt number increases 38% as the spacing decreases from 8 to 2 diameters`; a clear trend, such as `Wall temperature increases sharply at dryout`, needs none. Leave out release statements, sample sizes, limitations, and processing settings, such as `Infrared frames were filtered with a median kernel`. Expand an abbreviation at its first use in the list, and count the characters of the final wording, since a late rewording is how a highlight passes the limit.
- Synthesize the literature by application, architecture, material, diagnostic method, or modeling approach. Distinguish adjacent approaches from the specific remaining gap; do not claim that no prior work exists when relevant neighboring work exists.
- End an introduction by linking the specific gap and its consequence to the present contribution. Follow with a short road map that tells the reader what the paper examines and why each analysis is needed; do not merely list section contents or variables.
- Define experimental and model boundaries explicitly: system boundary, coordinate convention, imposed and inferred quantities, calibration, uncertainty, and the distinction between a fitted effective property and an intrinsic constituent property.
- Treat every principal result as a figure-led argument: orient the reader, report the quantitative observation, relate it to the physical architecture or mechanism, and give the design implication.
- Place each caveat near the claim it bounds. Identify the relevant unmeasured quantity, uncertain boundary, untested condition, or model-form limitation once, rather than repeating generic defensive qualifications throughout the manuscript.
- Write the conclusion as one connected paragraph in the present tense, unnumbered unless the venue requires a list. Open with what the paper presents, state how it differs from prior work, give the principal findings in section order with one or two numerical anchors, then the mechanism and the design or scientific use. Use "is shown to" for the headline findings. Leave out figure citations and lists of further validation needs.
- Do not resolve a substantive evidence gap by weakening prose alone. Identify the additional analysis, validation, or measurement required and preserve uncertainty and provenance in the final manuscript.

## Measured Prose Targets

The author's own edit of an AI-drafted manuscript is the calibration, and the measurements below are the check, in place of a judgment about whether a draft reads naturally. That edit cut the body by 24 percent, from 11,619 to 8,811 words, without removing a finding.

| Quantity | Target, measured from the author's own revisions |
|---|---|
| Mean sentence length, measured on prose only | 19 to 23 words |
| 90th-percentile sentence length, prose only | 30 to 35 words |
| Share of sentences longer than 35 words | 6 percent or less |
| Sentences shorter than 8 words | nearly none |
| Sentences per paragraph | about 6 |
| `which` and `that`, per 10,000 words | 45 to 75 |
| `rather than`, per 10,000 words | 5 to 8 |
| `because`, per 10,000 words | genuine causes only |
| `therefore`, per 10,000 words | 9 to 11 |
| Semicolons, per 10,000 words | 0 to 1 |
| Inline figure pointers such as `(Fig. 4a)`, per 10,000 words | 12 to 33 |
| `respectively`, per 10,000 words | 9 to 14 |

Where a range is given, its two ends come from two manuscripts the author revised, the more recent one as submitted. Sentence lengths are measured on prose only, with equations, headings, tables, and references removed, and a number or a compound unit such as `W/cm^2` counts as one word. An earlier version of this table gave a mean of 15.2 words; that figure counted headings and table rows as sentences and does not reproduce on prose alone. Across three manuscripts, the passages the author rewrote himself averaged 19 to 24 words per sentence, whereas the AI-supervised versions of the same passages averaged 25 to 28 and had three to four times as many sentences above 35 words. Connected sentences of about 20 words are the target. A draft cut into strings of 10- to 14-word sentences is a different failure, not an improvement.

`because` appeared in one revision at zero and in another for two genuine causal statements; the qualitative rule in Sentence Construction governs it. Measure before and after a style pass with `scripts/audit_technical_writing.py`, and watch for trading one tic for another: a first pass that fixed sentence length pushed `therefore` from 17.8 to 26.6 per 10,000 words.

**The six moves the edit makes, in order of payoff.**

1. Collapse parallel measurements into one comparative sentence. Four sentences each carrying one number become one sentence carrying all four, for one quantity. Two quantities per condition need two sentences.
2. Delete the justification sentence that opens a results paragraph, and open on the figure instead.
3. Halve the relative clauses. A `, which ...` that explains becomes its own short sentence.
4. Delete apparatus: sentences defending the experimental design instead of reporting a result, and digressions about which version of an analysis produced a number.
5. Reduce captions to a subject noun phrase, `showing`, and the bare subfigure list.
6. Reach the contribution by the third sentence of the abstract, after one sentence on the application and one on what is difficult to measure or predict, and state each result as a finding instead of hanging it on `but`, `although`, or `while`.

The edit cuts none of the findings, negative ones included. A data-leakage result, an accuracy collapse, and a failed transfer across surfaces all survive it. `rather than` survives wherever it marks a real technical contrast; its rate fell with the surrounding meta-commentary, and the construction itself was never hunted.

## Patterns From Author Revisions Of AI Drafts

These patterns come from comparing three of the author's manuscripts across versions: the AI draft, the AI revision after many rounds of the author's comments, and the author's own direct revision. Each pattern below appeared in at least two of the three manuscripts, or is stated as a single-manuscript habit. The examples are synthetic.

**Name things the way the field names them.** Name test conditions by the boiling regime visible in the images, model regimes by the physical limit that governs them, and figures, baselines, and section headings by the field's standard categories. A coined label such as `closure branch` or `high-flux arm` becomes `evaporation-limited regime` or `near CHF`, and "the wall-temperature record" becomes "the boiling curves".

**Use literal verbs.** Do not give instruments, features, or models human actions. "Acoustic emission reaches the vapor dynamics" becomes "acoustic emission sensing characterizes the vapor dynamics without optical access", and "the model receives frames and returns masks" becomes a description of the input images and the output masks. Report prior work in the present perfect or the passive.

**Open an analysis with its purpose and the variable changed.** "To evaluate the effect of temporal context on prediction, the number of frames per sequence is varied from 1 to 32." The drafts also used the first person here; the author later asked for an objective voice (see the next pattern). The form "To examine X, Fig. N plots Y against Z" also works. Name the object directly instead of writing "how X influences Y".

**Build each figure paragraph in four steps.** State what the figure plots, Y against X and under which conditions; give the values as an ordered progression tied to each method or condition, pairing them with `respectively` where that is shorter; close the observation with a `Thus,` takeaway; then give the physical reading with `may` or `could` when the mechanism is inferred. Delete derived ratios and differences that the reader can compute from the stated values.

**State headline findings directly.** "The temporal model is shown to reduce the prediction error by half" states a finding. "It is observed that" is acceptable occasionally, though not as the opener of every paragraph.

**Use "this work" and "this study" for scope, and keep the first person to a minimum.** "This work" and "this study" are appropriate for local definitions ("In this work, a case is one nominal mass flux"), purpose openers, and the opening of the conclusion. Avoid them for self-evaluation, as in "this study establishes". In a later round the author asked for an objective, impersonal voice with little use of "we": describe procedures in the passive voice and make the physical quantity the subject of a finding. "We annotated 200 frames, and we find that the stagnation temperature decreases with Reynolds number" becomes "A total of 200 frames were annotated manually. The stagnation temperature decreases with Reynolds number." The group's own prior work can be cited as "In a previous study [12]".

**Place a limitation once, where it applies, and frame it by its consequence.** Two forms recur. A fitness-for-purpose sentence: "Although the acoustic calibration is less precise than a reference hydrophone, it is sufficient for the steady-state comparison in this work." A validation paragraph placed directly after the comparison figure: name the sources of scatter, state how inputs the literature did not report were treated, then write "Within these limitations, the data follow the predicted trend" and give the mechanism. Delete a stand-alone limitations section, a list of validation needs, and one-line verdicts that deny a claim or announce a limit.

**Keep provenance out of the main text.** Delete narration of how data were transcribed, audited, or reconstructed, and inventories of files, workbooks, and code. State the inputs that were used, with citations.

**End the introduction with a plain preview.** The last paragraph says what is done and with which analyses, in plain terms; the passive voice is acceptable. Leave result numbers, definitions, and data-release statements out of it.

**For model papers, state the advance as physics.** Frame the contribution as the physical term added to a named conservation equation, justify each input by the physical definition of the quantity it feeds, mark model outputs as `predicted` or `modeled`, and number the assumptions and state each one positively. When one dimensionless group carries the result, give it a physical meaning.

**Anchor a comparison to the reference values.** "Significantly lower than conventional methods" without a statistical test becomes "more accurately than conventional methods, with a mean absolute error of X, compared with Y for method A and Z for method B". A value with no reference value beside it gives the reader nothing to compare.

**Name ranges, not descriptions of ranges.** "Three heat fluxes spanning a factor of three" becomes "heat fluxes from 10 to 30 W/cm^2".

**Prefer an of-phrase to stacked modifiers.** "Subcooled R-134a flow boiling" becomes "subcooled flow boiling of R-134a".

**Claim the level of the work.** A paper that reports and interprets measurements "characterizes" a phenomenon; "measures" undersells the interpretation, and "establishes" oversells it.

**In the Methods, list what is recorded and say what is used.** "The data logger records the mean, peak, and duration of each pressure pulse (Fig. 3b). The analysis uses the pulse duration." The figure carries the definitions. Name the instrument type with the model, as in "a [model] high-speed camera".

**Single-manuscript habits.** `including` introduces the members of a set and `i.e.,` an equivalent. In Word manuscripts, figure and table callouts in running text were set in bold; follow the venue for this.

## Patterns From One Manuscript Followed To Submission

These patterns come from comparing every saved version of one manuscript, from the AI draft through supervised revisions and the author's direct edits to the submitted file. Each was then checked against ten other manuscripts by the group. A pattern marked *general* also holds across most of them. The others rest on the one manuscript and yield to the author's later wording. The examples are synthetic.

**Lead with the condition when the finding depends on it.** "At a heat flux of 40 W/cm²", "Below 20 kPa", "Beyond the peak", and "Within each flow rate" tell the reader where the statement applies before the statement arrives. The share of sentences that open with a condition or a location increased from 6 percent in the AI-supervised version to 22 percent in the submitted one. Definitions and Methods sentences keep their subject first.

**State a relation as a trend, not as a ranking.** (*general*) "The four surfaces are ordered inversely by pore size" becomes "At a given heat flux, the wall superheat decreases with increasing pore size." Reserve `rank` and `order` for a statistic or a list.

**Locate a point on a swept variable by its value, not by time.** (*general*) Heat flux, flow rate, and temperature are not clocks. "The pressure drop minimum precedes the efficiency maximum" becomes "The efficiency continues to increase beyond the pressure drop minimum", "past the maximum" becomes "at flow rates above the maximum", and "the minimum arrives at 6 L/min" becomes "the minimum occurs at 6 L/min". Keep `before`, `after`, and `precedes` for time records.

**Write multiples and fractions as numbers.** (*general*) "A 12-fold increase", "a factor of three", "a three-fifths decrease", and "one quarter of the surface" become "12 times the preceding value", "three times", "60% lower", and "25% of the surface". `Orders of magnitude` remains the right unit for a quantity plotted on a logarithmic axis.

**Give one quantity per list.** A sentence that interleaves two quantities for each condition, such as "3.1 kPa at 20 W for Surface A, 4.4 kPa at 35 W for Surface B, and 5.0 kPa at 50 W for Surface C", makes the reader sort the numbers. Name the conditions once and give each quantity its own sentence: "For Surfaces A, B, and C, the peak pressure drops are 3.1, 4.4, and 5.0 kPa, respectively. The corresponding heating powers are 20, 35, and 50 W." Once the conditions are named, a later list can use "in order of increasing flow rate".

**Give the number of cases.** "In all four cases" tells the reader how much evidence there is. "In every case" does not.

**Make the quantity the subject of its definition.** "The threshold decides which pixels are wet" becomes "The wetted area fraction is calculated from the thresholded image as the ratio of wet pixels to all pixels in the test section", and "the contour also gives the size" becomes "The droplet diameter is defined as the diameter of a circle with the contour area". Use `is defined as`, `is calculated from`, and `is used to` with the purpose.

**Keep one tense for each kind of statement.** Completed actions take the past tense: "The test section was machined from copper." Apparatus, definitions, and calculations take the present: "The channel is 1.0 mm deep", "The heat flux is calculated from the measured power." Figure descriptions, results, and conclusions take the present (*general*): "The Nusselt number increases with Reynolds number."

**Group citations by what the studies did.** Replace openers such as "Others have ..." or "Where models have been built, ..." with the method as the subject and the purpose as the verb: "Infrared thermography has been used to map the contact line [3,4] and identify dry spots [5], while interferometry has been used to measure the film thickness [6]."

**State the gap by its consequence, not by its rarity.** "This error is rarely quantified" and "few studies measure both" are claims about the whole literature that no citation supports. State what the current approach bypasses and what the omission hides, then name the two quantities that have not been related: "Predicting the heat flux directly from a thermal image bypasses the film thickness, and a prediction error can no longer be traced to the film." Before writing that existing studies have not related two quantities, check the closest study cited in the same paragraph.

**Replace `outperforms` with the quantity and the test set.** "The proposed model predicts the pressure drop more accurately than the two correlations on the held-out tests" says what is better and where it was tested. The accuracy values follow in the abstract and Results, and the conclusion can state the comparison without them.

## Reviews Of Data, Software, And Benchmarks

- Organize by mechanism, modality, dimensionality, task, evidence maturity, and unresolved gap rather than author chronology.
- Use spatial-plus-temporal dimensionality when it helps organize multimodal data; do not force the taxonomy onto unrelated work.
- Connect data classes to plausible analysis or ML tasks and the physical quantities they expose.
- Treat initial benchmark releases as seed benchmarks and collaborative mechanisms unless coverage, governance, baselines, and external validation support a field-standard claim.
- Make physics metadata central: geometry, fluid/material, operating conditions, calibration, synchronization, uncertainty, data reduction, and useful dimensionless groups.
- Separate author-generated availability from third-party resources and avoid one-lab dominance.

Use [dataset-software-review.md](../../scientific-writing/references/dataset-software-review.md) and [data-provenance-and-release.md](../../scientific-writing/references/data-provenance-and-release.md) for the detailed workflows.

## Citation And Submission Habits

- Use `FirstAuthor et al.` in prose and avoid long author-chain labels.
- Verify citation intent after structural edits, especially numeric references, permissions, datasets, and software.
- Highlight only changed phrases, clauses, or sentences in marked manuscripts.
- Make reviewer responses complete enough to stand alone and include specific changes and locations.
- Keep one active Overleaf entry point and remove stale alternate source files from production packages.

Use [citation-integrity.md](../../scientific-writing/references/citation-integrity.md) and [manuscript-revision-submission.md](../../scientific-writing/references/manuscript-revision-submission.md) for the authoritative procedures.
