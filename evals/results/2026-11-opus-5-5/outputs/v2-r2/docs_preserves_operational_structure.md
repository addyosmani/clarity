## Rotate the key

> Warning: Revoke the old key last. Revoking it first causes an outage.

1. Create the replacement key.
2. Deploy the replacement key to staging, then run:

   ```
   keys verify --env staging
   ```

3. Verify one signed request.
4. Revoke the old key.

---

- I moved the warning above the steps so readers see it before they start, not after they've finished. "Revoke the old key last" restates step 4's position. The warning itself is unchanged.
- I put the `keys verify` command inside step 2, since your draft says to run it after that step. The order and the four steps are the same.
- Two questions, since I didn't want to guess and change the procedure. Is `keys verify --env staging` how you do step 3? If so, it belongs in step 3 instead. And the replacement key only goes to staging before the old one is revoked. If production uses the old key, does it need a production deploy step before step 4?
