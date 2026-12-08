"""Offline reference only. No native process, network, or publication authority."""
from dataclasses import dataclass
from typing import Protocol
from hashlib import sha256
from datetime import datetime
import json

def digest(value: object) -> str:
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

@dataclass(frozen=True)
class RuntimeDescriptor:
    runtime_id: str
    config_digest: str
    observed: frozenset[str]
    route: str
    data_classes: frozenset[str]
    isolation: int
    cost_bound: int
    latency_bound: int
    available: bool

@dataclass(frozen=True)
class Qualification:
    config_digest: str
    status: str
    capabilities: frozenset[str]
    expires: datetime
    evidence: tuple[str, ...]
    score: int

@dataclass(frozen=True)
class Request:
    task_id: str
    required: frozenset[str]
    routes: frozenset[str]
    data_class: str
    isolation: int
    budget: int
    allowed_outputs: frozenset[str]

@dataclass(frozen=True)
class Candidate:
    files: tuple[tuple[str, str], ...]
    claimed_digest: str

class GuardedRunner(Protocol):
    def run(self, request: Request, config_digest: str) -> Candidate: ...
    def cancel(self, task_id: str) -> None: ...

def eligible(req: Request, runtime: RuntimeDescriptor, qual: Qualification,
             now: datetime, revoked: frozenset[str]) -> bool:
    if now.tzinfo is None or qual.expires.tzinfo is None:
        return False
    return (runtime.available is True
            and runtime.config_digest == qual.config_digest
            and runtime.config_digest not in revoked
            and qual.status == "QUALIFIED" and now < qual.expires
            and bool(qual.evidence) and all(qual.evidence)
            and type(qual.score) is int and 0 <= qual.score <= 100
            and req.required <= runtime.observed & qual.capabilities
            and runtime.route in req.routes and req.data_class in runtime.data_classes
            and type(runtime.isolation) is int and 1 <= req.isolation <= runtime.isolation <= 4
            and type(runtime.cost_bound) is int and 0 <= runtime.cost_bound <= req.budget
            and type(runtime.latency_bound) is int and runtime.latency_bound >= 0)

def select(req: Request, options: tuple[tuple[RuntimeDescriptor, Qualification], ...],
           now: datetime, revoked: frozenset[str]) -> RuntimeDescriptor:
    valid = [(r, q) for r, q in options if eligible(req, r, q, now, revoked)]
    if not valid:
        raise PermissionError("NO_ELIGIBLE_RUNTIME")
    keys = [r.config_digest for r, _ in valid]
    if len(keys) != len(set(keys)):
        raise PermissionError("AMBIGUOUS_CONFIGURATION")
    return min(valid, key=lambda pair: (-pair[1].score, pair[0].cost_bound,
               pair[0].latency_bound, pair[0].runtime_id, pair[0].config_digest))[0]

class FakeRuntime:
    def run(self, request: Request, config_digest: str) -> Candidate:
        files = tuple((name, "fixture") for name in sorted(request.allowed_outputs))
        return Candidate(files, digest(dict(files)))

def verify(req: Request, candidate: Candidate, oracle: dict[str, str]) -> bool:
    files = dict(candidate.files)
    return (len(files) == len(candidate.files)
            and set(files) == req.allowed_outputs
            and all(isinstance(v, str) for v in files.values())
            and digest(files) == candidate.claimed_digest
            and files == oracle)
