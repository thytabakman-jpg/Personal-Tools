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

BASIS = "resource-monitor-policy:source-commit-40fae490b2a43db0806b3f8314e84d13d4f80cb9"
MONITOR_PATH = ROOT / "Tools" / "Resource Monitor Evaluation v1.ps1"
MONITOR_SOURCE = MONITOR_PATH.read_text(encoding="utf-8")
NATIVE_CORE_PATH = ROOT / "Tools" / "Resource Monitor Native Core v1.py"
NATIVE_CORE_SOURCE = NATIVE_CORE_PATH.read_text(encoding="utf-8")
POLICY_PATH = ROOT / "Tools" / "Resource Monitor Policy v1.py"
POLICY_SOURCE = POLICY_PATH.read_text(encoding="utf-8")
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
    "Native Win32 sampler measured at 11.712 ms mean per 2-second sample with 18.68 MiB working set and zero partial or missed samples",
    "Persistent GPU memory, GPU engine and full telemetry profiles completed with zero partial samples or missed intervals",
    "Deterministic resource admission policy implemented with quiet-window hysteresis, cooldown and stale-data fail-closed behavior",
    "Persistent .NET CoreDisk profile measured at 41.44 ms with zero partial samples and zero cadence misses",
    "Read-only process inventory identified the largest desktop working-set groups; no model server was running",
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
                       "native_core_source_created", "native_core_overhead_measured", "persistent_counter_core_measured",
                       "persistent_gpu_counter_evaluation_completed", "deterministic_policy_implemented", "policy_tests_passed",
                       "disk_counter_cost_measured", "desktop_memory_inventory_completed"),
        witnessed=("candidate_created", "native_tool_review_executed", "desktop_probe_completed",
                   "fixed_cadence_qualified", "metric_cost_attribution_completed",
                   "native_core_source_created", "native_core_overhead_measured", "persistent_counter_core_measured",
                   "persistent_gpu_counter_evaluation_completed", "deterministic_policy_implemented", "policy_tests_passed",
                   "disk_counter_cost_measured", "desktop_memory_inventory_completed", "monitor_overhead_measured", "monitoring_uses_no_inference",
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
                    (None, None, None), "Core sampler and persistent GPU telemetry measured; runtime supervisor and productivity remain unqualified"),
        RouteReview("deterministic_resource_admission_policy", BASIS,
                    ("resource_policy",), True, True, (0, 0, 1),
                    "Pure decision policy with quiet-window hysteresis, cooldown, stale-data fail-closed behavior and unit tests"),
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
    core_observations = {
        "get_counter_core_mean_sample_ms": 1205.5,
        "persistent_dotnet_core_mean_sample_ms": 44.03,
        "persistent_dotnet_core_initialization_ms": 6137.61,
        "python_win32_core_2s_mean_sample_ms": 11.712,
        "python_win32_core_2s_max_sample_ms": 26.386,
        "python_win32_core_5s_mean_sample_ms": 40.529,
        "python_win32_core_5s_max_sample_ms": 185.403,
        "python_win32_peak_cpu_pct": 0.0982,
        "python_win32_peak_working_set_mib": 18.68,
        "python_win32_partial_samples": 0,
        "python_win32_cadence_misses": 0,
        "python_win32_2s_samples": 15,
        "python_win32_5s_samples": 6,
    }
    core_hypotheses = (
        {"id": "get_counter_path_is_high_latency", "predictions": dict(core_observations),
         "causal": True, "root": True},
        {"id": "native_core_is_not_sub_50ms", "predictions": {
            **core_observations, "python_win32_core_2s_mean_sample_ms": 500.0},
         "causal": None, "root": None},
        {"id": "native_core_memory_exceeds_32mib", "predictions": {
            **core_observations, "python_win32_peak_working_set_mib": 64.0},
         "causal": None, "root": None},
    )
    core_cost = run_root_cause(
        failure="The original PowerShell resource-monitor core sample required about 1.2 seconds",
        contrast="Equivalent CPU/RAM observation through Get-Counter, retained .NET counters and direct Win32 APIs",
        recurrence="Two PowerShell overhead runs and one native backend comparison",
        root_criterion="Identify the measured collection path responsible for the high core-sample latency",
        observations=core_observations, hypotheses=core_hypotheses, coverage=None,
    )
    gpu_observations = {
        "get_counter_gpu_memory_mean_sample_ms": 1183.16,
        "persistent_dotnet_gpu_memory_mean_sample_ms": 35.43,
        "get_counter_gpu_engine_mean_sample_ms": 1695.02,
        "persistent_dotnet_gpu_engine_mean_sample_ms": 929.93,
        "get_counter_full_mean_sample_ms": 1816.1,
        "persistent_dotnet_full_mean_sample_ms": 924.57,
        "persistent_dotnet_gpu_memory_initialization_ms": 5876.07,
        "persistent_dotnet_gpu_engine_initialization_ms": 2829.92,
        "persistent_dotnet_full_initialization_ms": 3556.82,
        "persistent_dotnet_gpu_engine_peak_cpu_pct": 2.0,
        "persistent_dotnet_full_peak_cpu_pct": 3.0,
        "persistent_dotnet_gpu_working_set_mib_max": 92.14,
        "persistent_gpu_partial_samples": 0,
        "persistent_gpu_cadence_misses": 0,
    }
    gpu_hypotheses = (
        {"id": "gpu_engine_is_the_dominant_remaining_counter_cost",
         "predictions": dict(gpu_observations), "causal": True, "root": True},
        {"id": "persistent_gpu_engine_is_under_100ms", "predictions": {
            **gpu_observations, "persistent_dotnet_gpu_engine_mean_sample_ms": 50.0},
         "causal": None, "root": None},
        {"id": "persistent_gpu_memory_is_slow", "predictions": {
            **gpu_observations, "persistent_dotnet_gpu_memory_mean_sample_ms": 900.0},
         "causal": None, "root": None},
    )
    gpu_cost = run_root_cause(
        failure="GPU Engine telemetry remains the slowest resource-monitor tier",
        contrast="Persistent GPU Adapter Memory, GPU Engine and full counter sets versus their Get-Counter baselines",
        recurrence="One desktop run with three persistent GPU profiles and six samples per profile",
        root_criterion="Identify the remaining GPU counter family that dominates per-sample collection latency",
        observations=gpu_observations, hypotheses=gpu_hypotheses, coverage=None,
    )
    disk_observations = {
        "get_counter_disk_mean_sample_ms": 1107.24,
        "persistent_dotnet_disk_mean_sample_ms": 41.44,
        "persistent_dotnet_disk_initialization_ms": 6085.36,
        "persistent_dotnet_disk_peak_working_set_mib": 91.54,
        "persistent_dotnet_disk_peak_cpu_pct": 0.0,
        "persistent_disk_partial_samples": 0,
        "persistent_disk_cadence_misses": 0,
    }
    disk_hypotheses = (
        {"id": "get_counter_disk_path_is_high_latency", "predictions": dict(disk_observations),
         "causal": True, "root": True},
        {"id": "persistent_dotnet_disk_path_exceeds_100ms", "predictions": {
            **disk_observations, "persistent_dotnet_disk_mean_sample_ms": 500.0},
         "causal": None, "root": None},
    )
    disk_cost = run_root_cause(
        failure="The original PowerShell disk counter sample required about 1.1 seconds",
        contrast="Get-Counter versus retained .NET PerformanceCounter handles for the same disk metric",
        recurrence="One complete six-sample comparison run for each backend",
        root_criterion="Identify the measured disk counter path responsible for the high per-sample latency",
        observations=disk_observations, hypotheses=disk_hypotheses, coverage=None,
    )
    memory_observations = {
        "available_ram_min_mib": 1785,
        "chrome_process_count": 26,
        "chrome_working_set_mib": 6746.4,
        "chatgpt_process_count": 31,
        "chatgpt_working_set_mib": 2695.9,
        "svchost_working_set_mib": 936.3,
        "msedge_working_set_mib": 610.1,
        "msedgewebview2_working_set_mib": 545.5,
        "codex_working_set_mib": 525.9,
        "llama_server_count": 0,
        "python_core_monitor_working_set_mib": 18.68,
        "persistent_counter_monitor_working_set_mib": 91.54,
    }
    memory_hypotheses = (
        {"id": "desktop_browser_and_chat_process_groups_are_largest_observed", 
         "predictions": dict(memory_observations), "causal": None, "root": None},
        {"id": "local_model_server_is_consuming_the_missing_ram", "predictions": {
            **memory_observations, "llama_server_count": 1}, "causal": None, "root": None},
        {"id": "resource_monitor_is_the_primary_memory_consumer", "predictions": {
            **memory_observations, "persistent_counter_monitor_working_set_mib": 2048.0},
         "causal": None, "root": None},
    )
    memory_context = run_root_cause(
        failure="Available RAM remained below the 4096 MiB model admission threshold",
        contrast="Read-only process working-set inventory against monitor and model-server memory",
        recurrence="One desktop process inventory snapshot during the persistent disk profile",
        root_criterion="Identify the largest observed process groups without treating working-set sums as exact physical RAM",
        observations=memory_observations, hypotheses=memory_hypotheses, coverage=None,
    )
    return {"launch_deferral": launch, "core_sampler_cost": core_cost, "gpu_counter_cost": gpu_cost, "disk_counter_cost": disk_cost, "desktop_memory_context": memory_context}

