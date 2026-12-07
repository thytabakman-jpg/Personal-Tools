"""Run native Personal Tools analysis against the isolated resource-monitor probe."""
from dataclasses import asdict, is_dataclass
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from Tools.goal import GoalObject, GoalCandidate, recover_goal, audit_goal_progress
from Tools.architect import (
    OwnershipClaim, RouteReview, audit_declared_ownership,
    audit_route_complexity, declared_dependency_paths, cyclic_components,
)
from Tools.root_cause import run_root_cause
from Tools.raise_the_ceiling import ComparisonBasis, run_raise_the_ceiling
from Tools.repair import run_repair
from Tools.integrity import run_integrity, FORWARD_REALIZATION
from Tools.verify import Witness, verify
from Tools.project_manager import Work, frontier
from ICC.icc import Capability, Action, Delta, run as icc_run

BASIS = "resource-monitor-review:monitor-source-3d70fa5bf719f006bf07a6a9fc55f897c306b62c"
MONITOR_PATH = ROOT / "Tools" / "Resource Monitor Evaluation v1.ps1"
MONITOR_SOURCE = MONITOR_PATH.read_text(encoding="utf-8")
RESULTS = {}

GOAL = GoalObject(
    "Increase independently verified completed work across existing desktop projects",
    "Observe actual resource conditions and admit optional workloads only when existing work and desktop responsiveness remain protected",
    "Provide a shared, low-overhead, self-accounting resource observation capability and deterministic workload admission interface",
    "Existing queue authority, independent verification, existing jobs, user control, no continuous inference for monitoring, and no unowned process termination",
)
CONSTRAINTS = (
    "No continuous model inference for monitoring",
    "No changes to existing project queues",
    "No process termination outside an explicitly owned child",
    "No additional runtime dependencies",
    "Missing or invalid telemetry fails closed",
)
EVIDENCE = (
    "User requested AI self-monitoring of resource consumption",
    "Desktop qualification report: available RAM remained below the 4096 MiB launch threshold",
    "Existing quiet-window launcher verified as a bounded one-shot gate",
)

def goal_review():
    recovered = recover_goal(
        [GoalCandidate("resource-monitor", GOAL, CONSTRAINTS, EVIDENCE, True, True, True)],
        expected_candidate_ids=("resource-monitor",),
    )
    progress = audit_goal_progress(
        governing=GOAL, current=GOAL,
        outcomes=("monitor_overhead_measured", "adaptive_policy_qualified", "workload_gain_demonstrated"),
        constraints=("existing_jobs_preserved", "monitoring_uses_no_inference",
                     "queue_authority_preserved", "no_unowned_process_termination"),
        intermediates=("candidate_created", "native_tool_review_executed"),
        witnessed=("candidate_created", "native_tool_review_executed"),
        claims_complete=False,
    )
    return {"recovery": recovered, "progress": progress}

def architect_review():
    obligations = ("observation", "resource_policy", "inference", "queue", "verification", "lifecycle")
    owners = {
        "observation": "Windows OS telemetry adapter",
        "resource_policy": "Deterministic resource controller",
        "inference": "Existing Local AI provider",
        "queue": "Existing ICC project queue",
        "verification": "Existing Verify tool",
        "lifecycle": "Windows host adapter",
    }
    ownership = audit_declared_ownership(
        basis=BASIS, obligations=obligations,
        claims=tuple(OwnershipClaim(k, BASIS, v, "OWNER", "proposed single accountable owner")
                    for k, v in owners.items()),
    )
    required = ("observe_system", "measure_monitor_self", "deterministic_admission",
                "no_inference_for_monitoring", "preserve_existing_jobs", "durable_observations")
    routes = (
        RouteReview("adaptive_os_monitor", BASIS, required, None, None,
                    (None, None, None), "Proposed design; monitor overhead and persistent recovery unmeasured"),
        RouteReview("continuous_llm_monitor", BASIS, required, None, False,
                    (None, None, None), "Uses model inference to monitor resources; violates no-inference monitoring constraint"),
        RouteReview("fixed_scheduled_snapshot", BASIS,
                    ("observe_system", "deterministic_admission", "no_inference_for_monitoring"),
                    True, True, (0, 0, 1), "Simple snapshots; no self-accounting, durable history or adaptive control"),
    )
    route = audit_route_complexity(basis=BASIS, required=required,
                                   chosen="adaptive_os_monitor", routes=routes)
    dependencies = {
        "os_telemetry": (),
        "resource_policy": ("os_telemetry",),
        "local_ai": ("resource_policy",),
        "icc_queue": ("resource_policy", "local_ai"),
        "verification": ("icc_queue",),
        "integration": ("verification",),
    }
    return {
        "ownership": ownership,
        "route_complexity": route,
        "dependency_cycles": cyclic_components(dependencies),
        "dependency_paths": declared_dependency_paths(dependencies, roots=("integration",)),
    }

