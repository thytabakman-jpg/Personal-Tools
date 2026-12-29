"""Deterministic, side-effect-free resource admission and sampling policy.

This module decides whether telemetry supports waiting, admission, continuation,
or a stop request. It never starts, stops, or signals a process.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from math import isfinite
from typing import Any, Mapping

MIB = 1024 * 1024


@dataclass(frozen=True)
class PolicyConfig:
    admission_ram_mib: float = 4096.0
    admission_cpu_pct: float = 50.0
    admission_disk_bytes_sec: float = 20 * MIB
    admission_gpu_engine_pct: float = 25.0
    quiet_window_seconds: float = 60.0
    cooldown_seconds: float = 120.0
    core_max_age_seconds: float = 5.0
    disk_max_age_seconds: float = 15.0
    gpu_max_age_seconds: float = 45.0
    active_gpu_max_age_seconds: float = 20.0
    stop_ram_mib: float = 1536.0
    stop_cpu_pct: float = 85.0
    stop_disk_bytes_sec: float = 80 * MIB
    stop_gpu_engine_pct: float = 50.0


DEFAULT_CONFIG = PolicyConfig()


@dataclass(frozen=True)
class PolicyState:
    schema_version: int = 1
    quiet_since: float | None = None
    cooldown_until: float | None = None
    last_evaluated_at: float | None = None

    def __post_init__(self) -> None:
        if type(self.schema_version) is not int or self.schema_version != 1:
            raise ValueError("UNSUPPORTED_POLICY_STATE_SCHEMA")
        for key in ("quiet_since", "cooldown_until", "last_evaluated_at"):
            value = getattr(self, key)
            if value is not None and (not _is_number(value) or float(value) < 0):
                raise ValueError("INVALID_POLICY_STATE:" + key)

    def to_record(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "quiet_since": self.quiet_since,
            "cooldown_until": self.cooldown_until,
            "last_evaluated_at": self.last_evaluated_at,
        }

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> "PolicyState":
        if not isinstance(record, Mapping) or type(record.get("schema_version")) is not int or record.get("schema_version") != 1:
            raise ValueError("UNSUPPORTED_POLICY_STATE_SCHEMA")
        values = {}
        for key in ("quiet_since", "cooldown_until", "last_evaluated_at"):
            value = record.get(key)
            if value is not None and (not _is_number(value) or value < 0):
                raise ValueError("INVALID_POLICY_STATE:" + key)
            values[key] = float(value) if value is not None else None
        return cls(schema_version=1, **values)


@dataclass(frozen=True)
class SamplingSchedule:
    core_seconds: int = 2
    disk_seconds: int = 5
    gpu_memory_seconds: int = 30
    gpu_engine_seconds: int = 30
    mode: str = "NORMAL"


@dataclass(frozen=True)
class PolicyDecision:
    status: str
    reasons: tuple[str, ...]
    quiet_seconds: float | None
    fresh_metrics: tuple[str, ...]
    schedule: SamplingSchedule


def _is_number(value: Any) -> bool:
    return type(value) in (int, float) and isfinite(float(value))


def _metric(snapshot: Mapping[str, Any], group: str, key: str, now: float,
            max_age: float, label: str) -> tuple[float | int | None, str | None]:
    section = snapshot.get(group)
    if not isinstance(section, Mapping):
        return None, "MISSING_" + label
    sampled_at = section.get("sampled_at")
    value = section.get(key)
    if not _is_number(sampled_at):
        return None, "MISSING_TIMESTAMP_" + label
    age = now - float(sampled_at)
    if age < 0:
        return None, "FUTURE_TIMESTAMP_" + label
    if age > max_age:
        return None, "STALE_" + label
    if not _is_number(value) or float(value) < 0:
        return None, "INVALID_" + label
    return float(value), None


def _collect(snapshot: Mapping[str, Any], now: float, config: PolicyConfig,
             active: bool) -> tuple[dict[str, float | int], tuple[str, ...], tuple[str, ...]]:
    gpu_age = config.active_gpu_max_age_seconds if active else config.gpu_max_age_seconds
    specs = (
        ("core", "available_mib", config.core_max_age_seconds, "AVAILABLE_RAM"),
        ("core", "cpu_pct", config.core_max_age_seconds, "SYSTEM_CPU"),
        ("core", "worker_count", config.core_max_age_seconds, "WORKER_COUNT"),
        ("disk", "bytes_per_sec", config.disk_max_age_seconds, "DISK_ACTIVITY"),
        ("gpu_engine", "busy_pct", gpu_age, "GPU_ENGINE"),
    )
    values: dict[str, float | int] = {}
    fresh: list[str] = []
    issues: list[str] = []
    for group, key, max_age, label in specs:
        value, issue = _metric(snapshot, group, key, now, max_age, label)
        if issue:
            issues.append(issue)
            continue
        if key == "worker_count":
            if type(snapshot[group][key]) is not int:
                issues.append("INVALID_WORKER_COUNT")
                continue
            values[key] = int(value)
        else:
            values[key] = float(value)
        fresh.append(label)
    if "cpu_pct" in values and values["cpu_pct"] > 100.0:
        issues.append("INVALID_SYSTEM_CPU")
    return values, tuple(issues), tuple(fresh)


def choose_sampling_schedule(snapshot: Mapping[str, Any] | None = None,
                             *, server_running: bool = False,
                             config: PolicyConfig = DEFAULT_CONFIG) -> SamplingSchedule:
    """Return the measured fast core cadence and slower, cost-aware GPU tiers."""
    if server_running:
        return SamplingSchedule(2, 5, 15, 15, "ACTIVE_GUARD")
    near = False
    if isinstance(snapshot, Mapping):
        core = snapshot.get("core", {})
        disk = snapshot.get("disk", {})
        gpu = snapshot.get("gpu_engine", {})
        ram = core.get("available_mib") if isinstance(core, Mapping) else None
        cpu = core.get("cpu_pct") if isinstance(core, Mapping) else None
        workers = core.get("worker_count") if isinstance(core, Mapping) else None
        disk_rate = disk.get("bytes_per_sec") if isinstance(disk, Mapping) else None
        gpu_rate = gpu.get("busy_pct") if isinstance(gpu, Mapping) else None
        near = (
            (_is_number(ram) and float(ram) < config.admission_ram_mib + 512.0)
            or (_is_number(cpu) and float(cpu) >= 40.0)
            or (type(workers) is int and workers > 0)
            or (_is_number(disk_rate) and float(disk_rate) >= 15 * MIB)
            or (_is_number(gpu_rate) and float(gpu_rate) >= 20.0)
        )
    if near:
        return SamplingSchedule(2, 5, 15, 30, "NEAR_THRESHOLD")
    return SamplingSchedule(2, 5, 30, 30, "NORMAL")


def evaluate(snapshot: Mapping[str, Any], state: PolicyState, now: float,
             config: PolicyConfig = DEFAULT_CONFIG, *,
             server_running: bool = False,
             server_owned: bool = False) -> tuple[PolicyDecision, PolicyState]:
    """Evaluate one snapshot and return a decision plus new immutable state."""
    if not isinstance(state, PolicyState):
        raise ValueError("POLICY_STATE_REQUIRED")
    if type(server_running) is not bool or type(server_owned) is not bool:
        raise ValueError("SERVER_OWNERSHIP_FLAGS_MUST_BE_BOOLEAN")
    if not _is_number(now) or float(now) < 0:
        raise ValueError("INVALID_MONOTONIC_TIME")
    now = float(now)
    if server_owned and not server_running:
        raise ValueError("OWNED_SERVER_NOT_RUNNING")
    schedule = choose_sampling_schedule(snapshot, server_running=server_running, config=config)

    if not isinstance(snapshot, Mapping):
        new_state = replace(state, quiet_since=None, last_evaluated_at=now)
        return PolicyDecision("DEFER_TELEMETRY", ("INVALID_SNAPSHOT",), None, (), schedule), new_state

    if state.last_evaluated_at is not None and now < state.last_evaluated_at:
        new_state = replace(state, quiet_since=None, last_evaluated_at=now)
        return PolicyDecision("DEFER_CLOCK_REGRESSION", ("MONOTONIC_CLOCK_REGRESSION",),
                              None, (), schedule), new_state

    values, issues, fresh = _collect(snapshot, now, config, server_running)
    base_state = replace(state, last_evaluated_at=now)

    if server_running and not server_owned:
        new_state = replace(base_state, quiet_since=None)
        reasons = ("UNOWNED_SERVER_PRESENT",) + issues
        return PolicyDecision("OBSERVE_ONLY_UNOWNED_SERVER", reasons, None, fresh, schedule), new_state

    if issues:
        new_state = replace(base_state, quiet_since=None)
        if server_running and server_owned:
            reasons = ("OWNED_SERVER_TELEMETRY_UNSAFE",) + issues
            return PolicyDecision("STOP_REQUIRED", reasons, None, fresh, schedule), new_state
        return PolicyDecision("DEFER_TELEMETRY", issues, None, fresh, schedule), new_state

    if server_running and server_owned:
        stop_reasons: list[str] = []
        if values["available_mib"] < config.stop_ram_mib:
            stop_reasons.append("RAM_BELOW_STOP_FLOOR")
        if values["cpu_pct"] > config.stop_cpu_pct:
            stop_reasons.append("CPU_ABOVE_STOP_CEILING")
        if values["bytes_per_sec"] > config.stop_disk_bytes_sec:
            stop_reasons.append("DISK_ABOVE_STOP_CEILING")
        if values["busy_pct"] > config.stop_gpu_engine_pct:
            stop_reasons.append("GPU_ABOVE_STOP_CEILING")
        if values["worker_count"] > 0:
            stop_reasons.append("COMPETING_WORKER_PRESENT")
        new_state = replace(base_state, quiet_since=None)
        if stop_reasons:
            return PolicyDecision("STOP_REQUIRED", tuple(stop_reasons), None, fresh, schedule), new_state
        return PolicyDecision("CONTINUE_OWNED_SERVER", (), None, fresh, schedule), new_state

    if state.cooldown_until is not None and now < state.cooldown_until:
        new_state = replace(base_state, quiet_since=None)
        return PolicyDecision("COOLDOWN", ("POST_STOP_COOLDOWN_ACTIVE",),
                              0.0, fresh, schedule), new_state

    defer_reasons: list[str] = []
    if values["available_mib"] < config.admission_ram_mib:
        defer_reasons.append("RAM_BELOW_ADMISSION_THRESHOLD")
    if values["cpu_pct"] >= config.admission_cpu_pct:
        defer_reasons.append("CPU_AT_OR_ABOVE_ADMISSION_THRESHOLD")
    if values["bytes_per_sec"] >= config.admission_disk_bytes_sec:
        defer_reasons.append("DISK_AT_OR_ABOVE_ADMISSION_THRESHOLD")
    if values["busy_pct"] >= config.admission_gpu_engine_pct:
        defer_reasons.append("GPU_AT_OR_ABOVE_ADMISSION_THRESHOLD")
    if values["worker_count"] > 0:
        defer_reasons.append("COMPETING_WORKER_PRESENT")
    if defer_reasons:
        new_state = replace(base_state, quiet_since=None)
        return PolicyDecision("DEFER_RESOURCE", tuple(defer_reasons), None, fresh, schedule), new_state

    quiet_since = state.quiet_since if state.quiet_since is not None else now
    quiet_seconds = max(0.0, now - quiet_since)
    new_state = replace(base_state, quiet_since=quiet_since)
    if quiet_seconds >= config.quiet_window_seconds:
        return PolicyDecision("ELIGIBLE_FOR_ADMISSION", (), quiet_seconds, fresh, schedule), new_state
    return PolicyDecision("WAIT_QUIET_WINDOW", ("QUIET_WINDOW_NOT_COMPLETE",),
                          quiet_seconds, fresh, schedule), new_state


def record_owned_server_stopped(state: PolicyState, now: float,
                                config: PolicyConfig = DEFAULT_CONFIG) -> PolicyState:
    """Record a confirmed stop of a process owned by the calling supervisor."""
    if not isinstance(state, PolicyState) or not _is_number(now) or float(now) < 0:
        raise ValueError("INVALID_STOP_RECEIPT")
    now = float(now)
    if state.last_evaluated_at is not None and now < state.last_evaluated_at:
        raise ValueError("STOP_TIME_REGRESSION")
    return replace(state, quiet_since=None,
                   cooldown_until=now + config.cooldown_seconds,
                   last_evaluated_at=now)
