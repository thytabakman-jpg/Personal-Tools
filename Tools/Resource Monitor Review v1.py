"""Run native Personal Tools analysis against measured resource-monitor profiles."""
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

BASIS = "resource-monitor-review:source-commit-44084ce46a6b8954de027e6e892156e052e4d77f"
MONITOR_PATH = ROOT / "Tools" / "Resource Monitor Evaluation v1.ps1"
MONITOR_SOURCE = MONITOR_PATH.read_text(encoding="utf-8")
NATIVE_CORE_PATH = ROOT / "Tools" / "Resource Monitor Native Core v1.py"
NATIVE_CORE_SOURCE = NATIVE_CORE_PATH.read_text(encoding="utf-8")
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
    "Two desktop PowerShell overhead runs completed with 290 regression tests passing",
    "Five metric-profile cost attribution completed at a corrected five-second cadence",
    "Native Win32 core sampler created using only Python standard-library ctypes",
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
        intermediates=("candidate_created", "native_tool_review_executed", "desktop_probe_completed",
                       "fixed_cadence_qualified", "metric_cost_attribution_completed",
                       "native_core_source_created"),
        witnessed=("candidate_created", "native_tool_review_executed", "desktop_probe_completed",
                   "fixed_cadence_qualified", "metric_cost_attribution_completed",
                   "native_core_source_created", "monitor_overhead_measured", "monitoring_uses_no_inference",
                   "queue_authority_preserved", "no_unowned_process_termination"),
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
                "no_inference_for_monitoring", "preserve_existing_jobs", "durable_observations",
                "adaptive_sampling")
    routes = (
        RouteReview("tiered_os_monitor", BASIS, required, None, None,
                    (None, None, None), "Measured probe supports tiered sampling; persistent controller and productivity not qualified"),
        RouteReview("python_win32_native_core", BASIS, required, None, None,
                    (None, None, None), "Native core sampler created; desktop latency and process-access reliability pending"),
        RouteReview("continuous_llm_monitor", BASIS, required, None, False,
                    (None, None, None), "Uses model inference to monitor resources; violates no-inference monitoring constraint"),
        RouteReview("fixed_scheduled_snapshot", BASIS,
                    ("observe_system", "deterministic_admission", "no_inference_for_monitoring"),
                    True, True, (0, 0, 1), "Simple snapshots; lacks self-accounting, durable history and adaptive control"),
    )
    route = audit_route_complexity(basis=BASIS, required=required,
                                   chosen="tiered_os_monitor", routes=routes)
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
    launch_observations = {
        "all_18_ram_samples_below_4096_mib": True,
        "worker_count_zero_in_final_trial": True,
        "at_least_one_cpu_or_gpu_gate_failed": True,
        "model_load_occurred": False,
    }
    launch_hypotheses = (
        {"id": "ram_gate_sufficient", "predictions": dict(launch_observations), "causal": None, "root": None},
        {"id": "worker_gate_only", "predictions": {
            "all_18_ram_samples_below_4096_mib": True,
            "worker_count_zero_in_final_trial": False,
            "at_least_one_cpu_or_gpu_gate_failed": True,
            "model_load_occurred": False,
        }, "causal": None, "root": None},
    )
    launch = run_root_cause(
        failure="Live model inference was deferred",
        contrast="RAM admission versus other resource and worker gates",
        recurrence="Two desktop measurement windows",
        root_criterion="Explain only the observed deferred launch, not unmeasured model performance",
        observations=launch_observations, hypotheses=launch_hypotheses, coverage=None,
    )
    monitor_observations = {
        "all_five_profiles_complete": True,
        "all_five_profiles_zero_partial_samples": True,
        "all_five_profiles_zero_cadence_misses": True,
        "all_five_profiles_start_spacing_within_30ms_of_5000": True,
        "core_mean_sample_ms": 1205.5,
        "gpu_engine_mean_sample_ms": 1695.02,
        "full_mean_sample_ms": 1816.1,
        "gpu_engine_incremental_ms_over_core": 489.52,
        "gpu_engine_mean_cpu_pct": 1.6,
        "monitor_peak_working_set_mib_max": 90.18,
        "model_server_present": False,
    }
    monitor_hypotheses = (
        {"id": "gpu_engine_counter_adds_material_sample_cost", "predictions": dict(monitor_observations),
         "causal": None, "root": None},
        {"id": "core_sampler_under_500ms", "predictions": {
            **monitor_observations, "core_mean_sample_ms": 400.0},
         "causal": None, "root": None},
        {"id": "monitor_peak_memory_under_80mib", "predictions": {
            **monitor_observations, "monitor_peak_working_set_mib_max": 70.0},
         "causal": None, "root": None},
    )
    monitor = run_root_cause(
        failure="Resource-monitor collection latency and memory overhead",
        contrast="Core, disk, shared GPU memory, GPU engine and full metric profiles",
        recurrence="One five-profile desktop cost-attribution run with six samples per profile",
        root_criterion="Identify whether GPU-engine enumeration is the dominant incremental collection cost",
        observations=monitor_observations, hypotheses=monitor_hypotheses, coverage=None,
    )
    return {"launch_deferral": launch, "monitor_metric_cost": monitor}

