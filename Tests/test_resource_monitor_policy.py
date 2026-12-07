import importlib.util
from pathlib import Path
import sys
import unittest

POLICY_PATH = Path(__file__).resolve().parents[1] / "Tools" / "Resource Monitor Policy v1.py"
SPEC = importlib.util.spec_from_file_location("resource_monitor_policy_v1", POLICY_PATH)
POLICY = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = POLICY
SPEC.loader.exec_module(POLICY)


def snapshot(now, ram=5000, cpu=20, disk=1_000_000, gpu=10, workers=0):
    return {
        "core": {
            "sampled_at": now,
            "available_mib": ram,
            "cpu_pct": cpu,
            "worker_count": workers,
        },
        "disk": {"sampled_at": now, "bytes_per_sec": disk},
        "gpu_engine": {"sampled_at": now, "busy_pct": gpu},
    }


class TestResourceMonitorPolicy(unittest.TestCase):
    def test_quiet_window_requires_sixty_continuous_seconds(self):
        state = POLICY.PolicyState()
        decision, state = POLICY.evaluate(snapshot(0), state, 0)
        self.assertEqual(decision.status, "WAIT_QUIET_WINDOW")
        decision, state = POLICY.evaluate(snapshot(30), state, 30)
        self.assertEqual(decision.status, "WAIT_QUIET_WINDOW")
        self.assertEqual(decision.quiet_seconds, 30)
        decision, state = POLICY.evaluate(snapshot(60), state, 60)
        self.assertEqual(decision.status, "ELIGIBLE_FOR_ADMISSION")
        self.assertEqual(decision.quiet_seconds, 60)

    def test_resource_failure_resets_quiet_timer(self):
        decision, state = POLICY.evaluate(snapshot(0), POLICY.PolicyState(), 0)
        decision, state = POLICY.evaluate(snapshot(30, cpu=50), state, 30)
        self.assertEqual(decision.status, "DEFER_RESOURCE")
        self.assertIsNone(state.quiet_since)
        decision, state = POLICY.evaluate(snapshot(31), state, 31)
        self.assertEqual(decision.status, "WAIT_QUIET_WINDOW")
        decision, state = POLICY.evaluate(snapshot(91), state, 91)
        self.assertEqual(decision.status, "ELIGIBLE_FOR_ADMISSION")

    def test_missing_snapshot_fails_closed(self):
        decision, state = POLICY.evaluate(None, POLICY.PolicyState(), 10)
        self.assertEqual(decision.status, "DEFER_TELEMETRY")
        self.assertIn("INVALID_SNAPSHOT", decision.reasons)
        self.assertIsNone(state.quiet_since)

    def test_stale_core_metric_fails_closed(self):
        data = snapshot(0)
        decision, state = POLICY.evaluate(data, POLICY.PolicyState(), 6)
        self.assertEqual(decision.status, "DEFER_TELEMETRY")
        self.assertIn("STALE_AVAILABLE_RAM", decision.reasons)

    def test_stale_disk_metric_fails_closed(self):
        data = snapshot(0)
        data["disk"]["sampled_at"] = 0
        decision, _ = POLICY.evaluate(data, POLICY.PolicyState(), 16)
        self.assertEqual(decision.status, "DEFER_TELEMETRY")
        self.assertIn("STALE_DISK_ACTIVITY", decision.reasons)

    def test_stale_gpu_metric_fails_closed(self):
        data = snapshot(0)
        decision, _ = POLICY.evaluate(data, POLICY.PolicyState(), 46)
        self.assertEqual(decision.status, "DEFER_TELEMETRY")
        self.assertIn("STALE_GPU_ENGINE", decision.reasons)

    def test_competing_worker_blocks_admission(self):
        decision, state = POLICY.evaluate(snapshot(1, workers=1), POLICY.PolicyState(), 1)
        self.assertEqual(decision.status, "DEFER_RESOURCE")
        self.assertIn("COMPETING_WORKER_PRESENT", decision.reasons)
        self.assertIsNone(state.quiet_since)

    def test_owned_server_continues_when_guard_is_safe(self):
        decision, _ = POLICY.evaluate(
            snapshot(10), POLICY.PolicyState(), 10,
            server_running=True, server_owned=True,
        )
        self.assertEqual(decision.status, "CONTINUE_OWNED_SERVER")

    def test_owned_server_requires_stop_below_ram_floor(self):
        decision, _ = POLICY.evaluate(
            snapshot(10, ram=1535), POLICY.PolicyState(), 10,
            server_running=True, server_owned=True,
        )
        self.assertEqual(decision.status, "STOP_REQUIRED")
        self.assertIn("RAM_BELOW_STOP_FLOOR", decision.reasons)

    def test_owned_server_stops_when_guard_telemetry_is_stale(self):
        decision, _ = POLICY.evaluate(
            snapshot(0), POLICY.PolicyState(), 30,
            server_running=True, server_owned=True,
        )
        self.assertEqual(decision.status, "STOP_REQUIRED")
        self.assertIn("OWNED_SERVER_TELEMETRY_UNSAFE", decision.reasons)

    def test_unowned_server_is_observed_never_stopped(self):
        decision, _ = POLICY.evaluate(
            snapshot(10, ram=500), POLICY.PolicyState(), 10,
            server_running=True, server_owned=False,
        )
        self.assertEqual(decision.status, "OBSERVE_ONLY_UNOWNED_SERVER")
        self.assertIn("UNOWNED_SERVER_PRESENT", decision.reasons)

    def test_post_stop_cooldown_prevents_immediate_readmission(self):
        state = POLICY.record_owned_server_stopped(POLICY.PolicyState(), 100)
        decision, state = POLICY.evaluate(snapshot(150), state, 150)
        self.assertEqual(decision.status, "COOLDOWN")
        decision, state = POLICY.evaluate(snapshot(220), state, 220)
        self.assertEqual(decision.status, "WAIT_QUIET_WINDOW")

    def test_monotonic_clock_regression_resets_quiet_window(self):
        decision, state = POLICY.evaluate(snapshot(20), POLICY.PolicyState(), 20)
        decision, state = POLICY.evaluate(snapshot(19), state, 19)
        self.assertEqual(decision.status, "DEFER_CLOCK_REGRESSION")
        self.assertIsNone(state.quiet_since)

    def test_policy_state_round_trip(self):
        state = POLICY.PolicyState(quiet_since=10, cooldown_until=200, last_evaluated_at=20)
        restored = POLICY.PolicyState.from_record(state.to_record())
        self.assertEqual(restored, state)

    def test_admission_thresholds_are_strict(self):
        data = snapshot(0, ram=4096, cpu=50, disk=20 * POLICY.MIB, gpu=25)
        decision, _ = POLICY.evaluate(data, POLICY.PolicyState(), 0)
        self.assertEqual(decision.status, "DEFER_RESOURCE")
        self.assertEqual(len(decision.reasons), 3)

    def test_stop_thresholds_are_strict(self):
        data = snapshot(0, ram=1536, cpu=85, disk=80 * POLICY.MIB, gpu=50)
        decision, _ = POLICY.evaluate(
            data, POLICY.PolicyState(), 0,
            server_running=True, server_owned=True,
        )
        self.assertEqual(decision.status, "CONTINUE_OWNED_SERVER")

    def test_sampling_schedule_uses_measured_fast_and_slow_tiers(self):
        normal = POLICY.choose_sampling_schedule(snapshot(0))
        self.assertEqual((normal.core_seconds, normal.disk_seconds,
                          normal.gpu_memory_seconds, normal.gpu_engine_seconds),
                         (2, 5, 30, 30))
        near = POLICY.choose_sampling_schedule(snapshot(0, ram=4300))
        self.assertEqual(near.mode, "NEAR_THRESHOLD")
        self.assertEqual(near.gpu_memory_seconds, 15)
        active = POLICY.choose_sampling_schedule(snapshot(0), server_running=True)
        self.assertEqual(active.mode, "ACTIVE_GUARD")
        self.assertEqual(active.gpu_engine_seconds, 15)

    def test_owned_flag_without_running_server_is_invalid(self):
        with self.assertRaises(ValueError):
            POLICY.evaluate(snapshot(1), POLICY.PolicyState(), 1, server_owned=True)

    def test_invalid_boolean_worker_count_fails_closed(self):
        data = snapshot(1)
        data["core"]["worker_count"] = False
        decision, _ = POLICY.evaluate(data, POLICY.PolicyState(), 1)
        self.assertEqual(decision.status, "DEFER_TELEMETRY")

    def test_stop_receipt_rejects_time_regression(self):
        state = POLICY.PolicyState(last_evaluated_at=20)
        with self.assertRaises(ValueError):
            POLICY.record_owned_server_stopped(state, 19)


if __name__ == "__main__":
    unittest.main()