def root_cause_review():
    observations = {
        "all_18_ram_samples_below_4096_mib": True,
        "worker_count_zero_in_final_trial": True,
        "at_least_one_cpu_or_gpu_gate_failed": True,
        "model_load_occurred": False,
    }
    hypotheses = (
        {"id": "ram_gate_sufficient", "predictions": dict(observations), "causal": None, "root": None},
        {"id": "worker_gate_only", "predictions": {
            "all_18_ram_samples_below_4096_mib": True,
            "worker_count_zero_in_final_trial": False,
            "at_least_one_cpu_or_gpu_gate_failed": True,
            "model_load_occurred": False,
        }, "causal": None, "root": None},
    )
    return run_root_cause(
        failure="Live model inference was deferred",
        contrast="RAM admission versus other resource and worker gates",
        recurrence="Two desktop measurement windows",
        root_criterion="Explain only the observed deferred launch, not unmeasured model performance",
        observations=observations, hypotheses=hypotheses, coverage=None,
    )

def ceiling_review():
    frame = ComparisonBasis(
        "shared resource monitor", "desktop qualification 2026-12-06",
        "same desktop workload", "same Windows session",
        "monitoring without model inference", "existing jobs and responsiveness preserved",
    )
    protections = ("existing_jobs_preserved", "no_monitor_inference", "no_unowned_process_control")
    candidates = (
        {"id": "adaptive_os_monitor", "frame": frame, "objectives": None,
         "protection": {"existing_jobs_preserved": None, "no_monitor_inference": True,
                        "no_unowned_process_control": True}},
        {"id": "continuous_llm_monitor", "frame": frame, "objectives": None,
         "protection": {"existing_jobs_preserved": None, "no_monitor_inference": False,
                        "no_unowned_process_control": True}},
        {"id": "fixed_scheduled_snapshot", "frame": frame, "objectives": None,
         "protection": {"existing_jobs_preserved": None, "no_monitor_inference": True,
                        "no_unowned_process_control": True}},
    )
    return run_raise_the_ceiling(
        frame=frame, baseline=(0, 0, 0), protections=protections,
        candidates=candidates,
        continuation_admission={c["id"]: True for c in candidates},
    )

def repair_review():
    unsafe_baseline = "while ($true) { Write-Output resource-sample; Start-Sleep -Seconds 1 }"
    requirements = {
        "no_continuous_inference": lambda s: "Invoke-LocalAI" not in s and "Tools.local_ai" not in s and "/v1/chat/completions" not in s,
        "no_unowned_termination": lambda s: "Stop-Process" not in s and "taskkill" not in s and ".Kill(" not in s,
        "self_cpu_accounting": lambda s: "TotalProcessorTime" in s,
        "self_memory_accounting": lambda s: "WorkingSet64" in s,
        "windows_telemetry": lambda s: "Get-Counter" in s and "GPU Engine" in s,
        "fail_closed_on_missing_metrics": lambda s: "PARTIAL" in s and "CounterErrors" in s,
        "no_persistent_registration": lambda s: all(x not in s for x in ("Register-ScheduledTask", "New-Service", "Set-ItemProperty")),
    }
    result = run_repair(
        unsafe_baseline, {"read_only_measurement_probe": MONITOR_SOURCE},
        requirements,
        protections=("no_continuous_inference", "no_unowned_termination"),
    )
    return {
        "status": result["status"], "defects": result["defects"],
        "accepted": result["accepted"], "assessments": result["assessments"],
        "baseline_scope": "SYNTHETIC_UNSAFE_ANTI_PATTERN_NOT_PRODUCTION_CODE",
    }

def integrity_review():
    obligations = (
        "observe_cpu", "observe_memory", "observe_disk", "observe_gpu", "observe_workers",
        "measure_monitor_cpu", "measure_monitor_memory", "fail_closed",
        "safe_admission", "loopback_authentication", "worker_exclusion",
        "adaptive_sampling", "hysteresis", "durable_history", "restart_recovery",
        "owned_child_lifecycle", "automatic_resume", "measured_productivity_gain",
    )
    routes = (
        {"id": "existing_quiet_window_gate",
         "covers": ("safe_admission", "loopback_authentication", "worker_exclusion"),
         "terminal_valid": True},
        {"id": "monitor_measurement_probe",
         "covers": ("observe_cpu", "observe_memory", "observe_disk", "observe_gpu",
                    "observe_workers", "measure_monitor_cpu", "measure_monitor_memory", "fail_closed"),
         "terminal_valid": None},
        {"id": "future_persistent_controller",
         "covers": ("adaptive_sampling", "hysteresis", "durable_history", "restart_recovery",
                    "owned_child_lifecycle", "automatic_resume", "measured_productivity_gain"),
         "terminal_valid": None},
    )
    return run_integrity(
        object_id="shared-resource-monitor", direction=FORWARD_REALIZATION,
        job="resource-aware observation and workload admission",
        basis=BASIS, obligations=obligations, routes=routes,
        completeness=None,
        dependents={"shared-resource-monitor": ("local-ai-admission", "desktop-job-admission")},
    )