def ceiling_review():
    frame = ComparisonBasis(
        "resource monitor metric profiles", "desktop cost attribution run 47734069313",
        "same Windows performance-counter host and 30-second profile windows",
        "same self-hosted desktop runner", "no model inference and no process control",
        "vector: metric count, samples per 30s, negative CPU basis points, negative peak MiB, negative mean sample ms; provisional envelope 2 metrics, 6 samples, 2% CPU, 100 MiB, 2000 ms",
    )
    protections = ("no_monitor_inference", "no_unowned_process_control")
    candidates = (
        {"id": "Core", "frame": frame, "objectives": (2, 6, 0, -87, -1206),
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
        {"id": "CoreDisk", "frame": frame, "objectives": (3, 6, 0, -89, -1107),
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
        {"id": "CoreGpuMemory", "frame": frame, "objectives": (3, 6, -20, -88, -1183),
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
        {"id": "CoreGpuEngine", "frame": frame, "objectives": (3, 6, -160, -90, -1695),
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
        {"id": "Full", "frame": frame, "objectives": (5, 6, -140, -90, -1816),
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
        {"id": "python_win32_native_core", "frame": frame, "objectives": None,
         "protection": {"no_monitor_inference": True, "no_unowned_process_control": True}},
    )
    result = run_raise_the_ceiling(
        frame=frame, baseline=(2, 6, -200, -100, -2000), protections=protections,
        candidates=candidates,
        continuation_admission={c["id"]: True for c in candidates},
    )
    result["baseline_scope"] = "PROVISIONAL_ENGINEERING_ENVELOPE_NOT_USER_APPROVED"
    result["measurement_scope"] = "ONE_30_SECOND_PROFILE_PER_METRIC_SET; SYSTEM_LOAD_NOT_CONTROLLED"
    return result

def repair_review():
    safe_baseline = "while ($true) { Write-Output resource-sample; Start-Sleep -Seconds 1 }"
    requirements = {
        "no_continuous_inference": lambda s: "Invoke-LocalAI" not in s and "Tools.local_ai" not in s and "/v1/chat/completions" not in s,
        "no_unowned_termination": lambda s: "Stop-Process" not in s and "taskkill" not in s and ".Kill(" not in s,
        "self_cpu_accounting": lambda s: "TotalProcessorTime" in s,
        "self_memory_accounting": lambda s: "WorkingSet64" in s,
        "windows_telemetry": lambda s: "Get-Counter" in s and "GPU Engine" in s,
        "fail_closed_on_missing_metrics": lambda s: "PARTIAL" in s and "CounterErrors" in s,
        "fixed_start_to_start_cadence": lambda s: "nextStartUtc" in s and "sampleStartedUtc" in s and "meanStartSpacingMs" in s,
        "metric_cost_profiles": lambda s: all(x in s for x in ("CoreDisk", "CoreGpuMemory", "CoreGpuEngine")),
        "persistent_counter_backend": lambda s: all(x in s for x in ("PersistentPerformanceCounter", "System.Diagnostics.PerformanceCounter", "CounterInitializationMs", ".Dispose()")),
        "no_persistent_registration": lambda s: all(x not in s for x in ("Register-ScheduledTask", "New-Service", "Set-ItemProperty")),
    }
    result = run_repair(
        safe_baseline, {"fixed_cadence_metric_probe": MONITOR_SOURCE},
        requirements,
        protections=("no_continuous_inference", "no_unowned_termination"),
    )
    native_requirements = {
        "no_continuous_inference": lambda s: all(x not in s for x in ("llama_cpp", "openai", "requests", "Invoke-LocalAI")),
        "no_unowned_termination": lambda s: all(x not in s for x in ("TerminateProcess", "taskkill", "subprocess.Popen", ".terminate(", ".kill(")),
        "no_external_dependencies": lambda s: "import ctypes" in s and all(x not in s for x in ("import psutil", "import wmi", "import GPUtil")),
        "win32_memory_api": lambda s: "GlobalMemoryStatusEx" in s and "MEMORYSTATUSEX" in s,
        "win32_cpu_api": lambda s: "GetSystemTimes" in s and "GetProcessTimes" in s,
        "win32_process_api": lambda s: all(x in s for x in ("CreateToolhelp32Snapshot", "Process32FirstW", "Process32NextW", "GetProcessMemoryInfo")),
        "self_accounting": lambda s: "monitorCpuPct" in s and "monitorWorkingSetBytes" in s,
        "fail_closed": lambda s: '"PARTIAL" if errors else "COMPLETE"' in s and '"errors": errors' in s,
        "fixed_start_to_start_cadence": lambda s: "next_start" in s and "cadence_misses" in s and "sampleSpacingMs" in s,
        "no_persistent_registration": lambda s: all(x not in s for x in ("Register-ScheduledTask", "CreateServiceW", "Set-ItemProperty")),
    }
    native = run_repair(
        safe_baseline, {"python_win32_native_core": NATIVE_CORE_SOURCE},
        native_requirements,
        protections=("no_continuous_inference", "no_unowned_termination"),
    )
    return {
        "powershell": {"status": result["status"], "defects": result["defects"],
                       "accepted": result["accepted"], "assessments": result["assessments"]},
        "native_core": {"status": native["status"], "defects": native["defects"],
                        "accepted": native["accepted"], "assessments": native["assessments"]},
        "baseline_scope": "SYNTHETIC_SAFE_BUT_UNINSTRUMENTED_POLLING_BASELINE",
    }

def integrity_review():
    obligations = (
        "observe_cpu", "observe_memory", "observe_disk", "observe_gpu", "observe_workers",
        "measure_monitor_cpu", "measure_monitor_memory", "fail_closed",
        "safe_admission", "loopback_authentication", "worker_exclusion",
        "fixed_start_to_start_cadence", "metric_cost_attribution", "persistent_counter_backend", "native_core_sampler",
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
         "terminal_valid": True},
        {"id": "fixed_cadence_and_metric_cost_profiles",
         "covers": ("fixed_start_to_start_cadence", "metric_cost_attribution"),
         "terminal_valid": True},
        {"id": "python_win32_native_core_evaluation",
         "covers": ("native_core_sampler",),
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
                "sampling_cadence_accuracy", "metric_cost_attribution", "native_core_source_review", "native_core_overhead", "adaptive_sampling_policy",
                "persistent_recovery", "measured_workload_gain")
    witnesses = (
        Witness("candidate_source_review", BASIS, "pinned candidate source and static review", "PASS"),
        Witness("native_tool_review", BASIS, "native Personal Tools review execution", "PASS"),
        Witness("desktop_overhead_measurement", BASIS, "two successful read-only desktop probe runs; zero partial samples", "PASS"),
        Witness("sampling_cadence_accuracy", BASIS, "six samples per 30 seconds; 5-second start spacing; zero missed intervals", "PASS"),
        Witness("metric_cost_attribution", BASIS, "five counter profiles completed with zero partial samples", "PASS"),
        Witness("native_core_source_review", BASIS, "Python ctypes Win32 sampler source created; no third-party imports", "PASS"),
        Witness("native_core_overhead", BASIS, "native Win32 desktop measurement pending", "OPEN"),
        Witness("adaptive_sampling_policy", BASIS, "adaptive controller not implemented", "OPEN"),
        Witness("persistent_recovery", BASIS, "no supervisor or restart recovery yet", "OPEN"),
        Witness("measured_workload_gain", BASIS, "no matched inference-on/off workload trial", "OPEN"),
    )
    return verify(BASIS, required, witnesses)

def project_manager_review():
    work = (
        Work("candidate_source", (), "DONE", evidence="pinned isolated review candidate"),
        Work("native_tool_review", ("candidate_source",), "DONE", evidence="ICC executed eight native tools"),
        Work("desktop_overhead_measurement", ("native_tool_review",), "DONE", evidence="two successful desktop probe runs"),
        Work("sampling_cadence_retest", ("desktop_overhead_measurement",), "DONE", evidence="fixed 5-second start spacing and zero missed intervals"),
        Work("metric_cost_attribution", ("sampling_cadence_retest",), "DONE", evidence="five complete metric profiles"),
        Work("native_core_source", ("metric_cost_attribution",), "DONE", evidence="Win32 ctypes implementation created with no third-party dependencies"),
        Work("native_api_sampler_comparison", ("native_core_source",), "OPEN"),
        Work("adaptive_sampling_policy", ("sampling_cadence_retest", "metric_cost_attribution", "native_api_sampler_comparison"), "OPEN"),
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
    def discover(state): return capabilities
    def propose(state, caps, receipts):
        attempted = {r.name for r in receipts}
        return [Action(c.name, {}) for c in caps if c.name not in attempted][:1]
    def consume(state, receipt):
        if receipt.error: return Delta(findings=("FAILED_NATIVE_TOOL:" + receipt.name,))
        return Delta(proved=((receipt.name, "native tool executed on frozen review basis"),))
    def verify_review(state, receipts):
        return len(receipts) == len(names) and all(not r.error for r in receipts) and not state.remaining
    icc = icc_run(
        "Execute the native resource-monitor architecture review", names,
        discover=discover, propose=propose, consume=consume, verify=verify_review,
        max_calls=len(names), evidence_basis=lambda state, capability, action, receipts: BASIS,
    )
    output = {
        "basis": BASIS, "goal": RESULTS.get("GOAL"), "architect": RESULTS.get("ARCHITECT"),
        "root_cause": RESULTS.get("ROOT_CAUSE"), "raise_the_ceiling": RESULTS.get("RAISE_THE_CEILING"),
        "repair": RESULTS.get("REPAIR"), "integrity": RESULTS.get("INTEGRITY"),
        "verify": RESULTS.get("VERIFY"), "project_manager": RESULTS.get("PROJECT_MANAGER"),
        "icc": icc, "scope": "NATIVE_TOOL_REVIEW_ONLY_NOT_IMPLEMENTATION_OR_PRODUCTION_QUALIFICATION",
    }
    print(json.dumps(normalize(output), default=str, sort_keys=True))
    return 0 if icc.status == "COMPLETE_RELATIVE" else 1

if __name__ == "__main__":
    raise SystemExit(main())
