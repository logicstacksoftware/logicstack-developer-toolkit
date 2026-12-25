"""Illustrative single-process API idempotency store; no network or production claims."""
import json
import hashlib

class IdempotencyConflict(Exception):
    pass

class Store:
    def __init__(self):
        self.records = {}
        self.effects = 0

    def submit(self, tenant, key, payload):
        if not isinstance(tenant, str) or not tenant.strip() or not isinstance(key, str) or not key.strip():
            raise ValueError("tenant and key required")
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()
        scoped = (tenant, key)
        if scoped in self.records:
            old_digest, result = self.records[scoped]
            if old_digest != digest:
                raise IdempotencyConflict("same key, different payload")
            return dict(result)
        self.effects += 1
        result = {"operation": self.effects, "status": "accepted"}
        self.records[scoped] = (digest, result)
        return dict(result)
