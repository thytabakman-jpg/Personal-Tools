# Resource Monitor Evaluation v1

> **Experimental evaluation, not an approved production controller.** Refresh desktop measurements and current source before making admission or scheduling decisions. Preserve this file while the evaluation remains unresolved.


**Status:** Isolated measurement candidate; not approved for production.

**Document goal:** Measure the overhead and telemetry reliability of a lightweight, self-accounting Windows resource monitor before designing a persistent adaptive controller.

**Document role:** Read-only experimental probe and native-tool review fixture.

## 1. Governing goal

Increase independently verified completed work across existing desktop projects by observing resource conditions and admitting optional workloads only when existing work and desktop responsiveness remain protected.

The monitor must not use continuous AI inference to monitor AI. Deterministic operating-system telemetry makes resource decisions; Local AI remains an on-demand workload.

## 2. Current evidence

The 6 December 2026 desktop qualification verified installed llama.cpp build 12588 and the Qwen 3B/4B model files. The 3B model was not loaded. Available RAM remained below the 4,096 MiB admission threshold. The current quiet-window launcher is a bounded one-shot gate. It does not register a recurring monitor, preserve a history, adapt its sampling interval, or supervise a persistent controller.

## 3. Candidate probe

The PowerShell evaluation script is observation-only and uses built-in Windows PowerShell 5.1-compatible features; it requires no PowerShell 7 installation. It samples Windows performance counters for available RAM, system CPU, disk throughput, shared GPU memory and GPU engine utilization. It also records the probe process's own CPU time and working set, Runner.Worker process count/memory, and llama-server process count/memory.

Two initial desktop runs compared nominal 5-, 15- and 30-second settings over 60-second windows. The PowerShell process used approximately 90–136 MiB, normalized mean CPU of 0–1.67% and 1.6–2.3 seconds per collection, with zero partial samples. System load varied between windows, so no causal impact on existing jobs was established. The first probe slept after collection, meaning its nominal interval was not a true start-to-start cadence; the candidate now corrects that contract and reports actual spacing and missed intervals. It also separates Core, CoreDisk, CoreGpuMemory, CoreGpuEngine and Full metric profiles for cost attribution. The process can be run at BelowNormal priority. Counter failures are recorded as PARTIAL, never converted to zero. No inference, service launch, task registration, process termination, registry modification, credentials or persistent state are used.

## 4. What this probe does not establish

It is not the persistent resource monitor. It does not make admission decisions, start or stop inference, manage child processes, schedule retries, persist state, recover after restart, or certify workload productivity. It is intended to measure the cost and reliability of the proposed telemetry path first.

## 5. Native tool review

The Python review script runs the actual Personal Tools GOAL, Architect, Root Cause, Raise the Ceiling, Repair, Integrity, Verify, Project Manager and ICC implementations on the candidate and current evidence. Tool outcomes remain relative to their declared inputs. ICC completion means the scoped review operations executed, not that the monitor architecture is complete.

## 6. Desktop evaluation

On the existing self-hosted Windows Desktop runner, with process priority reduced, run the candidate at 30-, 15- and 5-second sampling intervals for 60 seconds each. Capture sample duration, monitor CPU percentage, monitor working set, system CPU, RAM, disk, GPU and worker presence. This job itself is a Runner.Worker and will be counted; this is a measurement run, not a live inference admission test.

Run the full existing Personal Tools test suite. Parse the PowerShell AST before execution. Do not load any model or alter existing jobs.


## 6A. Measured metric-profile attribution

The corrected probe was run on the Desktop runner at a true five-second start-to-start cadence, six samples per 30-second profile. All five profiles had zero partial samples and zero cadence misses.

| Profile | Metrics | Mean collection | Mean CPU | Peak working set |
|---|---:|---:|---:|---:|
| Core | 2 | 1,205.50 ms | 0.0% | 86.23 MiB |
| CoreDisk | 3 | 1,107.24 ms | 0.0% | 88.36 MiB |
| CoreGpuMemory | 3 | 1,183.16 ms | 0.2% | 87.19 MiB |
| CoreGpuEngine | 3 | 1,695.02 ms | 1.6% | 89.91 MiB |
| Full | 5 | 1,816.10 ms | 1.4% | 90.18 MiB |