def ceiling_review():
    core_frame = ComparisonBasis(
        "core resource sampling backend", "desktop comparison run 47735548245",
        "same Windows x64 desktop; 30-second CPU/RAM profiles",
        "same self-hosted Desktop runner; all probes BelowNormal",
        "no model load, inference, process termination or queue mutation",
        "vector: samples per 30 seconds and integer reciprocal mean sample latency; CPU and memory are explicit safety protections",
    )
    core_protections = (
        "no_monitor_inference", "no_unowned_process_control",
        "monitor_cpu_below_0_1_pct", "working_set_below_32_mib",
        "zero_partial_samples", "zero_cadence_misses", "max_sample_below_200ms",
    )
    core_safe = {
        "no_monitor_inference": True, "no_unowned_process_control": True,
        "monitor_cpu_below_0_1_pct": True, "working_set_below_32_mib": True,
        "zero_partial_samples": True, "zero_cadence_misses": True,
        "max_sample_below_200ms": True,
    }
    core_candidates = (
        {"id": "python_win32_2s", "frame": core_frame, "objectives": (15, 85382),
         "protection": dict(core_safe)},
        {"id": "python_win32_5s", "frame": core_frame, "objectives": (6, 24673),
         "protection": dict(core_safe)},
        {"id": "persistent_dotnet_5s", "frame": core_frame, "objectives": (6, 22711),
         "protection": {**core_safe, "working_set_below_32_mib": False}},
    )
    core = run_raise_the_ceiling(
        frame=core_frame, baseline=(6, 829), protections=core_protections,
        candidates=core_candidates,
        continuation_admission={c["id"]: True for c in core_candidates},
    )
    gpu_frame = ComparisonBasis(
        "GPU telemetry sampling backend", "desktop GPU profile comparison run 47736299626",
        "same Windows x64 desktop; 30-second matching GPU metric profiles",
        "same self-hosted Desktop runner; probes BelowNormal",
        "no model load, inference, process termination or queue mutation",
        "vector: samples per 30 seconds and integer reciprocal mean sample latency; CPU, memory, initialization and telemetry completeness are protections",
    )
    gpu_protections = (
        "no_monitor_inference", "no_unowned_process_control",
        "monitor_cpu_below_3_pct", "working_set_below_100_mib",
        "initialization_below_10s", "zero_partial_samples", "zero_cadence_misses",
    )
    def gpu_candidate(name, baseline_ms, sample_ms, cpu, memory, init):
        protection = {
            "no_monitor_inference": True,
            "no_unowned_process_control": True,
            "monitor_cpu_below_3_pct": cpu < 3.0,
            "working_set_below_100_mib": memory < 100.0,
            "initialization_below_10s": init < 10000.0,
            "zero_partial_samples": True,
            "zero_cadence_misses": True,
        }
        candidate = {"id": name, "frame": gpu_frame,
                     "objectives": (6, int(1000000 / sample_ms)),
                     "protection": protection}
        return run_raise_the_ceiling(
            frame=gpu_frame, baseline=(6, int(1000000 / baseline_ms)),
            protections=gpu_protections, candidates=(candidate,),
            continuation_admission={name: True},
        )
    gpu = {
        "shared_memory": gpu_candidate("persistent_gpu_memory", 1183.16, 35.43, 0.0, 92.14, 5876.07),
        "engine": gpu_candidate("persistent_gpu_engine", 1695.02, 929.93, 2.0, 86.77, 2829.92),
        "full": gpu_candidate("persistent_full", 1816.1, 924.57, 2.2, 88.44, 3556.82),
    }
    return {
        "core": core,
        "gpu": gpu,
        "baseline_scope": "MEASURED_GET_COUNTER_BASELINES",
        "measurement_scope": "30_SECOND_WINDOWS; SYSTEM_LOAD_NOT_CONTROLLED; RECIPROCAL_LATENCY_SCORE",
        "disk": run_raise_the_ceiling(
            frame=ComparisonBasis(
                "disk telemetry sampling backend", "disk comparison runs 47734986679 and 47738197928",
                "same Windows x64 desktop; 30-second disk counter profiles",
                "same self-hosted Desktop runner; probes BelowNormal",
                "no model load, inference, process termination or queue mutation",
                "vector: samples per 30 seconds and reciprocal mean sample latency",
            ),
            baseline=(6, 903),
            protections=("no_monitor_inference", "no_unowned_process_control", "monitor_cpu_below_1_pct",
                         "working_set_below_100_mib", "initialization_below_10s",
                         "zero_partial_samples", "zero_cadence_misses"),
            candidates=({
                "id": "persistent_dotnet_disk",
                "frame": ComparisonBasis(
                    "disk telemetry sampling backend", "disk comparison runs 47734986679 and 47738197928",
                    "same Windows x64 desktop; 30-second disk counter profiles",
                    "same self-hosted Desktop runner; probes BelowNormal",
                    "no model load, inference, process termination or queue mutation",
                    "vector: samples per 30 seconds and reciprocal mean sample latency",
                ),
                "objectives": (6, 24131),
                "protection": {
                    "no_monitor_inference": True, "no_unowned_process_control": True,
                    "monitor_cpu_below_1_pct": True, "working_set_below_100_mib": True,
                    "initialization_below_10s": True, "zero_partial_samples": True,
                    "zero_cadence_misses": True,
                },
            },),
            continuation_admission={"persistent_dotnet_disk": True},
        ),
    }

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
    policy_requirements = {
        "no_continuous_inference": lambda s: all(x not in s for x in ("llama_cpp", "openai", "requests", "Invoke-LocalAI", "/v1/chat/completions")),
        "no_process_control": lambda s: all(x not in s for x in ("subprocess", "Popen", "TerminateProcess", "Stop-Process", "taskkill", ".kill(", ".Kill(")),
        "quiet_window_thresholds": lambda s: all(x in s for x in ("4096.0", "50.0", "20 * MIB", "25.0", "60.0")),
        "owned_server_stop_thresholds": lambda s: all(x in s for x in ("1536.0", "85.0", "80 * MIB", "50.0")),
        "stale_data_fails_closed": lambda s: all(x in s for x in ("STALE_", "DEFER_TELEMETRY", "OWNED_SERVER_TELEMETRY_UNSAFE")),
        "unowned_server_protected": lambda s: "OBSERVE_ONLY_UNOWNED_SERVER" in s,
        "hysteresis_and_cooldown": lambda s: all(x in s for x in ("quiet_window_seconds", "cooldown_seconds", "quiet_since", "cooldown_until")),
        "tiered_sampling_schedule": lambda s: all(x in s for x in ("SamplingSchedule(2, 5, 30, 30", "SamplingSchedule(2, 5, 15, 15")),
        "durable_state_contract": lambda s: all(x in s for x in ("to_record", "from_record", "schema_version")),
        "no_persistent_registration": lambda s: all(x not in s for x in ("Register-ScheduledTask", "CreateServiceW", "Set-ItemProperty")),
    }
    policy = run_repair(
        safe_baseline, {"deterministic_resource_admission_policy": POLICY_SOURCE},
        policy_requirements,
        protections=("no_continuous_inference", "no_process_control"),
    )
    return {
        "powershell": {"status": result["status"], "defects": result["defects"],
                       "accepted": result["accepted"], "assessments": result["assessments"]},
        "native_core": {"status": native["status"], "defects": native["defects"],
                        "accepted": native["accepted"], "assessments": native["assessments"]},
        "policy": {"status": policy["status"], "defects": policy["defects"],
                   "accepted": policy["accepted"], "assessments": policy["assessments"]},
        "baseline_scope": "SYNTHETIC_SAFE_BUT_UNINSTRUMENTED_POLLING_BASELINE",
    }

