# IANA registration status

**Status: not submitted.** The entries below are proposals, not IANA registrations or approvals.

## Well-Known URI

- Proposed suffix: `pollob-spec.json`
- Registry: IANA Well-Known URIs, RFC 8615
- Reference: `draft-hussain-pollob-spec-00` (not currently an IETF Internet-Draft)
- Change controller: Gazi Pollob Hussain, `aikovenv@gmail.com`
- Submission status: not submitted

The proposed discovery file is [`.well-known/pollob-spec.json`](.well-known/pollob-spec.json). The `.json` suffix allows GitHub Pages to serve it using the `application/json` media type. Any final IANA request must use the suffix that is actually deployed.

## Media type

- Proposed type: `application/vnd.pollob-spec-discovery+json`
- Registry: IANA Media Types, RFC 6838
- Tree: vendor tree (proposed)
- Parameters: none proposed; UTF-8 JSON
- Intended use: proposed as COMMON
- Change controller: Gazi Pollob Hussain, `aikovenv@gmail.com`
- Submission status: not submitted

GitHub Pages currently serves the `.json` discovery file as `application/json`; it does not set the proposed vendor media type. Do not describe the vendor media type as live or registered unless hosting and IANA registration are updated accordingly.

## Hosting and verification

The intended project Pages URLs are:

- Governance overview: `https://gp0ll0b.github.io/POLLOB-SPEC/`
- Registration status: `https://gp0ll0b.github.io/POLLOB-SPEC/register/`
- Audit status: `https://gp0ll0b.github.io/POLLOB-SPEC/audit/`

The GitHub Pages source must be enabled by a repository administrator before these URLs can be considered live. The previously proposed `gov.artificialintelligence.com` hostname did not resolve in the latest environment check.

Generated signing metadata, if published, is not by itself proof of identity: clients must pin a trusted public key independently. No independent key pin, standards review, IANA submission, or audit approval is claimed by this repository.
