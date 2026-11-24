## Rotate the key

> Warning: Revoking first causes an outage. Revoke the old key only in step 4, after the replacement is verified.

1. Create the replacement key.
2. Deploy the replacement key to staging, then run:

   ```sh
   keys verify --env staging
   ```

3. Verify one signed request.
4. Revoke the old key.

Change note:

- The steps and their order are unchanged.
- I moved the warning above the steps so readers see it before they start, and I added one sentence tying it to step 4. Your original wording is kept as the first sentence.
- `keys verify --env staging` now sits inside step 2, which is where your draft said to run it ("after step 2"). Before, it came after the warning, where it was easy to miss or to run too late.
- "Deploy it" became "Deploy the replacement key" so it's clear which key step 2 means.

One question: is `keys verify` how you do step 3, or is it a separate check? If it's how you verify the signed request, I can fold the command into step 3 instead. I kept them separate because merging them would change the procedure if they're different checks.
