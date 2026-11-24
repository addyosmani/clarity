# Worked examples

These show the standard, not templates. Each one keeps every supported fact at its original
strength, adds nothing the source lacks, and still reads like a person wrote it. Match the
judgment, not the wording.

<example>
<request>Rewrite this paragraph from my engineering blog.</request>
<source>
In today's fast-moving engineering landscape, code review has quietly become the load-bearing
wall of software quality. It's not just a gate — it's a conversation, a classroom, and a
culture all at once. When our team moved to smaller pull requests last spring, review
turnaround dropped from roughly two days to about five hours, a testament to the
transformative power of keeping changes small. Ultimately, the lesson is clear: small PRs
aren't a process tweak, they're a mindset.
</source>
<rewrite>
Last spring our team moved to smaller pull requests, and review turnaround dropped from roughly
two days to about five hours. Code review is more than a gate for us, and we now think of
small pull requests as a way of working rather than a process change.
</rewrite>
<note>
- Led with the one concrete result and kept "roughly" and "about".
- Cut the metaphors and "a testament to". Kept your view that small PRs are a way of working.
- Questions that would make this worth reading: what changed in practice, a size limit or a
  norm, and why do you think it worked? The draft calls review a conversation, a classroom,
  and a culture; which one can you show with something that happened on your team?
</note>
<why>The source had one real fact and one real opinion under four flourishes. The rewrite keeps
both, reads as finished prose, and puts the questions where the author can answer them without
editing around placeholders.</why>
</example>

<example>
<request>Make this easier to read. It's for our internal wiki.</request>
<source>
The cache, which sits in front of the pricing service and which we introduced after the March
incident, stores responses for 60 seconds, meaning that price changes can take up to a minute
to appear, which is usually fine but which matters for flash sales, where the merchandising
team has asked for a way to purge it manually.
</source>
<rewrite>
The cache sits in front of the pricing service. We added it after the March incident. It stores
responses for 60 seconds, so a price change can take up to a minute to appear.

That delay is usually fine. Flash sales are the exception, and the merchandising team has asked
for a way to purge the cache manually.
</rewrite>
<why>One sentence carried five facts. Each now gets its own sentence, and the paragraph break
falls where the reader's question changes from "how does it work" to "when does it matter."
Every fact and qualifier survives.</why>
</example>

<example>
<request>Make this email warmer and more direct.</request>
<source>
Hi team, I hope this email finds you well! I wanted to reach out regarding the Q3 roadmap
review. It is important to note that we will need everyone's input in order to ensure alignment
across all stakeholders. Could you please share your top three priorities by Wednesday EOD?
This will help us move forward seamlessly. Thanks so much in advance!
</source>
<rewrite>
Hi team,

Could you send me your top three priorities for Q3 by end of day Wednesday? I'm pulling them
together for the roadmap review, and I want every team's input in the plan.

Thanks!
</rewrite>
<why>The ask moves to the first line with its deadline intact. Warmth comes from a plain,
friendly register, not from service-desk phrases.</why>
</example>

<example>
<request>Review this paragraph from a postmortem.</request>
<source>
The outage lasted 47 minutes. Detection, escalation, and rollback each took longer than our
targets. Moving forward, it is crucial that we foster a culture of operational excellence to
ensure this never happens again.
</source>
<review>
The first two sentences do the work: a measured duration and a specific list of slow phases.
The third sentence promises culture instead of a change, so the postmortem ends without an
action.

1. "foster a culture of operational excellence" — ask-author. Pattern: importance without
   mechanism. Which of the three phases will you change first, and how? One concrete action
   is worth more than the commitment.
2. "Detection, escalation, and rollback" — keep. The three items are real phases, and the list
   is the evidence.
</review>
<why>The review leads with the verdict, finds the material problem, and keeps an earned triad
instead of flagging every list of three.</why>
</example>

<example>
<request>Co-write: here is my take on incident reviews.</request>
<source>
so the thing is, every incident review we ran last year ended with the same action item,
basically "add more monitoring", and I counted, it was like eleven out of fourteen reviews.
nobody ever followed up. I think we were writing action items to end the meeting, not to change
anything. I'm not totally sure that's fair to the team though, people were exhausted.
</source>
<draft>
Last year, about eleven of our fourteen incident reviews ended with the same action item: add more
monitoring. Nobody followed up on any of them.

I think we were writing action items to end the meeting, not to change anything. I'm not sure
that's entirely fair to the team, though. People were exhausted.
</draft>
<note>
Author material: every claim and both judgments, including the closing doubt.
Model contribution: order and light compression.
Open: [TK: what did you change afterward, if anything?]
</note>
<why>The author's own contrast and doubt stay because they are the point of view. "Like
eleven" became "about eleven": the author counted but still hedged, so the hedge survives in a
form that reads well on the page.</why>
</example>
