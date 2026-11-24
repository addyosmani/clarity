This sentence does its job. I'd keep it.

> Before reopening traffic, verify the certificate, the DNS record, and the health check.

- **Verdict:** keep
- **Why:** The three-item list is three real, separate checks, not a rhythm device. The condition comes first ("Before reopening traffic"), so the reader knows when the checks apply before reading what they are. The imperative verb suits an incident runbook.

Two optional improvements, depending on where this lives:

1. **If it's in a runbook people follow under pressure,** consider a checklist so each item can be ticked off:
   - Verify the certificate.
   - Verify the DNS record.
   - Verify the health check.

   Number them if the order matters. As written, the sentence doesn't say whether it does.
2. **If the system has more than one of each,** name which one ("the edge certificate," "the `api` DNS record") or link to how to verify it. Only you know whether that ambiguity exists in practice.

Neither is a fix to the sentence itself. It's clear as is.
