"""Read-only Windows core resource sampler using native Win32 APIs.

No third-party dependencies, model inference, service/task registration, process
termination, registry writes, or project-queue access. The only optional process
change is lowering this sampler's own priority.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import sys
import time
from datetime import datetime, timezone
from ctypes import wintypes
from typing import Any

TH32CS_SNAPPROCESS = 0x00000002
INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value
PROCESS_QUERY_INFORMATION = 0x0400
PROCESS_VM_READ = 0x0010
BELOW_NORMAL_PRIORITY_CLASS = 0x00004000
MAX_PATH = 260
MIB = 1024 * 1024


class FILETIME(ctypes.Structure):
    _fields_ = [("dwLowDateTime", wintypes.DWORD),
                ("dwHighDateTime", wintypes.DWORD)]


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [
        ("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
        ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
        ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
        ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
        ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
    ]


class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
        ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
        ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
        ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", wintypes.LONG),
        ("dwFlags", wintypes.DWORD), ("szExeFile", wintypes.WCHAR * MAX_PATH),
    ]


class PROCESS_MEMORY_COUNTERS_EX(ctypes.Structure):
    _fields_ = [
        ("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t),
        ("PrivateUsage", ctypes.c_size_t),
    ]


def _filetime_value(value: FILETIME) -> int:
    return (int(value.dwHighDateTime) << 32) | int(value.dwLowDateTime)


class Win32Sampler:
    def __init__(self) -> None:
        if sys.platform != "win32":
            raise OSError("This sampler requires Windows")
        self.kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        self.psapi = ctypes.WinDLL("psapi", use_last_error=True)
        self._bind_apis()
        self.process_handle = self.kernel32.GetCurrentProcess()
        self.logical_processors = max(1, os.cpu_count() or 1)
        self.last_system_times = self._system_times()
        self.last_process_times = self._process_times(self.process_handle)
        self.last_cpu_wall = time.perf_counter()

    def _bind_apis(self) -> None:
        k = self.kernel32
        k.GlobalMemoryStatusEx.argtypes = [ctypes.POINTER(MEMORYSTATUSEX)]
        k.GlobalMemoryStatusEx.restype = wintypes.BOOL
        k.GetSystemTimes.argtypes = [ctypes.POINTER(FILETIME), ctypes.POINTER(FILETIME),
                                     ctypes.POINTER(FILETIME)]
        k.GetSystemTimes.restype = wintypes.BOOL
        k.GetCurrentProcess.restype = wintypes.HANDLE
        k.GetProcessTimes.argtypes = [wintypes.HANDLE, ctypes.POINTER(FILETIME),
                                      ctypes.POINTER(FILETIME), ctypes.POINTER(FILETIME),
                                      ctypes.POINTER(FILETIME)]
        k.GetProcessTimes.restype = wintypes.BOOL
        k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        k.SetPriorityClass.restype = wintypes.BOOL
        k.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
        k.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
        k.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
        k.Process32FirstW.restype = wintypes.BOOL
        k.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
        k.Process32NextW.restype = wintypes.BOOL
        k.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
        k.OpenProcess.restype = wintypes.HANDLE
        k.CloseHandle.argtypes = [wintypes.HANDLE]
        k.CloseHandle.restype = wintypes.BOOL
        self.psapi.GetProcessMemoryInfo.argtypes = [
            wintypes.HANDLE, ctypes.POINTER(PROCESS_MEMORY_COUNTERS_EX), wintypes.DWORD
        ]
        self.psapi.GetProcessMemoryInfo.restype = wintypes.BOOL

    def _system_times(self) -> tuple[int, int, int]:
        idle, kernel, user = FILETIME(), FILETIME(), FILETIME()
        if not self.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel),
                                            ctypes.byref(user)):
            raise ctypes.WinError(ctypes.get_last_error())
        return _filetime_value(idle), _filetime_value(kernel), _filetime_value(user)

    def _process_times(self, handle: wintypes.HANDLE) -> int:
        creation, exit_time, kernel, user = FILETIME(), FILETIME(), FILETIME(), FILETIME()
        if not self.kernel32.GetProcessTimes(handle, ctypes.byref(creation),
                                             ctypes.byref(exit_time), ctypes.byref(kernel),
                                             ctypes.byref(user)):
            raise ctypes.WinError(ctypes.get_last_error())
        return _filetime_value(kernel) + _filetime_value(user)

    def _working_set(self, handle: wintypes.HANDLE) -> int | None:
        counters = PROCESS_MEMORY_COUNTERS_EX()
        counters.cb = ctypes.sizeof(counters)
        if not self.psapi.GetProcessMemoryInfo(handle, ctypes.byref(counters),
                                               ctypes.sizeof(counters)):
            return None
        return int(counters.WorkingSetSize)

    def set_below_normal(self) -> bool:
        return bool(self.kernel32.SetPriorityClass(self.process_handle,
                                                   BELOW_NORMAL_PRIORITY_CLASS))

    def _available_memory_mib(self) -> float:
        state = MEMORYSTATUSEX()
        state.dwLength = ctypes.sizeof(state)
        if not self.kernel32.GlobalMemoryStatusEx(ctypes.byref(state)):
            raise ctypes.WinError(ctypes.get_last_error())
        return state.ullAvailPhys / MIB

    def _matching_processes(self) -> dict[str, Any]:
        snapshot = self.kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
        if snapshot == INVALID_HANDLE_VALUE:
            raise ctypes.WinError(ctypes.get_last_error())
        targets = {
            "runner.worker.exe": {"count": 0, "memory": 0, "unknown": 0},
            "llama-server.exe": {"count": 0, "memory": 0, "unknown": 0},
        }
        try:
            entry = PROCESSENTRY32W()
            entry.dwSize = ctypes.sizeof(entry)
            more = self.kernel32.Process32FirstW(snapshot, ctypes.byref(entry))
            while more:
                name = entry.szExeFile.lower()
                if name in targets:
                    item = targets[name]
                    item["count"] += 1
                    handle = self.kernel32.OpenProcess(
                        PROCESS_QUERY_INFORMATION | PROCESS_VM_READ, False,
                        entry.th32ProcessID
                    )
                    if handle:
                        try:
                            working_set = self._working_set(handle)
                            if working_set is None:
                                item["unknown"] += 1
                            else:
                                item["memory"] += working_set
                        finally:
                            self.kernel32.CloseHandle(handle)
                    else:
                        item["unknown"] += 1
                more = self.kernel32.Process32NextW(snapshot, ctypes.byref(entry))
        finally:
            self.kernel32.CloseHandle(snapshot)
        for item in targets.values():
            if item["unknown"]:
                item["memory"] = None
        return targets

    def sample(self) -> dict[str, Any]:
        started = time.perf_counter()
        errors: list[str] = []
        available_mib: float | None = None
        system_cpu_pct: float | None = None
        monitor_cpu_pct: float | None = None
        monitor_working_set: int | None = None
        workers: dict[str, Any] = {"count": 0, "memory": 0, "unknown": 0}
        servers: dict[str, Any] = {"count": 0, "memory": 0, "unknown": 0}
        now_utc = datetime.now(timezone.utc).isoformat()
        try:
            available_mib = self._available_memory_mib()
        except OSError as exc:
            errors.append(f"AVAILABLE_MEMORY:{exc.winerror or type(exc).__name__}")
        try:
            current_system = self._system_times()
            idle_delta = current_system[0] - self.last_system_times[0]
            total_delta = ((current_system[1] - self.last_system_times[1]) +
                           (current_system[2] - self.last_system_times[2]))
            if total_delta > 0:
                system_cpu_pct = max(0.0, min(100.0,
                    (total_delta - idle_delta) / total_delta * 100.0))
            self.last_system_times = current_system
        except OSError as exc:
            errors.append(f"SYSTEM_CPU:{exc.winerror or type(exc).__name__}")
        try:
            process_cpu = self._process_times(self.process_handle)
            wall_now = time.perf_counter()
            elapsed = wall_now - self.last_cpu_wall
            if elapsed > 0:
                cpu_seconds = (process_cpu - self.last_process_times) / 10_000_000
                monitor_cpu_pct = max(0.0, cpu_seconds / elapsed /
                                      self.logical_processors * 100.0)
            self.last_process_times = process_cpu
            self.last_cpu_wall = wall_now
            monitor_working_set = self._working_set(self.process_handle)
            if monitor_working_set is None:
                errors.append("MONITOR_WORKING_SET_UNAVAILABLE")
        except OSError as exc:
            errors.append(f"MONITOR_PROCESS:{exc.winerror or type(exc).__name__}")
        try:
            processes = self._matching_processes()
            workers = processes["runner.worker.exe"]
            servers = processes["llama-server.exe"]
        except OSError as exc:
            errors.append(f"PROCESS_SNAPSHOT:{exc.winerror or type(exc).__name__}")
        elapsed_ms = (time.perf_counter() - started) * 1000.0
        return {
            "type": "sample",
            "backend": "Python ctypes Win32",
            "utc": now_utc,
            "sampleMs": round(elapsed_ms, 3),
            "status": "PARTIAL" if errors else "COMPLETE",
            "errors": errors,
            "availableMiB": available_mib,
            "systemCpuPct": system_cpu_pct,
            "monitorCpuPct": round(monitor_cpu_pct, 4) if monitor_cpu_pct is not None else None,
            "monitorWorkingSetBytes": monitor_working_set,
            "workerCount": workers["count"],
            "workerWorkingSetBytes": workers["memory"],
            "workerMemoryUnknownCount": workers["unknown"],
            "llamaServerCount": servers["count"],
            "llamaServerWorkingSetBytes": servers["memory"],
            "llamaServerMemoryUnknownCount": servers["unknown"],
        }


def run(duration_seconds: int, sample_seconds: int, below_normal: bool) -> int:
    sampler = Win32Sampler()
    priority_set = sampler.set_below_normal() if below_normal else False
    samples: list[dict[str, Any]] = []
    cadence_misses = 0
    next_start = time.perf_counter()
    deadline = next_start + duration_seconds
    previous_start: float | None = None
    spacings: list[float] = []
    while time.perf_counter() < deadline:
        now = time.perf_counter()
        if now < next_start:
            time.sleep(next_start - now)
        started = time.perf_counter()
        if started >= deadline:
            break
        sample = sampler.sample()
        spacing = (started - previous_start) * 1000.0 if previous_start is not None else None
        previous_start = started
        sample["sampleSpacingMs"] = round(spacing, 3) if spacing is not None else None
        if spacing is not None:
            spacings.append(spacing)
        samples.append(sample)
        print(json.dumps(sample, separators=(",", ":"), allow_nan=False), flush=True)
        next_start += sample_seconds
        after = time.perf_counter()
        if after > next_start:
            cadence_misses += 1
            while next_start < after:
                next_start += sample_seconds
    valid = [s for s in samples if s["status"] == "COMPLETE"]
    cpu = [s["monitorCpuPct"] for s in valid if s["monitorCpuPct"] is not None]
    sample_ms = [s["sampleMs"] for s in samples]
    ram = [s["availableMiB"] for s in samples if s["availableMiB"] is not None]
    workers = [s for s in samples if s["workerCount"] > 0]
    servers = [s for s in samples if s["llamaServerCount"] > 0]
    summary = {
        "type": "summary",
        "backend": "Python ctypes Win32",
        "durationSeconds": duration_seconds,
        "sampleIntervalSeconds": sample_seconds,
        "sampleCount": len(samples),
        "partialSamples": sum(s["status"] != "COMPLETE" for s in samples),
        "cadenceMisses": cadence_misses,
        "meanSampleMs": round(sum(sample_ms) / len(sample_ms), 3) if sample_ms else None,
        "maxSampleMs": round(max(sample_ms), 3) if sample_ms else None,
        "meanStartSpacingMs": round(sum(spacings) / len(spacings), 3) if spacings else None,
        "minAvailableMiB": min(ram) if ram else None,
        "monitorMeanCpuPct": round(sum(cpu) / len(cpu), 4) if cpu else None,
        "monitorPeakCpuPct": round(max(cpu), 4) if cpu else None,
        "monitorPeakWorkingSetMiB": round(max(
            (s["monitorWorkingSetBytes"] or 0) for s in samples
        ) / MIB, 3) if samples else None,
        "workerSamples": len(workers),
        "llamaServerSamples": len(servers),
        "prioritySetBelowNormal": priority_set,
        "scope": "OBSERVATION_ONLY_NO_ADMISSION_NO_PROCESS_CONTROL",
    }
    print(json.dumps(summary, separators=(",", ":"), allow_nan=False), flush=True)
    return 0 if summary["partialSamples"] == 0 and cadence_misses == 0 else 2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration-seconds", type=int, default=30)
    parser.add_argument("--sample-seconds", type=int, choices=(2, 5, 15, 30), default=5)
    parser.add_argument("--set-below-normal", action="store_true")
    args = parser.parse_args()
    if args.duration_seconds < 15 or args.duration_seconds > 600:
        parser.error("--duration-seconds must be between 15 and 600")
    return run(args.duration_seconds, args.sample_seconds, args.set_below_normal)


if __name__ == "__main__":
    raise SystemExit(main())
