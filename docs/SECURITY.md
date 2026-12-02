# Security

- Keep credentials in OS-protected secret stores or environment variables.
- Never commit Steam tokens, passwords or database credentials.
- Run supporting services on loopback unless a network threat model requires otherwise.
- Use least privilege for database roles and Windows services.
- Audit task, model and build promotions.
- Treat account metadata as sensitive operational data.
- Do not automate XP, rank or progression farming.
- Do not implement anti-cheat bypass, memory injection or identity spoofing.

The development compose file uses explicitly local-only credentials and must never be used as production configuration.