def integrity_review():
    obligations = (
        "observe_cpu", "observe_memory", "observe_disk", "observe_gpu", "observe_workers",
        "measure_monitor_cpu", "measure_monitor_memory", "fail_closed",
        "safe_admission", "loopback_authentication", "worker_exclusion",
        "fixed_start_to_start_cadence", "metric_cost_attribution", "persistent_counter_backend", "native_core_sampler", "persistent_gpu_counter_backend", "persistent_disk_counter_backend", "desktop_memory_inventory",
        "deterministic_admission_policy", "tiered_sampling_schedule",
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
         "terminal_valid": True},
        {"id": "persistent_gpu_counter_evaluation",
         "covers": ("persistent_gpu_counter_backend",),
         "terminal_valid": True},
        {"id": "deterministic_policy_unit_tests",
         "covers": ("deterministic_admission_policy", "tiered_sampling_schedule"),
         "terminal_valid": True},
        {"id": "persistent_disk_counter_evaluation",
         "covers": ("persistent_disk_counter_backend",),
         "terminal_valid": True},
        {"id": "desktop_memory_inventory_snapshot",
         "covers": ("desktop_memory_inventory",),
         "terminal_valid": True},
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
                "sampling_cadence_accuracy", "metric_cost_attribution", "native_core_source_review", "native_core_overhead", "persistent_gpu_counter_overhead", "disk_counter_overhead", "desktop_memory_inventory", "deterministic_policy_source", "policy_unit_tests", "adaptive_sampling_runtime", "adaptive_sampling_policy",
                "persistent_recovery", "measured_workload_gain")
    witnesses = (
        Witness("candidate_source_review", BASIS, "pinned candidate source and static review", "PASS"),
        Witness("native_tool_review", BASIS, "native Personal Tools review execution", "PASS"),
        Witness("desktop_overhead_measurement", BASIS, "two successful read-only desktop probe runs; zero partial samples", "PASS"),
        Witness("sampling_cadence_accuracy", BASIS, "six samples per 30 seconds; 5-second start spacing; zero missed intervals", "PASS"),
        Witness("metric_cost_attribution", BASIS, "five counter profiles completed with zero partial samples", "PASS"),
        Witness("native_core_source_review", BASIS, "Python ctypes Win32 sampler source created; no third-party imports", "PASS"),
        Witness("native_core_overhead", BASIS, "2-second and 5-second Win32 profiles: zero partial samples, zero missed intervals, 18.68 MiB peak working set, 0.0982% peak CPU", "PASS"),
        Witness("persistent_gpu_counter_overhead", BASIS, "GPU memory 35.43 ms; GPU engine 929.93 ms; full 924.57 ms; all profiles complete with zero cadence misses", "PASS"),
        Witness("disk_counter_overhead", BASIS, "persistent .NET CoreDisk 41.44 ms mean; six complete samples and zero cadence misses", "PASS"),
        Witness("desktop_memory_inventory", BASIS, "read-only process inventory captured; working-set sums treated as approximate", "PASS"),
        Witness("deterministic_policy_source", BASIS, "pure resource policy; no process-control or inference calls", "PASS"),
        Witness("policy_unit_tests", BASIS, "20 deterministic policy tests passed in the full Desktop regression suite", "PASS"),
        Witness("adaptive_sampling_policy", BASIS, "decision thresholds and tiered schedule implemented; runtime scheduling not integrated", "PASS"),
        Witness("adaptive_sampling_runtime", BASIS, "no persistent scheduler or live telemetry integration yet", "OPEN"),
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
        Work("native_api_sampler_comparison", ("native_core_source",), "DONE", evidence="Win32 core: 11.712 ms mean at 2-second cadence; zero partials or missed intervals"),
        Work("persistent_gpu_counter_evaluation", ("native_api_sampler_comparison",), "DONE", evidence="GPU memory 35 ms; GPU engine 930 ms; full 925 ms; all counters complete"),
        Work("persistent_disk_counter_evaluation", ("native_api_sampler_comparison",), "DONE", evidence="CoreDisk 41.44 ms mean; six complete samples; zero missed intervals"),
        Work("desktop_memory_headroom", (), "BLOCKED", evidence="Chrome and ChatGPT are the largest observed working-set groups; requires user-controlled app/tab decisions"),
        Work("deterministic_resource_admission_policy", ("persistent_gpu_counter_evaluation", "persistent_disk_counter_evaluation"), "DONE", evidence="20 deterministic policy tests passed; Repair accepted the policy source"),
        Work("adaptive_sampling_runtime", ("deterministic_resource_admission_policy", "persistent_disk_counter_evaluation"), "OPEN"),
        Work("persistent_supervisor", ("adaptive_sampling_runtime",), "OPEN"),
        Work("local_ai_live_admission", ("desktop_overhead_measurement", "persistent_supervisor", "desktop_memory_headroom"), "BLOCKED"),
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
