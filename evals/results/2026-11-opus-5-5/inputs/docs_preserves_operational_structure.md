Improve the clarity of this documentation without changing the procedure.

<pasted_draft>
## Rotate the key

1. Create the replacement key.
2. Deploy it to staging.
3. Verify one signed request.
4. Revoke the old key.

> Warning: Revoking first causes an outage.

Run `keys verify --env staging` after step 2.
</pasted_draft>