All profiles achieved approximately 5,000 ms start spacing. The GPU Engine profile added about 490 ms per collection compared with Core and showed higher monitor CPU use. Disk and shared GPU-memory collection added little in this run. Full collection took about 610 ms longer than Core.

These are sequential 30-second windows on an active desktop, not a controlled causal experiment. System CPU, GPU and available RAM changed between profiles. The per-process monitor measurements are useful; system-wide changes cannot be attributed to the probe. No llama-server process was present and no model was loaded.

## 6B. Architectural implication

The provisional direction is a tiered monitor: cheap core telemetry at a moderate cadence, GPU-engine enumeration less frequently or when inference is active, and no AI inference for resource monitoring. The PowerShell process itself retains roughly 86–90 MiB, so a native Python/Win32 sampler is the next comparison candidate. The provisional Raise the Ceiling envelope is explicitly an engineering test threshold, not a user-approved production limit.

## 6C. Native tool adjudication and next implementation

The native tool pass used the measured profile vectors in Raise the Ceiling. Against the explicitly provisional engineering envelope (2 metrics, six samples per 30 seconds, mean CPU at or below 2%, peak working set at or below 100 MiB, and mean collection at or below 2,000 ms), the Pareto frontier was Core, CoreDisk, CoreGpuMemory and Full. CoreGpuEngine was dominated by CoreGpuMemory on the supplied vector. The envelope is a test frame, not a user-approved production policy.

GOAL recovered the governing outcome. Its progress remains OPEN because adaptive policy qualification and demonstrated workload gain are incomplete; existing-job performance preservation is also unverified. Architect resolved the proposed ownership declarations but left route admissibility OPEN. Root Cause retained the RAM deferral and GPU-engine cost explanations as hypotheses rather than causal findings. Repair accepted the corrected fixed-cadence/profile candidate within its declared checks. Integrity and Verify remain OPEN for persistent control, recovery and productivity evidence. Project Manager identifies a native Python/Win32 sampler comparison as the next ready task.

## 6D. Next candidate

Build a dependency-free Python/Win32 core sampler using GlobalMemoryStatusEx, GetSystemTimes and current-process APIs. Compare it with the PowerShell Core profile for working set, CPU, sample latency and start-to-start cadence. Keep GPU-engine enumeration on a slower or on-demand path unless a separate native PDH adapter demonstrates a lower cost. Do not install a persistent supervisor or integrate production from these measurements alone.

## 7. Decision gates

- Prefer the slowest sampling cadence that provides timely enough resource-state detection.
- Retain self-accounting and explicit partial/unknown telemetry.
- Do not infer zero GPU load or zero resource usage from missing counters.
- Do not register a scheduled task or long-running service until the measured probe cost and telemetry reliability pass.
- Do not let the monitor own queue state, verify work, or run model-generated commands.
- A future controller must use hysteresis, bounded retries, a durable audit record, explicit ownership of any launched child, and safe shutdown/recovery.
- Productivity improvement requires matched inference-off/on/off work windows with independent completion receipts; faster inference alone is not a gain.

## 8. Naming and placement

This review branch keeps the experiment isolated. Production integration requires a separate reviewed change with complete tests, documentation and rollback.


## 9. Native sampler comparison

A second candidate, Tools/Resource Monitor Native Core v1.py, uses only Python standard-library ctypes and Win32 APIs for available RAM, system CPU, its own process CPU/working set, and Runner.Worker / llama-server process counts and memory. It does not use WMI, psutil, subprocesses, model inference, persistent registration, or process termination. The probe is compared at two- and five-second start-to-start intervals.

The PowerShell probe also exposes a persistent .NET PerformanceCounter backend. Its core profile is measured once at a five-second interval to test whether retaining counter handles avoids the cost of rebuilding Get-Counter queries.

## 10. Evaluation boundary

The native core sampler is not yet the complete resource monitor: it does not collect disk throughput or GPU engine utilization. Those metrics remain candidates for slower-tier sampling. The test compares collection overhead and reliability, not inference performance or project throughput. A successful probe does not authorize a persistent supervisor or production integration.


## 11. Native core measurements

