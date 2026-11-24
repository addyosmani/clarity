```markdown
## Rotate the key

> Warning: Revoke the old key last. Revoking it first causes an outage.

1. Create the replacement key.
2. Deploy the replacement key to staging, then run:

   `keys verify --env staging`

3. Verify one signed request.
4. Revoke the old key.
```

**What changed**

- **Moved the warning above the steps.** Right now readers see it only after step 4, by which point someone following along may already have revoked the key. "Revoke the old key last" turns the warning into something to act on; the outage consequence is unchanged.
- **Moved the verify command into step 2.** Your note said to run it "after step 2," so it now sits where that happens instead of in a trailing line people may miss.
- **"Deploy it" became "Deploy the replacement key"** so the step makes sense on its own when someone skims.

The steps, their order, and the command are unchanged.

**Two questions, because I didn't want to guess**

1. Is `keys verify --env staging` how you do step 3 ("Verify one signed request"), or is it a separate check? If it's the same thing, steps 2 and 3 could be merged into one step with the command. I kept them separate in case they aren't.
2. The procedure deploys the replacement only to staging, then revokes the old key. If the old key is also used in production, does revoking it after a staging-only deploy cause the outage the warning describes? If there's a production deploy step, it may be missing from this page. If the key is staging-only, ignore this.
