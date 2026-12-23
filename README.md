# POLLOB-SPEC discovery draft

POLLOB-SPEC is an early-stage proposal for machine-readable discovery of AI governance documentation.

**Current status:** draft `draft-hussain-pollob-spec-00`, version 6.3.1. It is not an IETF Internet-Draft, has not been reviewed by a standards body, and should not be relied on for production governance. The project is maintained by one developer. No IANA registrations or independent audit approvals are claimed.

## Discovery document

The proposed discovery document is [`/.well-known/pollob-spec.json`](.well-known/pollob-spec.json). On GitHub Pages, it is intended to be published under the project site at:

`https://gp0ll0b.github.io/POLLOB-SPEC/.well-known/pollob-spec.json`

The project Pages site must first be enabled by a repository administrator. The hostname `gov.artificialintelligence.com` did not resolve during the latest check; the payload therefore points to the project Pages home, registration, and audit pages.

## Registration status

The proposed Well-Known URI suffix `pollob-spec.json` and media type `application/vnd.pollob-spec-discovery+json` have **not** been submitted to IANA. See [IANA-REGISTRATION.md](IANA-REGISTRATION.md) for the current checklist.

## Archived material

[`POLLOB-SPEC-001 Formalized README (1).md`](POLLOB-SPEC-001%20Formalized%20README%20(1).md) is retained as historical, author-provided draft material. Its approval, gate, and metric statements are unverified and do not represent the current project status.

## Contact

Gazi Pollob Hussain — [aikovenv@gmail.com](mailto:aikovenv@gmail.com)

## Generate the architecture diagram

Run `python aikoinfinity_agent.py` to save the diagram to `output/pollob_iana_architecture.png`, or pass a destination path as the first argument.