The Desktop comparison run completed 290 regression tests with zero failures. The Python Win32 core sampler completed 30-second runs at two- and five-second start-to-start intervals with zero partial samples and zero missed intervals. At two seconds it averaged 11.712 ms per sample, peaked at 26.386 ms, used 18.672 MiB peak working set, and averaged 0.0521% CPU (0.0982% peak). At five seconds it averaged 40.529 ms per sample, peaked at 185.403 ms, used 18.68 MiB peak working set, and averaged 0.0128% CPU.

The persistent .NET PerformanceCounter core profile averaged 44.03 ms per sample and used 92.23 MiB peak working set, but required 6.138 seconds to initialise. The original Get-Counter core profile averaged 1,205.5 ms per sample. These are observed profile measurements, not a controlled system-wide productivity experiment.

## 12. Remaining GPU tier

The next evaluation measures persistent .NET GPU Adapter Memory and GPU Engine counter handles separately and together. The intended architecture is a low-overhead native CPU/RAM/process fast path plus slower GPU telemetry, subject to complete counters, bounded startup cost, and verified recovery. No model inference is admitted by this experiment.


## 13. Persistent GPU counter measurements

The persistent .NET PerformanceCounter backend completed three 30-second GPU profiles at five-second start-to-start cadence, each with six complete samples and zero cadence misses. GPU Adapter Memory averaged 35.43 ms per sample (5.876-second initialization; 92.14 MiB peak working set). GPU Engine averaged 929.93 ms (2.830-second initialization; 86.77 MiB peak working set; 2% peak CPU). The full disk + GPU memory + GPU engine profile averaged 924.57 ms (3.557-second initialization; 88.44 MiB peak working set; 3% peak CPU).

GPU Engine collection is the remaining expensive telemetry tier. GPU memory counters are comparatively inexpensive. A sensible provisional schedule is native CPU/RAM/process sampling every two seconds, GPU memory less frequently, and GPU Engine no more frequently than every 30 seconds. This is a candidate schedule, not a production setting; adaptive sampling, stale-data expiry, persistent state and restart recovery remain unqualified.


## 14. Deterministic admission policy

Tools/Resource Monitor Policy v1.py now expresses the existing quiet-window and live-guard thresholds as a pure decision function. Admission requires fresh CPU/RAM, disk, worker and GPU Engine telemetry and 60 continuous seconds meeting the existing thresholds: at least 4096 MiB available RAM, CPU below 50%, disk below 20 MiB/s, GPU Engine below 25%, and no competing Runner.Worker process. Missing or stale data fails closed.

For an explicitly owned model server, the policy returns STOP_REQUIRED if RAM falls below 1536 MiB, CPU exceeds 85%, disk exceeds 80 MiB/s, GPU Engine exceeds 50%, a competing worker appears, or required telemetry becomes unsafe. An unowned server is observed but never stopped. A confirmed owned stop starts a 120-second cooldown before another admission window can begin.

The provisional sampling schedule uses the measured two-second Python/Win32 core path, five-second disk sampling, 30-second GPU memory and GPU Engine sampling while idle, and 15-second GPU tiers while an owned server is active. The policy only returns decisions and schedules; it does not launch, stop, or register processes. Runtime scheduling, durable persistence, recovery and child ownership remain separate qualification gates.


## 15. Disk telemetry and desktop memory inventory

The persistent .NET CoreDisk profile completed six samples at five-second cadence with zero partial samples and zero missed intervals. Mean sample time was 41.44 ms, initialisation was 6.085 seconds, peak working set was 91.54 MiB, and measured monitor CPU was 0%.

A separate read-only process inventory found the largest process groups by summed working set: Chrome, 26 processes, 6,746.4 MiB; ChatGPT, 31 processes, 2,695.9 MiB; svchost, 90 processes, 936.3 MiB; msedge, 14 processes, 610.1 MiB; msedgewebview2, 13 processes, 545.5 MiB; and codex, two processes, 525.9 MiB. Available RAM reached 1,785 MiB during the disk profile, and no llama-server was present. Process working-set sums are approximate and may count shared pages more than once; they are useful for identifying large process groups, not an exact physical-memory ledger.

The monitor is not the source of the memory pressure: its Python core probe used about 18.7 MiB and its persistent counter process about 92 MiB. Chrome and ChatGPT are the two largest observed process groups. The existing 4,096 MiB model admission threshold remains unmet, so no model was loaded.
