# Resource Monitor Evaluation v1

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
