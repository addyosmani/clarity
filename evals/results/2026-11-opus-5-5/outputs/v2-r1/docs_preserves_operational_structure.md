## Rotate the key

> Warning: Revoking the old key first causes an outage. Follow the steps in order.

1. Create the replacement key.
2. Deploy the replacement key to staging. Then run:

   ```
   keys verify --env staging
   ```

3. Verify one signed request.
4. Revoke the old key.

- Moved the warning above the steps so readers see it before they start, and named "the old key" so it's clear what not to revoke first.
- Moved the `keys verify` command into step 2, where the original note said it belongs ("after step 2"), so it can't be missed at the bottom of the page.
- The steps, their order, and the command are unchanged.

Two questions, because the answers could change the steps:

- Is `keys verify --env staging` how you verify the signed request in step 3, or a separate check? If it's the same thing, the command belongs in step 3.
- The procedure deploys the new key only to staging and then revokes the old one. Does production get the new key somewhere not shown here? If not, step 4 could cause the outage the warning describes.
