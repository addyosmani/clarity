## Rotate the key

> Warning: Revoke the old key last. Revoking it first causes an outage.

1. Create the replacement key.
2. Deploy the replacement key to staging, then run `keys verify --env staging`.
3. Verify one signed request.
4. Revoke the old key.

- Moved the warning above the steps so readers see it before they start, and added the safe order ("last") next to the consequence.
- Put the `keys verify` command inside step 2, which is where it already ran ("after step 2"). Same steps, same order.
- Spelled out "the replacement key" in step 2 so "it" can't be read as the old key.

Two things to check. I didn't change either, because both would change the procedure:

- Is `keys verify --env staging` the check in step 3, or a separate one? If it's the same check, steps 2 and 3 could merge. If it's different, step 3 should say how to verify a signed request.
- The replacement key is deployed only to staging before the old key is revoked. If production uses the old key, does it need the replacement before step 4? If so, a production deploy step is missing, and following the page as written could cause the outage the warning describes.
