# Security

Never commit API keys, `.env` files, authentication cookies, private rater mappings, or local vector databases.

The final experiment reads `GEMINI_API_KEY` from the environment / supported secret stores and does not intentionally write the credential to experiment outputs.

If a credential has ever appeared in a public notebook or Git history, **removing the text is not sufficient**: revoke or rotate the credential at the provider.
