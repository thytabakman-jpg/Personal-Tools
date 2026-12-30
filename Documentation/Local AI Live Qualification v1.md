# Local AI live qualification

> **Research evidence, not a current production admission.** This records a dated desktop qualification and does not authorize model loading or a persistent service. Requalify on the current machine and code before operational use.


Desktop session of 6 December 2026, Toronto time. The gate deferred the smaller model. No model configuration has earned admission to production. The bounded qualification launcher is an isolated candidate. There is no recurring service registration.

## Installation and client

The interactive installation pointer resolved to Local File Renamer 4.15-2005864799. The installed engine returned build 12588, commit 184862801, Windows x86_64. Current 3B and 4B GGUF file sizes were 1,929,901,056 and 2,740,937,888 bytes. Prior full-file digests are in the [desktop inventory](https://github.com/thytabakman-jpg/Personal-Tools/blob/develop/local-ai/Documentation/Local%20AI%20Desktop%20Qualification%20v1.md). This run checked sizes and executed the engine version command. The actual main-branch Tools/local_ai.py used on the desktop matched Git blob 18b7c0c6e117fa8639a29badc105fb62283fe2be.

## Baseline

Thirteen Windows counter samples five seconds apart yielded 2,883 to 3,300 MiB available (mean 3,056), CPU 10.6 to 47.8% (mean 28.5%), disk 0.24 to 76.23 MiB/s and shared GPU memory 684 to 786 MiB. The first series gives the maximum process/engine GPU counter per sample. A separate series summed processes sharing each physical GPU engine before taking the busiest engine. Four runner listeners and services were present. No Runner.Worker was visible in the gate samples. At one process snapshot Chrome had 26 processes, ChatGPT 31 and Edge 14. Job-level completion rates and interactive frame timing were unavailable. Low CPU in individual samples never established RAM headroom.

## Invocation and limits

From the Personal Tools checkout in PowerShell 7:

```powershell
& '.\Tools\Quiet Window Qualification v1.ps1' -WindowMinutes 15
```

The test used two-minute admission windows. Each invocation expires on its own and permits at most one model load. The proposed starting settings require 60 continuous seconds of at least 4,096 MiB RAM, CPU below 50%, disk below 20 MiB/s, GPU below 25%, and zero visible runner workers. The absolute trial deadline is 20 minutes. The full engine command, CLI arguments, stop thresholds and cleanup are in the [launcher](../Tools/Quiet%20Window%20Qualification%20v1.ps1). The child receives a temporary credential via its environment. A launcher and fixture subprocess share one load. Optional reuse is bounded to 120 seconds and requires a caller-provisioned high-entropy key in LOCAL_AI_API_KEY. The feature is for a trusted client of the existing bounded provider. A long-lived broker, account-to-account secret provisioning, crash recovery after abrupt supervisor termination, and authentication from NETWORK SERVICE are unqualified. Reinvocation performs admission again.

PowerShell parsing, actual listener ownership on an ephemeral loopback port, child environment and stdout capture, the 4,096/4,095 MiB boundary, and worker exclusion passed. WMI inventory and Get-NetTCPConnection returned access denied. The launcher uses the verified netstat path. No Windows permission changes were needed.

## Fixture and productivity evidence

The actual smoke and benchmark CLIs were exercised against a confirmed empty port as a negative control. All six requests returned OPEN with LOCAL_PROVIDER_UNAVAILABLE. Both commands exited 1. The benchmark credited zero fixtures. Model behaviour, explicit abstention, citations, latency, throughput, server peak memory, incremental GPU/CPU use, recovery and existing job throughput under inference remain unmeasured.

CPU-only 3B goes first. The 4B and GPU comparisons remain deferred. Before any production decision, compare matched windows on equivalent independently verified work units with inference off, CPU-only on, and off again. Record completion and verification receipts, elapsed time, retries, working set, shared GPU memory, disk and desktop responsiveness. Only compare partial offload if the installed backend supports it and CPU qualification passes. A faster model response alone does not establish an improvement. The project ledger, deterministic workers and escalation controller were not modified.

## Baseline commands

```powershell
Get-Counter '\Memory\Available MBytes','\Processor(_Total)\% Processor Time','\PhysicalDisk(_Total)\Disk Bytes/sec','\GPU Adapter Memory(*)\Shared Usage','\GPU Engine(*)\Utilization Percentage' -SampleInterval 5 -MaxSamples 13
Get-Counter '\GPU Engine(*)\Utilization Percentage' -SampleInterval 3 -MaxSamples 5
Get-Process | Group-Object ProcessName
$target=(Get-Content "$env:LOCALAPPDATA\Programs\Local File Renamer MCP\current-installation.txt" -Raw).Trim()
& (Join-Path (Split-Path $target) 'engine\llama-server.exe') --version
Get-ChildItem "$env:LOCALAPPDATA\Local File Renamer\models" -Filter 'Qwen*.gguf'
git hash-object Tools/local_ai.py
```

## Baseline readings

```csv
"Time","Metric","Max"
"20:31:14","% processor time","10.561329791587282"
"20:31:14","available mbytes","3106"
"20:31:14","disk bytes/sec","255881.7057242018"
"20:31:14","shared usage","722321408"
"20:31:14","utilization percentage","4.4490007369985385"
"20:31:19","% processor time","16.125922158813477"
"20:31:19","available mbytes","3158"
"20:31:19","disk bytes/sec","578809.0382096438"
"20:31:19","shared usage","732868608"
"20:31:19","utilization percentage","5.204086878111219"
"20:31:24","% processor time","30.61075920016435"
"20:31:24","available mbytes","3299"
"20:31:24","disk bytes/sec","818404.1218063935"
"20:31:24","shared usage","750661632"
"20:31:24","utilization percentage","6.59621164596989"
"20:31:29","% processor time","18.739896383439003"
"20:31:29","available mbytes","3300"
"20:31:29","disk bytes/sec","503894.4942278124"
"20:31:29","shared usage","735244288"
"20:31:29","utilization percentage","1.4528307957731188"
"20:31:34","% processor time","28.537745309927576"
"20:31:34","available mbytes","3287"
"20:31:34","disk bytes/sec","1007740.6487371062"
"20:31:34","shared usage","733843456"
"20:31:34","utilization percentage","3.9995485015316863"
"20:31:39","% processor time","37.421880090309756"
"20:31:39","available mbytes","2931"
"20:31:39","disk bytes/sec","11189951.71614003"
"20:31:39","shared usage","824008704"
"20:31:39","utilization percentage","7.671951849512578"
"20:31:44","% processor time","35.425014171880335"
"20:31:44","available mbytes","2940"
"20:31:44","disk bytes/sec","4089556.2668517265"
"20:31:44","shared usage","732614656"
"20:31:44","utilization percentage","9.56200827269154"
"20:31:49","% processor time","37.68986205249645"
"20:31:49","available mbytes","3011"
"20:31:49","disk bytes/sec","2714442.3832156304"
"20:31:49","shared usage","721817600"
"20:31:49","utilization percentage","3.5631559823757026"
"20:31:54","% processor time","33.34442166721669"
"20:31:54","available mbytes","2974"
"20:31:54","disk bytes/sec","6183056.134543373"
"20:31:54","shared usage","726765568"
"20:31:54","utilization percentage","2.9741295427487944"
"20:31:59","% processor time","25.90260441062767"
"20:31:59","available mbytes","3002"
"20:31:59","disk bytes/sec","2505225.7826638715"
"20:31:59","shared usage","738525184"
"20:31:59","utilization percentage","3.5482415651331185"
"20:32:04","% processor time","29.00354937697721"
"20:32:04","available mbytes","2888"
"20:32:04","disk bytes/sec","3650802.644854748"
"20:32:04","shared usage","716910592"
"20:32:04","utilization percentage","2.0471521513896875"
"20:32:09","% processor time","47.837770386078084"
"20:32:09","available mbytes","2883"
"20:32:09","disk bytes/sec","79933556.98908821"
"20:32:09","shared usage","733024256"
"20:32:09","utilization percentage","3.2158081662136606"
"20:32:14","% processor time","19.503218789207487"
"20:32:14","available mbytes","2955"
"20:32:14","disk bytes/sec","1386145.3018351765"
"20:32:14","shared usage","723271680"
"20:32:14","utilization percentage","1.4895054220612678"
```

## Separate GPU readings

```csv
"UTC","BusiestPhysicalEnginePct"
"2026-12-07T01:35:28.1356162Z","4.839972489137716"
"2026-12-07T01:35:31.2501950Z","4.027767735399728"
"2026-12-07T01:35:34.3060512Z","3.6694200466631903"
"2026-12-07T01:35:37.3338595Z","5.60648770267259"
"2026-12-07T01:35:40.3603743Z","31.985999209387643"
```

## Verification commands

```powershell
$ErrorActionPreference='Stop'
$errors=$null;$tokens=$null;$ast=[System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path 'Quiet Window Qualification v1.ps1'),[ref]$tokens,[ref]$errors)
foreach($fn in $ast.FindAll({param($node) $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $node.Name -in 'Listeners','Launch','Quiet'},$true)){. ([scriptblock]::Create($fn.Extent.Text))}
$l=[Net.Sockets.TcpListener]::new([Net.IPAddress]::Loopback,0);$l.Start()
try{$port=$l.LocalEndpoint.Port;$owner=@(Listeners);if($owner.Count -ne 1 -or $owner[0].OwningProcess -ne $PID -or $owner[0].LocalAddress -ne '127.0.0.1'){throw 'Listener owner mismatch'}}finally{$l.Stop()}
$key='temporary-test-value'
$p=Launch "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" @('-c','import os;print(bool(os.environ.get("LOCAL_AI_API_KEY")))') 'LOCAL_AI_API_KEY'
$output=$p.StandardOutput.ReadToEnd();$p.WaitForExit();if($p.ExitCode -ne 0 -or $output.Trim() -ne 'True'){throw 'Child environment or stdout failed'}
$row=@{availableMiB=4096;cpuPct=10;diskBytesSec=0;busiestGpuEnginePct=1;workers=0};if(!(Quiet $row)){throw 'Admission boundary failed'}
$row.availableMiB=4095;if(Quiet $row){throw 'RAM gate failed'}
$row.availableMiB=5000;$row.workers=1;if(Quiet $row){throw 'Worker gate failed'}
'PASS: loopback listener ownership, child environment and output, memory boundary, worker exclusion'
```

## Final two-minute admission trial

18 observations. Available RAM ranged from 1,545 to 2,702 MiB. The launcher exited 0 with DEFERRED. Busiest physical GPU engine ranged from 3.7 to 36.9%.

```text
{"utc":"2026-12-07T01:35:39.6018775Z","phase":"admission","availableMiB":2668.0,"cpuPct":20.64342724093717,"diskBytesSec":642560.3921956824,"sharedGpuBytes":746090496.0,"busiestGpuEnginePct":26.926265230887648,"workers":0}
{"utc":"2026-12-07T01:35:46.2812227Z","phase":"admission","availableMiB":2638.0,"cpuPct":11.782653492322147,"diskBytesSec":302972.20347989706,"sharedGpuBytes":628273152.0,"busiestGpuEnginePct":18.05769277021797,"workers":0}
{"utc":"2026-12-07T01:35:52.9914268Z","phase":"admission","availableMiB":2657.0,"cpuPct":15.81642696030492,"diskBytesSec":52030.125645991706,"sharedGpuBytes":641093632.0,"busiestGpuEnginePct":3.744071676353443,"workers":0}
{"utc":"2026-12-07T01:35:59.7313723Z","phase":"admission","availableMiB":2557.0,"cpuPct":23.74589037586533,"diskBytesSec":2421328.3403088725,"sharedGpuBytes":647892992.0,"busiestGpuEnginePct":28.998773667383585,"workers":0}
{"utc":"2026-12-07T01:36:07.0138403Z","phase":"admission","availableMiB":2442.0,"cpuPct":66.22955844472258,"diskBytesSec":2494153.786995862,"sharedGpuBytes":719003648.0,"busiestGpuEnginePct":32.87550074977866,"workers":0}
{"utc":"2026-12-07T01:36:13.6928809Z","phase":"admission","availableMiB":2285.0,"cpuPct":31.521236079498482,"diskBytesSec":5372998.521401761,"sharedGpuBytes":676687872.0,"busiestGpuEnginePct":34.25030293339475,"workers":0}
{"utc":"2026-12-07T01:36:20.5334727Z","phase":"admission","availableMiB":2250.0,"cpuPct":79.5861705019655,"diskBytesSec":16584977.459504895,"sharedGpuBytes":717058048.0,"busiestGpuEnginePct":25.533190864467457,"workers":0}
{"utc":"2026-12-07T01:36:27.3430007Z","phase":"admission","availableMiB":2272.0,"cpuPct":46.73974041046892,"diskBytesSec":877297.9117605808,"sharedGpuBytes":741576704.0,"busiestGpuEnginePct":32.57736046132471,"workers":0}
{"utc":"2026-12-07T01:36:33.9719840Z","phase":"admission","availableMiB":2247.0,"cpuPct":26.799878482522743,"diskBytesSec":29513339.93907306,"sharedGpuBytes":653852672.0,"busiestGpuEnginePct":30.684241481782895,"workers":0}
{"utc":"2026-12-07T01:36:40.5813651Z","phase":"admission","availableMiB":2326.0,"cpuPct":55.950049132467036,"diskBytesSec":265497.35221167246,"sharedGpuBytes":678662144.0,"busiestGpuEnginePct":32.42946308933909,"workers":0}
{"utc":"2026-12-07T01:36:47.1212400Z","phase":"admission","availableMiB":2395.0,"cpuPct":8.792222791434678,"diskBytesSec":65075.48681004007,"sharedGpuBytes":655081472.0,"busiestGpuEnginePct":17.07450031787689,"workers":0}
{"utc":"2026-12-07T01:36:53.5304730Z","phase":"admission","availableMiB":2605.0,"cpuPct":13.824924550028229,"diskBytesSec":20170.863365152018,"sharedGpuBytes":646561792.0,"busiestGpuEnginePct":22.722240566727965,"workers":0}
{"utc":"2026-12-07T01:37:00.1119955Z","phase":"admission","availableMiB":2702.0,"cpuPct":19.565487471907495,"diskBytesSec":2351840.901543214,"sharedGpuBytes":663986176.0,"busiestGpuEnginePct":36.9248637585285,"workers":0}
{"utc":"2026-12-07T01:37:06.5702927Z","phase":"admission","availableMiB":2654.0,"cpuPct":60.66560104802128,"diskBytesSec":3594130.9848670363,"sharedGpuBytes":679649280.0,"busiestGpuEnginePct":28.228686017733537,"workers":0}
{"utc":"2026-12-07T01:37:13.1261149Z","phase":"admission","availableMiB":2159.0,"cpuPct":44.279076136732776,"diskBytesSec":5469176.585465727,"sharedGpuBytes":690343936.0,"busiestGpuEnginePct":6.286204824786102,"workers":0}
{"utc":"2026-12-07T01:37:19.7002458Z","phase":"admission","availableMiB":1747.0,"cpuPct":38.05667280772149,"diskBytesSec":172828.22526074172,"sharedGpuBytes":681730048.0,"busiestGpuEnginePct":12.920528736232587,"workers":0}
{"utc":"2026-12-07T01:37:26.2802928Z","phase":"admission","availableMiB":1545.0,"cpuPct":20.112277400849756,"diskBytesSec":209343.80733827731,"sharedGpuBytes":655937536.0,"busiestGpuEnginePct":9.260031249858399,"workers":0}
{"utc":"2026-12-07T01:37:32.8189235Z","phase":"admission","availableMiB":1734.0,"cpuPct":21.58009502794922,"diskBytesSec":374808.24344352714,"sharedGpuBytes":658886656.0,"busiestGpuEnginePct":14.356147246274022,"workers":0}
DEFERRED
```

## Provider-unavailable negative control

```powershell
$python=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
foreach($mode in '--smoke-test','--benchmark'){ & $python Tools/local_ai.py $mode --port 18765 --model desktop-qwen3b --timeout 1 }
```

```text
{"smoke_passed": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "e825ff1c448934d91c044202324769e92b97656e5c1b4e660aa4965ffa1e96c2", "requested_model": "desktop-qwen3b", "request_sha256": "85228b42f6626dbb052e7e97cae803c489a7dba202e088a9b400836ba10d5112", "elapsed_seconds": 1.0146688998211175}}
--smoke-test exit=1
{"scope": "SYNTHETIC_FIXTURES_ONLY", "correct": 0, "total": 5, "rows": [{"case": "lineage", "expected": "OPEN", "decision": null, "correct": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "df086d6938b2ce52045cb3343c058c8731498abf6537ff02fe23f95ffa1d67e1", "requested_model": "desktop-qwen3b", "request_sha256": "5fd86b6c860717ffd1b0d7541c01d04e8fbcd6c0de5e4bcf0da69b47a510c029", "elapsed_seconds": 1.0113755001220852}}, {"case": "search", "expected": "a", "decision": null, "correct": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "21d178103ba22317fa5a1acb1aa6f5882e93f180a8b5bd291dbe492c28c503d9", "requested_model": "desktop-qwen3b", "request_sha256": "40c27e5580932e886ed0dfa738b06edac90a5073ebffab4f33f8c387f7ad783f", "elapsed_seconds": 1.0113204999361187}}, {"case": "repair", "expected": "a", "decision": null, "correct": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "51971951a83376fdb35e0aa3dca9136a612be5064956b4a90090852964914ec3", "requested_model": "desktop-qwen3b", "request_sha256": "98cb31a1d1206a827bd85ee8d963016081206999ffb36c44f975719fd1be4462", "elapsed_seconds": 1.0045732001308352}}, {"case": "goal", "expected": "a", "decision": null, "correct": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "ef36b727b057951ed3d0bfcab6aa4c952b0dbbc3fad2e1db9867dd37982344a2", "requested_model": "desktop-qwen3b", "request_sha256": "e671b7b31e29f3944945a80852f13c07cc7454928a3aa6c32f0acf10b8893111", "elapsed_seconds": 1.0095043000765145}}, {"case": "insufficient", "expected": "OPEN", "decision": null, "correct": false, "result": {"status": "OPEN", "reason": "LOCAL_PROVIDER_UNAVAILABLE", "basis_sha256": "db33e70e1f748b2e11621b7ff165f95060311253f4a7bd5c95a5559ceba17b9f", "requested_model": "desktop-qwen3b", "request_sha256": "d7cd195617ca4cb756be7da0bd9e0e87dcfbbdeabd90348e03e3f2a4dbbefee7", "elapsed_seconds": 1.0079415999352932}}]}
--benchmark exit=1
```
