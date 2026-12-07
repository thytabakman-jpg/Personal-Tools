# Requires PowerShell 7. Run from the Personal Tools checkout.
param([ValidateRange(1,60)][int]$WindowMinutes=2,
      [ValidateRange(0,120)][int]$ReuseSeconds=0)
if($ReuseSeconds -and $env:LOCAL_AI_API_KEY -cnotmatch '^[A-Za-z0-9+/=_-]{43,128}
$ErrorActionPreference='Stop'
$pointer=Join-Path $env:LOCALAPPDATA 'Programs\Local File Renamer MCP\current-installation.txt'
$exe=Join-Path (Split-Path (Get-Content $pointer -Raw).Trim()) 'engine\llama-server.exe'
$model=Join-Path $env:LOCALAPPDATA 'Local File Renamer\models\Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf'
$python=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$client=(Resolve-Path 'Tools/local_ai.py').Path
foreach($path in $exe,$model,$python){if(!(Test-Path -LiteralPath $path -PathType Leaf)){throw "Missing $path"}}
$metrics='\Memory\Available MBytes','\Processor(_Total)\% Processor Time','\PhysicalDisk(_Total)\Disk Bytes/sec','\GPU Adapter Memory(*)\Shared Usage','\GPU Engine(*)\Utilization Percentage'
function Sample($phase){
    $c=@((Get-Counter $metrics).CounterSamples)
    function Peak($suffix){
        $v=@($c | Where-Object {$_.Path.EndsWith($suffix,[StringComparison]::OrdinalIgnoreCase)})
        if(!$v.Count -or @($v | Where-Object {$_.Status -notin 0,1}).Count){throw "Counter unavailable: $suffix"}
        ($v.CookedValue | Measure-Object -Maximum).Maximum
    }
    $row=[ordered]@{utc=[datetime]::UtcNow.ToString('o');phase=$phase;availableMiB=Peak 'available mbytes';cpuPct=Peak '% processor time';diskBytesSec=Peak 'disk bytes/sec';sharedGpuBytes=Peak 'shared usage';maxGpuInstancePct=Peak 'utilization percentage';workers=@(Get-Process Runner.Worker -ErrorAction SilentlyContinue).Count}
    if($server -and !$server.HasExited){$server.Refresh();$row.serverPeakBytes=$server.PeakWorkingSet64;$row.serverCpuSec=$server.TotalProcessorTime.TotalSeconds}
    Write-Host ($row|ConvertTo-Json -Compress)
    [pscustomobject]$row
}
function Quiet($r){$r.availableMiB -ge 4096 -and $r.cpuPct -lt 50 -and $r.diskBytesSec -lt 20MB -and $r.maxGpuInstancePct -lt 25 -and !$r.workers}
$end=[datetime]::UtcNow.AddMinutes($WindowMinutes)
$quietSince=$null
do{
    $r=Sample 'admission'
    if(Quiet $r){if(!$quietSince){$quietSince=[datetime]::UtcNow};if(([datetime]::UtcNow-$quietSince).TotalSeconds -ge 60){break}}
    else{$quietSince=$null}
    Start-Sleep 5
}while([datetime]::UtcNow -lt $end)
if(!$quietSince -or ([datetime]::UtcNow-$quietSince).TotalSeconds -lt 60 -or [datetime]::UtcNow -ge $end){Write-Host 'DEFERRED';return}
function Launch($file,$arguments,$keyName){
    $info=[Diagnostics.ProcessStartInfo]::new($file)
    $info.UseShellExecute=$false
    $info.CreateNoWindow=$true
    $info.RedirectStandardOutput=($keyName -eq 'LOCAL_AI_API_KEY')
    foreach($arg in $arguments){$info.ArgumentList.Add($arg)}
    $info.Environment[$keyName]=$key
    [Diagnostics.Process]::Start($info)
}
$port=18765
$key=[Convert]::ToBase64String([Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$deadline=[datetime]::UtcNow.AddMinutes(20)
function Listeners{
    $lines=@(& netstat.exe -ano -p tcp)
    if($LASTEXITCODE -ne 0 -or !($lines -match '\bLISTENING\b')){throw 'TCP inventory unavailable'}
    foreach($line in $lines){
        if($line -match "^\s*TCP\s+(\S+):$port\s+\S+\s+LISTENING\s+(\d+)\s*$"){
            [pscustomobject]@{LocalAddress=$Matches[1];OwningProcess=[int]$Matches[2]}
        }
    }
}
if($ReuseSeconds){$key=$env:LOCAL_AI_API_KEY}
function Guard{
    if($server.HasExited -or [datetime]::UtcNow -gt $deadline){throw 'Server exited or deadline expired'}
    $r=Sample 'trial'
    if($r.availableMiB -lt 1536 -or $r.cpuPct -gt 85 -or $r.diskBytesSec -gt 80MB -or $r.maxGpuInstancePct -gt 50 -or $r.workers){throw 'Resource stop'}
}
try{
    if(Listeners){throw 'Port occupied'}
    if(!(Quiet (Sample 'prelaunch'))){Write-Host 'DEFERRED';return}
    $server=Launch $exe @('--host','127.0.0.1','--port',"$port",'--alias','desktop-qwen3b','-m',$model,'-t','1','-tb','1','-np','1','-c','2048','-ngl','0','--device','none','--no-mmproj') 'LLAMA_API_KEY'
    $server.PriorityClass='BelowNormal'
    $uri="http://127.0.0.1:$port"
    do{
        Guard
        $owned=@(Listeners)
        if($owned.Count -and ($owned.Count -ne 1 -or $owned[0].OwningProcess -ne $server.Id -or $owned[0].LocalAddress -ne '127.0.0.1')){throw 'Unexpected listener'}
        if($owned.Count){
            $health=Invoke-WebRequest "$uri/health" -NoProxy -TimeoutSec 3 -SkipHttpErrorCheck
            if($health.StatusCode -eq 200){break}
        }
        Start-Sleep 2
    }while($true)
    $unauth=Invoke-WebRequest "$uri/v1/models" -NoProxy -TimeoutSec 3 -SkipHttpErrorCheck
    if($unauth.StatusCode -ne 401){throw 'Authentication check failed'}
    foreach($mode in '--smoke-test','--benchmark'){
        $watch=[Diagnostics.Stopwatch]::StartNew()
        $job=Launch $python @($client,$mode,'--port',"$port",'--model','desktop-qwen3b','--timeout','120') 'LOCAL_AI_API_KEY'
        $resultText=$job.StandardOutput.ReadToEndAsync()
        while(!$job.WaitForExit(1500)){Guard}
        Write-Host ($resultText.GetAwaiter().GetResult())
        Write-Host "$mode exit=$($job.ExitCode) elapsedSeconds=$($watch.Elapsed.TotalSeconds)"
        if($job.ExitCode){throw 'Fixture failed'}
    }
    if($ReuseSeconds){
        Write-Host "Qualified fixtures passed. Loopback lease available for up to $ReuseSeconds seconds."
        $leaseEnd=[datetime]::UtcNow.AddSeconds($ReuseSeconds)
        while([datetime]::UtcNow -lt $leaseEnd){Guard;Start-Sleep 2}
    }
}finally{
    foreach($p in $job,$server){if($p -and !$p.HasExited){$p.Kill();$p.WaitForExit()}}
    $key=$null
    1..3|ForEach-Object {$null=Sample 'recovery';Start-Sleep 3}
}
){throw 'A shared high-entropy LOCAL_AI_API_KEY is required for a client lease'}
$ErrorActionPreference='Stop'
$pointer=Join-Path $env:LOCALAPPDATA 'Programs\Local File Renamer MCP\current-installation.txt'
$exe=Join-Path (Split-Path (Get-Content $pointer -Raw).Trim()) 'engine\llama-server.exe'
$model=Join-Path $env:LOCALAPPDATA 'Local File Renamer\models\Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf'
$python=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python313\python.exe'
$client=(Resolve-Path 'Tools/local_ai.py').Path
foreach($path in $exe,$model,$python){if(!(Test-Path -LiteralPath $path -PathType Leaf)){throw "Missing $path"}}
$metrics='\Memory\Available MBytes','\Processor(_Total)\% Processor Time','\PhysicalDisk(_Total)\Disk Bytes/sec','\GPU Adapter Memory(*)\Shared Usage','\GPU Engine(*)\Utilization Percentage'
function Sample($phase){
    $c=@((Get-Counter $metrics).CounterSamples)
    function Peak($suffix){
        $v=@($c | Where-Object {$_.Path.EndsWith($suffix,[StringComparison]::OrdinalIgnoreCase)})
        if(!$v.Count -or @($v | Where-Object {$_.Status -notin 0,1}).Count){throw "Counter unavailable: $suffix"}
        ($v.CookedValue | Measure-Object -Maximum).Maximum
    }
    $row=[ordered]@{utc=[datetime]::UtcNow.ToString('o');phase=$phase;availableMiB=Peak 'available mbytes';cpuPct=Peak '% processor time';diskBytesSec=Peak 'disk bytes/sec';sharedGpuBytes=Peak 'shared usage';maxGpuInstancePct=Peak 'utilization percentage';workers=@(Get-Process Runner.Worker -ErrorAction SilentlyContinue).Count}
    if($server -and !$server.HasExited){$server.Refresh();$row.serverPeakBytes=$server.PeakWorkingSet64;$row.serverCpuSec=$server.TotalProcessorTime.TotalSeconds}
    Write-Host ($row|ConvertTo-Json -Compress)
    [pscustomobject]$row
}
function Quiet($r){$r.availableMiB -ge 4096 -and $r.cpuPct -lt 50 -and $r.diskBytesSec -lt 20MB -and $r.maxGpuInstancePct -lt 25 -and !$r.workers}
$end=[datetime]::UtcNow.AddMinutes($WindowMinutes)
$quietSince=$null
do{
    $r=Sample 'admission'
    if(Quiet $r){if(!$quietSince){$quietSince=[datetime]::UtcNow};if(([datetime]::UtcNow-$quietSince).TotalSeconds -ge 60){break}}
    else{$quietSince=$null}
    Start-Sleep 5
}while([datetime]::UtcNow -lt $end)
if(!$quietSince -or ([datetime]::UtcNow-$quietSince).TotalSeconds -lt 60 -or [datetime]::UtcNow -ge $end){Write-Host 'DEFERRED';return}
function Launch($file,$arguments,$keyName){
    $info=[Diagnostics.ProcessStartInfo]::new($file)
    $info.UseShellExecute=$false
    $info.CreateNoWindow=$true
    foreach($arg in $arguments){$info.ArgumentList.Add($arg)}
    $info.Environment[$keyName]=$key
    [Diagnostics.Process]::Start($info)
}
$port=18765
$key=[Convert]::ToBase64String([Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$deadline=[datetime]::UtcNow.AddMinutes(20)
function Guard{
    if($server.HasExited -or [datetime]::UtcNow -gt $deadline){throw 'Server exited or deadline expired'}
    $r=Sample 'trial'
    if($r.availableMiB -lt 1536 -or $r.cpuPct -gt 85 -or $r.diskBytesSec -gt 80MB -or $r.maxGpuInstancePct -gt 50 -or $r.workers){throw 'Resource stop'}
}
try{
    if(Listeners){throw 'Port occupied'}
    if(!(Quiet (Sample 'prelaunch'))){Write-Host 'DEFERRED';return}
    $server=Launch $exe @('--host','127.0.0.1','--port',"$port",'--alias','desktop-qwen3b','-m',$model,'-t','1','-tb','1','-np','1','-c','2048','-ngl','0','--device','none','--no-mmproj') 'LLAMA_API_KEY'
    $server.PriorityClass='BelowNormal'
    $uri="http://127.0.0.1:$port"
    do{
        Guard
        $owned=@(Listeners)
        if($owned.Count -and ($owned.Count -ne 1 -or $owned[0].OwningProcess -ne $server.Id -or $owned[0].LocalAddress -ne '127.0.0.1')){throw 'Unexpected listener'}
        if($owned.Count){
            $health=Invoke-WebRequest "$uri/health" -NoProxy -TimeoutSec 3 -SkipHttpErrorCheck
            if($health.StatusCode -eq 200){break}
        }
        Start-Sleep 2
    }while($true)
    $unauth=Invoke-WebRequest "$uri/v1/models" -NoProxy -TimeoutSec 3 -SkipHttpErrorCheck
    if($unauth.StatusCode -ne 401){throw 'Authentication check failed'}
    foreach($mode in '--smoke-test','--benchmark'){
        $watch=[Diagnostics.Stopwatch]::StartNew()
        $job=Launch $python @($client,$mode,'--port',"$port",'--model','desktop-qwen3b','--timeout','120') 'LOCAL_AI_API_KEY'
        while(!$job.WaitForExit(1500)){Guard}
        Write-Host "$mode exit=$($job.ExitCode) elapsedSeconds=$($watch.Elapsed.TotalSeconds)"
        if($job.ExitCode){throw 'Fixture failed'}
    }
}finally{
    foreach($p in $job,$server){if($p -and !$p.HasExited){$p.Kill();$p.WaitForExit()}}
    $key=$null
    1..3|ForEach-Object {$null=Sample 'recovery';Start-Sleep 3}
}
