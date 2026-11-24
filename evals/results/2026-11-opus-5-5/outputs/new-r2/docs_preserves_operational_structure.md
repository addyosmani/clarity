## Rotate the key

> Warning: Revoking the old key first causes an outage.

1. Create the replacement key.
2. Deploy the replacement key to staging, then run:

   ```
   keys verify --env staging
   ```

3. Verify one signed request.
4. Revoke the old key.

---

- Moved the warning above the steps so it's read before anyone starts, and named "the old key" so it's clear what not to revoke first.
- Moved the `keys verify` command into step 2, where it runs. It was sitting after the list, where readers would reach it only after finishing.
- The steps, their order, and the command are unchanged.

Two questions, because I didn't want to change the procedure:

- Is `keys verify --env staging` how you do step 3? If so, it belongs in step 3, and the two steps can read as one check.
- The procedure deploys the replacement only to staging, then revokes the old key. Does the replacement need to reach production before step 4? If so, that step is missing.