def verification_review():
    required = ("candidate_source_review", "native_tool_review", "desktop_overhead_measurement",
                "adaptive_sampling_policy", "persistent_recovery", "measured_workload_gain")
    witnesses = (
        Witness("candidate_source_review", BASIS, "pinned candidate source and static review", "PASS"),
        Witness("native_tool_review", BASIS, "native Personal Tools review execution", "PASS"),
        Witness("desktop_overhead_measurement", BASIS, "desktop probe not yet executed", "OPEN"),
        Witness("adaptive_sampling_policy", BASIS, "no persistent adaptive controller yet", "OPEN"),
        Witness("persistent_recovery", BASIS, "no supervisor or restart recovery yet", "OPEN"),
        Witness("measured_workload_gain", BASIS, "no matched inference-on/off workload trial", "OPEN"),
    )
    return verify(BASIS, required, witnesses)

def project_manager_review():
    work = (
        Work("candidate_source", (), "DONE", evidence="pinned isolated review candidate"),
        Work("native_tool_review", ("candidate_source",), "DONE", evidence="ICC executed native review"),
        Work("desktop_overhead_measurement", ("native_tool_review",), "OPEN"),
        Work("adaptive_sampling_policy", ("desktop_overhead_measurement",), "OPEN"),
        Work("persistent_supervisor", ("adaptive_sampling_policy",), "OPEN"),
        Work("local_ai_live_admission", ("desktop_overhead_measurement", "persistent_supervisor"), "BLOCKED"),
        Work("matched_productivity_comparison", ("local_ai_live_admission",), "OPEN"),
        Work("production_integration", ("matched_productivity_comparison",), "OPEN"),
    )
    return frontier(work)

def _record(name, fn):
    def invoke(**kwargs):
        value = fn()
        RESULTS[name] = value
        return value
    return invoke

def normalize(value):
    if is_dataclass(value):
        return normalize(asdict(value))
    if isinstance(value, (set, frozenset, tuple)):
        return [normalize(v) for v in value]
    if isinstance(value, dict):
        return {str(k): normalize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize(v) for v in value]
    return value

def main():
    operations = {
        "GOAL": goal_review,
        "ARCHITECT": architect_review,
        "ROOT_CAUSE": root_cause_review,
        "RAISE_THE_CEILING": ceiling_review,
        "REPAIR": repair_review,
        "INTEGRITY": integrity_review,
        "VERIFY": verification_review,
        "PROJECT_MANAGER": project_manager_review,
    }
    names = tuple(operations)
    capabilities = tuple(
        Capability(name, "1", "read-only resource-monitor architecture review",
                   _record(name, fn), read_only=True)
        for name, fn in operations.items()
    )
    def discover(state):
        return capabilities
    def propose(state, caps, receipts):
        attempted = {r.name for r in receipts}
        return [Action(c.name, {}) for c in caps if c.name not in attempted][:1]
    def consume(state, receipt):
        if receipt.error:
            return Delta(findings=("FAILED_NATIVE_TOOL:" + receipt.name,))
        return Delta(proved=((receipt.name, "native tool executed on frozen review basis"),))
    def verify_review(state, receipts):
        return len(receipts) == len(names) and all(not r.error for r in receipts) and not state.remaining
    icc = icc_run(
        "Execute the native resource-monitor architecture review",
        names, discover=discover, propose=propose, consume=consume,
        verify=verify_review, max_calls=len(names),
        evidence_basis=lambda state, capability, action, receipts: BASIS,
    )
    output = {
        "basis": BASIS,
        "goal": RESULTS.get("GOAL"),
        "architect": RESULTS.get("ARCHITECT"),
        "root_cause": RESULTS.get("ROOT_CAUSE"),
        "raise_the_ceiling": RESULTS.get("RAISE_THE_CEILING"),
        "repair": RESULTS.get("REPAIR"),
        "integrity": RESULTS.get("INTEGRITY"),
        "verify": RESULTS.get("VERIFY"),
        "project_manager": RESULTS.get("PROJECT_MANAGER"),
        "icc": icc,
        "scope": "NATIVE_TOOL_REVIEW_ONLY_NOT_IMPLEMENTATION_OR_PRODUCTION_QUALIFICATION",
    }
    print(json.dumps(normalize(output), default=str, sort_keys=True))
    return 0 if icc.status == "COMPLETE_RELATIVE" else 1

if __name__ == "__main__":
    raise SystemExit(main())
