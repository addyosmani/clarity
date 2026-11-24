One thing up front: editing can make this clearer, more accurate, and shorter, but it can't make the piece yours. Nothing in the draft comes from your own experience or judgment. There's no example, no reader in mind, and no reason you're writing it now. The explanation underneath is real, though, so here is a rewrite that keeps it and drops the scaffolding.

---

# How AI Works

For many people, AI is a black box: a question goes in, an answer comes out, and what happens in between is a mystery. The middle is less mysterious than the outputs make it look.

Modern AI systems aren't programmed with rules. They learn patterns from large amounts of data, including patterns no one could write down by hand. Traditional software follows instructions. AI infers them.

That learning happens in stages. During training, the model sees a large dataset and adjusts its internal parameters. During validation, its performance is measured on data it hasn't seen, which shows whether it picked up general patterns or just memorized its examples. Then it's deployed on real tasks.

Most of these systems are neural networks: stacks of layers, each one transforming the output of the layer before. In an image model, the early layers might detect edges; deeper layers combine those into shapes, then objects, then whole scenes. The name comes from a loose analogy to the brain, and it misleads more than it helps. These networks resemble biological neurons only superficially.

The design behind today's language models is the transformer. Its key idea, attention, lets the model weigh how relevant each part of the input is when it produces each part of the output. That is what lets a model track dependencies across long stretches of text, stay coherent over several paragraphs, and handle tasks it was never explicitly trained on. Scale matters too: as models and their training data grow, they show capabilities that smaller systems didn't have. [TK: source for the scaling claim. Which result or paper are you relying on?]

For all that, what a large language model does is simple to state. It predicts the next token (a word or a piece of a word) in a sequence, adds it, and repeats. A simple rule doesn't mean trivial results. Complex behavior emerging from simple rules is well documented elsewhere, from cellular automata to evolution to economies.

The same systems still fail in ways that matter. They can state false things confidently, reproduce biases in their training data, and take substantial computing power to train and run. Researchers are working on these problems through alignment, interpretability, and efficiency research.

---

**What changed**

- **Cut:** the opening claim about AI "reshaping industries," "Let's dive in," "pivotal moment," "It's important to note," "Here's the thing," "That's it. That's the mechanism.," the "Looking ahead" paragraph, and the closing line about the future being written in code. They asserted importance without adding information, and the last two paragraphs restated the topic instead of ending it.
- **Restructured:** I dropped the section headings and the bullet list so each paragraph leads into the next: learning, then networks, then transformers, then what the model actually does, then where it fails. If this is going on a site as a reference explainer, the headings can come back.
- **Removed a claim:** the "Prediction, Not Understanding" heading argued that models don't understand, but the section only showed that they predict tokens. I kept the description and dropped the stronger claim. If you believe it, that's an argument worth making, but it needs its own support.
- **Fixed an inconsistency:** the draft said networks were "inspired by the structure of the human brain," then said the name was misleading. I merged those into one honest statement.
- **What I added:** a short definition of "token," and one clause on why validation uses unseen data. Both are standard and accurate, but they're my additions, so check them against your intended reader.
- **Unchanged in substance:** the training/validation/deployment stages, the edges-to-scenes example, the attention mechanism, the scaling claim, the emergence comparison, and the three limitations.

**Things to check**

- The scaling claim needs a source (marked [TK]). Also, whether larger models show truly "emergent" abilities is debated among researchers. If you keep the idea, you may want to acknowledge that.
- "Researchers are working on these problems" is still vague. If you have a specific example of progress on one of them, it would make a stronger ending than this general statement.

**If you want it to read as yours**

Answer one or two of these and I'll work your material in:

1. Who is this for? A colleague, your parents, people in your industry? What do they get wrong about AI now?
2. When did any of this click for you? Was there a moment, a project, or an output that changed how you thought about what these systems do?
3. Where do you land on the "prediction vs. understanding" question, and why?
