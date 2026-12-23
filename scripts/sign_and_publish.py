import base64
import hashlib
import json
import os
import re
import sys
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import FormatChecker, ValidationError, validate


DISCOVERY_PATH = Path(".well-known/pollob-spec-discovery.json")
WELL_KNOWN_PATH = Path(".well-known/pollob-spec")
SCHEMA_PATH = Path("schemas/pollob-spec-discovery-v6.3.1.schema.json")
HTML_PATH = Path("index.html")


def canonicalize_json(value):
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    if isinstance(value, list):
        return "[" + ",".join(canonicalize_json(item) for item in value) + "]"
    if isinstance(value, dict):
        keys = sorted(value)
        return "{" + ",".join(
            json.dumps(key, ensure_ascii=False, separators=(",", ":"))
            + ":"
            + canonicalize_json(value[key])
            for key in keys
        ) + "}"
    if isinstance(value, int) and not isinstance(value, bool):
        return str(value)
    raise ValueError("Unsupported JSON value; integers and strings are the only currently supported scalar types")


def b64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def load_private_key():
    seed_b64 = os.environ.get("POLLOB_ED25519_SEED_B64URL", "").strip()
    if not seed_b64:
        raise RuntimeError("Missing required secret: POLLOB_ED25519_SEED_B64URL")
    padded = seed_b64 + "=" * (-len(seed_b64) % 4)
    try:
        seed_bytes = base64.urlsafe_b64decode(padded)
    except Exception as exc:
        raise RuntimeError("POLLOB_ED25519_SEED_B64URL is not valid Base64url") from exc
    if len(seed_bytes) != 32:
        raise RuntimeError(f"Expected 32-byte Ed25519 seed, got {len(seed_bytes)} bytes")
    return Ed25519PrivateKey.from_private_bytes(seed_bytes)


def main():
    raw_text = DISCOVERY_PATH.read_text(encoding="utf-8")
    payload = json.loads(raw_text)
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

    try:
        validate(instance=payload, schema=schema, format_checker=FormatChecker())
    except ValidationError as exc:
        location = ".".join(str(part) for part in exc.absolute_path) or "<root>"
        raise RuntimeError(f"Discovery validation failed at {location}: {exc.message}") from exc

    formatted_wire_str = json.dumps(
        payload,
        indent=2,
        ensure_ascii=False,
        allow_nan=False,
    ) + "\n"
    DISCOVERY_PATH.write_text(formatted_wire_str, encoding="utf-8", newline="\n")
    WELL_KNOWN_PATH.write_text(formatted_wire_str, encoding="utf-8", newline="\n")
    wire_bytes = formatted_wire_str.encode("utf-8")

    sha256_b64 = base64.b64encode(hashlib.sha256(wire_bytes).digest()).decode("ascii")
    content_digest = f"sha-256=:{sha256_b64}:"

    private_key = load_private_key()
    canonical_bytes = canonicalize_json(payload).encode("utf-8")
    signature_b64url = b64url_encode(private_key.sign(canonical_bytes))
    pubkey_b64url = b64url_encode(
        private_key.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
    )

    html = HTML_PATH.read_text(encoding="utf-8")
    escaped_payload = formatted_wire_str.strip().replace("\\", "\\\\").replace("`", "\\`")
    defaults_block = (
        "const PUBLISHED_DEFAULTS = {\n"
        f"        payload: `{escaped_payload}`,\n"
        f'        digest: "{content_digest}",\n'
        f'        pubkey: "{pubkey_b64url}",\n'
        f'        signature: "{signature_b64url}"\n'
        "      };"
    )
    html, count_js = re.subn(
        r"const PUBLISHED_DEFAULTS = \{[\s\S]*?\};",
        defaults_block,
        html,
        count=1,
    )
    if count_js != 1:
        raise RuntimeError("Failed to locate PUBLISHED_DEFAULTS block in index.html")

    html = re.sub(
        r"Content-Digest: sha-256=:[^:\s]+:",
        f"Content-Digest: {content_digest}",
        html,
    )
    html = re.sub(
        r"X-Spec-Signature: [A-Za-z0-9_-]+",
        f"X-Spec-Signature: {signature_b64url}",
        html,
    )
    html = re.sub(
        r"X-Spec-Public-Key: [A-Za-z0-9_-]+",
        f"X-Spec-Public-Key: {pubkey_b64url}",
        html,
    )

    HTML_PATH.write_text(html, encoding="utf-8", newline="\n")
    print(
        f"Signed v{payload['spec_version']} "
        f"| Digest: {content_digest} "
        f"| Sig: {signature_b64url[:16]}..."
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[CI-SIGN-ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
