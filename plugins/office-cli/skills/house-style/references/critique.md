# Deck critique

How to review a deck, or sharpen one that feels generic, wordy or flat. Works on a
spec or a built `.pptx`, in any house template. The deck-design skill carries the same
method; change both together.

> Method adapted from [Impeccable](https://github.com/pbakaus/impeccable) (Paul Bakaus,
> Apache-2.0), rewritten for slides. Its interface-only parts (states, forms,
> navigation, responsive layout) are left out.

## 0. Fix the scope first

| The user says | It means | You may change |
|---|---|---|
| polish, tighten, improve, fix, "too wordy" | **Refine** | Copy length, layout, spacing, chart and diagram form |
| bolder, flatter, calmer | **Refine**, with one direction | The above, plus contrast of scale and weight within the identity |
| restyle, rebrand, new look, "start over" | **Redesign** | The look. Facts, order and argument stay |

**Refining preserves the identity: fonts, weights, letter case, palette, template and
furniture stay exactly as they are.** A brand rule or an explicit instruction beats
every rule here. If the concept is wrong, say so and propose a redesign; never slip
one in as polish. Never change a figure, name or claim without asking.

## 1. Look before you scan

Render every slide. Finish this section and write it down **before** running any
checker: a findings list decides what you notice. If a separate reviewer who has not
seen the work is available and the user wants one, give them the render and only this section.

**Squint test**, each slide: blur it, or step back. Name the first, second and third
thing you see. If the first is not what the title argues, hierarchy is wrong.

**Three-second test**, each slide: what would someone say it was about?

**Score** each lens 0-4. 4 is genuinely excellent; most decks land at 2-3.

| Lens | 0 | 2 | 4 |
|---|---|---|---|
| Argument | A pile of topics | Titles make points, gaps between them | The title column alone persuades |
| Focus | Everything the same weight | One lead on most slides | One unmistakable lead on every slide |
| Form | Text and equal boxes | Some visuals fit their content | Every chart and diagram has the shape of its argument |
| Economy | Paragraphs | Trimmed, some repetition | Nothing left to remove |
| Rhythm | One layout throughout | Some variation | Dense and quiet slides placed on purpose |
| Identity | Could be anyone's | On brand | On brand, and could only be this deck |
| Evidence | Unsourced claims | Mostly sourced | Every number sourced, dated and in units |
| Access | Fails contrast, colour-only meaning | Readable with effort | Reads from the back row and in greyscale |

**Read it as two of these people**, whichever fit the audience:

- **The skimmer** has 40 seconds and reads titles only. Do they get the ask?
- **The back row** sees it projected at 10 m. What disappears?
- **The sceptic** challenges each number. Which slide falls first?
- **The absent colleague** gets the file with no presenter. Where are they lost?
- **The second-language reader**: which idiom or acronym stops them?

## 2. Then run the checks

```bash
python3 <house-style>/scripts/check_deck.py deck.pptx --palette 'Reiser Warm'   # is it broken, or off-template?
python3 <house-style>/scripts/slop_check.py deck.pptx --density balanced         # is it generic?
```

`check_deck.py` findings must be fixed. `slop_check.py` findings are questions: fix,
or keep with a reason and pass the rule to `--allow`. Say which findings the checks
caught that you missed, and the reverse. A clean run is a floor, not a grade.

## 3. Report, worst first

| Level | Meaning |
|---|---|
| P0 | Wrong or broken: a false number, unreadable text, a missing ask |
| P1 | The point does not land: no focal element, title and body disagree |
| P2 | It lands, but reads as generic or takes work |
| P3 | Finish: an orphaned word, a 4 px misalignment |

Lead with the verdict and the total out of 32. Name **two things that work** and must
survive. Then at most five priority issues, each as: slide, what is wrong, why it costs
the audience, the specific fix. "Improve hierarchy" is not a fix; "set 94% at 96 px and
drop the other two numbers to a caption" is.

## 4. Moves

Pick **one** move per slide, the one that answers its worst finding.

| Move | Use when | Do | Stop before |
|---|---|---|---|
| **Distil** | Wordy, crowded | Ask what the slide is without each element. Delete, then move to notes, then split | Removing a condition, source or caveat a decision needs |
| **Bolder** | Flat, safe, nothing leads | Make one thing much bigger and the rest quieter. Scale and space first, colour last | Adding effects, or making everything louder |
| **Quieter** | Loud, tiring | Remove accents until one is left. Drop fills to rules, rules to space | Losing the focal element |
| **Reshape** | A grid of equal boxes | Name the relationship (sequence, cause, contrast, share, layers) and draw that | Boxes that only got rearranged |
| **Typeset** | Sizes blur together | Fewer sizes, wider steps: title at least 1.4x body. Break lines at phrases, no one-word last line | Changing the typeface or weight in a refine |
| **Space** | Everything evenly apart | Tight within a group, at least twice that between groups. More space above a heading than below | Filling the space you just made |
| **Clarify** | Jargon, labels | Say each idea once, in the audience's words. Verb and object | Changing a factual or legal term |

Work through P0 and P1 on **every** slide before polishing any one of them.

## 5. The generic-deck tells

Unchosen, each of these reads as machine output. A brand or brief can earn one back.

- Equal cards in a row, icon and heading and two lines each. Most are a table, a
  sequence or three sentences.
- A card inside a card; a coloured bar down one side of a box.
- Three big numbers with small labels, none of them the point.
- A small label above every title that only names the section. House templates
  that carry one as standing furniture keep it, but it must add context the title lacks.
- 01 / 02 / 03 on things that have no order.
- A connected diagram where every node is the same size and colour.
- Gradients, glows, glass, and shadows doing the work of hierarchy.
- Emoji or symbols as icons.
- "Not a tool. A platform." Buzzwords. An em dash in every sentence.
- A closing slide that says only "Thank you".
- The same skeleton slide after slide.

## 6. Finish

Render again and compare with the first render. Confirm the two strengths survived,
nothing outside the scope moved, and the squint test now names the right thing first
on every slide. Rerun both checks once. Two rounds that trade one problem for another
means the slide needs a different form, not a third round.
