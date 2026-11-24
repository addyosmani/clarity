# How AI Works

Traditional software follows instructions a programmer wrote. Modern AI infers them. Instead of being given explicit rules, an AI system learns patterns and relationships from large amounts of data, including ones that would be impossible for people to specify by hand.

## Learning from data

Building a model typically happens in three stages. In training, the model is shown an enormous dataset and adjusts its internal parameters. In validation, its performance is measured on data it has not seen. In deployment, it is put to work on real-world tasks.

## Neural networks

Most of today's AI is built on neural networks: interconnected layers of artificial neurons. The design was inspired by the brain, but the name oversells the comparison. These systems bear only a superficial resemblance to biological brains.

What matters is the layering. Like stations on an assembly line, each layer works on the output of the one before it, so information becomes more abstract as it moves through the network. In an image model, the first layers might detect simple edges. Deeper layers recognize shapes, then objects, then entire scenes.

## Transformers and attention

The transformer architecture changed what language models could do. Its key innovation, the attention mechanism, lets a model weigh how relevant each part of the input is when it produces each part of the output. With it, models could handle long-range dependencies in text, stay coherent across paragraphs, and perform tasks they were never explicitly trained on.

Scale matters here too. As models grow larger and their training data expands, capabilities appear that smaller systems did not have. [TK: The draft says "the data tells us" this. Which data? Name the paper or results you have in mind, or keep the claim without the appeal to data.]

## Prediction, not understanding

For all that, a large language model is doing something conceptually simple: it predicts the next token, a word or piece of a word, in a sequence.

That simplicity doesn't make the results trivial. Complex behavior emerging from simple rules is well documented elsewhere, from cellular automata to evolutionary biology to economics.

## What still goes wrong

Models can hallucinate facts, reflect biases in their training data, and consume substantial computing resources. Researchers are working on these problems through alignment, interpretability, and efficiency techniques, and those techniques are advancing rapidly. [TK: One concrete example of that progress would make this sentence more than an assurance.]

---

**What changed**

- Opened on the draft's strongest idea ("Traditional software follows instructions. AI infers them.") instead of "one of the most transformative technologies of our era" and "Let's dive in."
- Cut the closing forecast and the "future is being written in code" line. The piece now stops on what still goes wrong. If you want a closing, tell me what you'd like the reader to do with this explanation and I'll write toward that.
- Fixed an internal contradiction: the neural-network section said layers turn input into "meaningful understanding," while a later heading says "Prediction, Not Understanding." I used the draft's own phrase, "increasingly abstract," instead.
- Removed "Here's the thing," "That's it. That's the mechanism," "pivotal," "paradigm shift," and "unlocked." Turned the bold-label bullets into a sentence.
- Kept every technical claim at its original strength, including "impossible to specify manually" and "advancing rapidly."

**Two things to check**

- "Predicts the next token" describes how these models are pretrained. Most deployed assistants are also fine-tuned afterward. That's your call to add or leave out, but a technical reader may raise it.
- As written, this is an accurate general overview that many people could have written. If you have a specific reader in mind, or an example from your own work that made one of these ideas click, that would give the piece a reason to exist next to the many other explainers. Tell me who it's for and I can tune the level.
