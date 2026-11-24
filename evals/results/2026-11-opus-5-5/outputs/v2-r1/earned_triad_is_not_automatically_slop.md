This sentence does its job. It gives a clear condition ("before reopening traffic"), an imperative verb, and three specific things to check. In incident response, that's what a responder needs, so I'd keep it.

1. "the certificate, the DNS record, and the health check" — keep. It's a list of three, but each item is a real, separate check, and the list is the instruction. Cutting or merging any of them would change the procedure.

2. "verify" — improvement, if this isn't defined elsewhere in the runbook. Under pressure, "verify" can mean different things to different people. If the runbook doesn't already say what counts as verified (for example, the certificate isn't expired, the DNS record points at the right target, the health check passes), add that or link to it.

3. Format — taste. If this sits in a runbook, a three-item checklist would be easier to tick off during an incident than an inline list. As a single sentence in a narrative section, it's fine as written.
