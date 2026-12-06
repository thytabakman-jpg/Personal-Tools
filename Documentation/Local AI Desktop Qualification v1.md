# Local AI desktop qualification

## Windows desktop, 6 December 2026

Live qualification remains open. The ICC Desktop [previous run](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47710062984) passed 256 regression tests and reported zero engines, two unknown inventory locations and 1,491,853,312 available bytes. Its inventory used service environment paths and profile enumeration. The receipt counted inaccessible locations without naming them.

The desktop runner services use NETWORK SERVICE. The current installation pointer is `%LOCALAPPDATA%\Programs\Local File Renamer MCP\current-installation.txt` under the interactive user's profile. Its target is Local File Renamer 4.15-2005864799. The sibling `engine\llama-server.exe` ran independently with --version and --help. Build 12588, commit 184862801, Windows x86_64, Clang 22.1.8. Launcher size 10,240 bytes, SHA-256 562D3C2769274C73CBD1056A0DA26703E25BBDE2702EC4FA75B85A437EC4FB43. Keep the DLLs beside it. 23 installed Renamer directories contained a launcher.

## Model inventory

Directory under the interactive account: `%LOCALAPPDATA%\Local File Renamer\models`. All four headers identify GGUF v3. SHA-256 values came from complete file reads.

| File | Bytes | SHA-256 |
|---|---:|---|
| Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf | 1929901056 | D02FE9B69AD8CADBBD228E387667AF66612C44BED29FFC8EB1E7CAF9AC486C12 |
| Qwen3.5-4B-Q4_K_M.gguf | 2740937888 | 00FE7986FF5F6B463E62455821146049DB6F9313603938A70800D1FB69EF11A4 |
| mmproj-Qwen2.5-VL-3B-Instruct-Q8_0.gguf | 844757728 | 980C9B2F78C04E6CFF93D277ADA09E768394F112D75DB3B4E9DEA8A69F9FB904 |
| mmproj-F16.gguf | 672423616 | CD88EDCF8D031894960BB0C9C5B9B7E1FEA6EBEE02B9F7CE925A00D12891F864 |

The Renamer log records a previous CPU load of the 3B model and its named projector using two threads. The projector files are auxiliary. Desktop inspection ran as CodexSandboxOffline. The engine ACL and models directory ACL grant the interactive user full control and the sandbox group read access. Neither lists NETWORK SERVICE. Direct runner reads and the identities of the earlier two unknown locations remain unverified. No ACL changes are needed for an authenticated client connecting to a user-hosted server.

## Reproduce the pending live test

Two desktop samples showed 1,156 and 1,022 MiB available, with CPU at 100% and 59%. Four runner services and a worker were present. Defer loading until a quiet interval. For the smaller model, use 4 GiB available as an initial conservative launch threshold, one thread, one slot, 2,048 context tokens, CPU only and text only. Monitor available memory and the server's working set during the test. Stop this qualification server if available memory approaches 1 GiB or foreground jobs experience contention. These thresholds are operating choices pending measurement.

In PowerShell under the interactive account, prepare an unused port and an ephemeral credential in a dedicated session. From the develop/local-ai checkout:

```powershell
$exe = Join-Path (Split-Path (Get-Content "$env:LOCALAPPDATA\Programs\Local File Renamer MCP\current-installation.txt" -Raw).Trim()) 'engine\llama-server.exe'
$model = "$env:LOCALAPPDATA\Local File Renamer\models\Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf"
if ((Get-Counter '\Memory\Available MBytes').CounterSamples.CookedValue -lt 4096) { throw 'Defer until 4 GiB is available' }
$key = New-Object byte[] 32
$rng = [Security.Cryptography.RandomNumberGenerator]::Create()
try { $rng.GetBytes($key) } finally { $rng.Dispose() }
$env:LLAMA_API_KEY = $env:LOCAL_AI_API_KEY = [Convert]::ToBase64String($key)
$server = Start-Process -FilePath $exe -ArgumentList "--host 127.0.0.1 --port 18765 --alias desktop-qwen3b -m `"$model`" -t 1 -np 1 -c 2048 -ngl 0" -WindowStyle Hidden -PassThru
```

Confirm the server process still owns the loopback listener, wait for /health readiness, and confirm an unauthenticated /v1/models request returns HTTP 401 before submitting fixtures. Run the following in that session once ready. A runner client needs the same temporary LOCAL_AI_API_KEY via an approved secret channel. Do not print or commit the credential.

```powershell
try {
    python Tools/local_ai.py --smoke-test --port 18765 --model desktop-qwen3b
    python Tools/local_ai.py --benchmark --port 18765 --model desktop-qwen3b
    $server.Refresh()
    $server.PeakWorkingSet64
} finally {
    if (!$server.HasExited) { $server.Kill() }
    Remove-Item Env:LOCAL_AI_API_KEY, Env:LLAMA_API_KEY
}
```

Retain the JSON for both commands, exit codes and peak working set. Check explicit OPEN on lineage and insufficient evidence, three correct positive decisions with their required citations, per-case latency and any INVALID_PROVIDER_RESPONSE. Current smoke result, benchmark accuracy, abstentions, malformed responses, inference latency and peak working set are all unmeasured. Repeat the authenticated client check under the Desktop runner before recording runner qualification.
