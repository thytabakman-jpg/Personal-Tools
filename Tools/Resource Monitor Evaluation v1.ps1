# Read-only resource-monitor overhead probe.
# Observation only: no scheduling, service launch, model load, process termination,
# registry modification, credentials, persistent state, or project queue mutation.
[CmdletBinding()]
param(
    [ValidateRange(15,600)][int]$DurationSeconds=60,
    [ValidateSet('2','5','15','30')][int]$SampleSeconds=15,
    [ValidateSet('Core','CoreDisk','CoreGpuMemory','CoreGpuEngine','Full')][string]$MetricProfile='Full',
    [switch]$SetBelowNormal
)
$ErrorActionPreference='Stop'
$script:CoreMetrics=@(
    '\Memory\Available MBytes',
    '\Processor(_Total)\% Processor Time'
)
$script:Metrics=@($script:CoreMetrics)
switch($MetricProfile){
    'CoreDisk'{$script:Metrics+= '\PhysicalDisk(_Total)\Disk Bytes/sec'}
    'CoreGpuMemory'{$script:Metrics+= '\GPU Adapter Memory(*)\Shared Usage'}
    'CoreGpuEngine'{$script:Metrics+= '\GPU Engine(*)\Utilization Percentage'}
    'Full'{
        $script:Metrics+= '\PhysicalDisk(_Total)\Disk Bytes/sec'
        $script:Metrics+= '\GPU Adapter Memory(*)\Shared Usage'
        $script:Metrics+= '\GPU Engine(*)\Utilization Percentage'
    }
}
$script:Rows=[Collections.Generic.List[object]]::new()
$script:LogicalProcessors=[Math]::Max(1,[Environment]::ProcessorCount)
$script:LastCpuSeconds=$null
$script:LastSampleUtc=$null
$script:LastStartUtc=$null
$script:CadenceMisses=0
$script:CounterErrors=[Collections.Generic.List[string]]::new()
$script:PeakWorkingSetBytes=0
$script:SelfPid=$PID
if($SetBelowNormal){try{(Get-Process -Id $PID).PriorityClass='BelowNormal'}catch{}}
function Read-MaxCounter($Samples,$Suffix){
    $matchingCounters=@($Samples|Where-Object{$_.Path.EndsWith($Suffix,[StringComparison]::OrdinalIgnoreCase)})
    if(!$matchingCounters.Count){throw "MISSING_COUNTER:$Suffix"}
    $bad=@($matchingCounters|Where-Object{$_.Status -notin 0,1})
    if($bad.Count){throw "INVALID_COUNTER_STATUS:$Suffix"}
    return [double](($matchingCounters.CookedValue|Measure-Object -Maximum).Maximum)
}
function Sample-ResourceState($SampleStartedUtc){
    $watch=[Diagnostics.Stopwatch]::StartNew()
    $script:CounterErrors=[Collections.Generic.List[string]]::new()
    $samples=@()
    try{$samples=@((Get-Counter -Counter $script:Metrics).CounterSamples)}
    catch{$script:CounterErrors.Add("GET_COUNTER:"+$_.Exception.GetType().Name)}
    $available=$null;$cpu=$null;$disk=$null;$sharedMax=$null;$sharedSum=$null;$gpuPeak=$null
    foreach($item in @(
        @{Name='availableMiB';Suffix='available mbytes'},
        @{Name='systemCpuPct';Suffix='% processor time'}
    )){
        try{
            $value=Read-MaxCounter $samples $item.Suffix
            if($item.Name -eq 'availableMiB'){$available=$value}else{$cpu=$value}
        }catch{$script:CounterErrors.Add($_.Exception.Message)}
    }
    if($MetricProfile -in @('CoreDisk','Full')){
        try{$disk=Read-MaxCounter $samples 'disk bytes/sec'}
        catch{$script:CounterErrors.Add($_.Exception.Message)}
    }
    if($MetricProfile -in @('CoreGpuMemory','Full')){
        try{$sharedMax=Read-MaxCounter $samples 'shared usage'}
        catch{$script:CounterErrors.Add($_.Exception.Message)}
        $sharedRows=@($samples|Where-Object{$_.Path.EndsWith('shared usage',[StringComparison]::OrdinalIgnoreCase)})
        $badShared=@($sharedRows|Where-Object{$_.Status -notin 0,1})
        if($sharedRows.Count -and $badShared.Count -eq 0){
            $sharedSum=[double](($sharedRows.CookedValue|Measure-Object -Sum).Sum)
        }
    }
    if($MetricProfile -in @('CoreGpuEngine','Full')){
        $gpuRows=@($samples|Where-Object{$_.Path.EndsWith('utilization percentage',[StringComparison]::OrdinalIgnoreCase)})
        if(!$gpuRows.Count){$script:CounterErrors.Add('MISSING_COUNTER:utilization percentage')}
        else{
            $badGpu=@($gpuRows|Where-Object{$_.Status -notin 0,1})
            if($badGpu.Count){$script:CounterErrors.Add('INVALID_COUNTER_STATUS:utilization percentage')}
            else{
                $engineTotals=@($gpuRows|Group-Object{$_.InstanceName -replace '^pid_\d+_',''}|ForEach-Object{[double](($_.Group.CookedValue|Measure-Object -Sum).Sum)})
                if($engineTotals.Count){$gpuPeak=[double](($engineTotals|Measure-Object -Maximum).Maximum)}
            }
        }
    }
    $own=Get-Process -Id $script:SelfPid
    $completedUtc=[DateTime]::UtcNow
    $monitorCpuPct=$null
    if($null -ne $script:LastCpuSeconds -and $null -ne $script:LastSampleUtc){
        $elapsed=($completedUtc-$script:LastSampleUtc).TotalSeconds
        if($elapsed -gt 0){$monitorCpuPct=[Math]::Max(0,(($own.TotalProcessorTime.TotalSeconds-$script:LastCpuSeconds)/$elapsed/$script:LogicalProcessors)*100)}
    }
    $spacingMs=$null
    if($null -ne $script:LastStartUtc){$spacingMs=($SampleStartedUtc-$script:LastStartUtc).TotalMilliseconds}
    $script:LastStartUtc=$SampleStartedUtc
    $script:LastCpuSeconds=$own.TotalProcessorTime.TotalSeconds
    $script:LastSampleUtc=$completedUtc
    $script:PeakWorkingSetBytes=[Math]::Max($script:PeakWorkingSetBytes,[long]$own.WorkingSet64)
    $workers=@(Get-Process -Name 'Runner.Worker' -ErrorAction SilentlyContinue)
    $servers=@(Get-Process -Name 'llama-server' -ErrorAction SilentlyContinue)
    $workerMemory=if($workers.Count){[long](($workers|Measure-Object WorkingSet64 -Sum).Sum)}else{0}
    $serverMemory=if($servers.Count){[long](($servers|Measure-Object WorkingSet64 -Sum).Sum)}else{0}
    $watch.Stop()
    $row=[ordered]@{
        type='sample';metricProfile=$MetricProfile;sampleIntervalTargetSeconds=$SampleSeconds
        sampleStartedUtc=$SampleStartedUtc.ToString('o');sampleCompletedUtc=$completedUtc.ToString('o')
        sampleSpacingMs=if($null -ne $spacingMs){[Math]::Round($spacingMs,2)}else{$null}
        sampleMs=[Math]::Round($watch.Elapsed.TotalMilliseconds,2)
        status=if($script:CounterErrors.Count){'PARTIAL'}else{'COMPLETE'}
        counterErrors=@($script:CounterErrors)
        availableMiB=$available;systemCpuPct=$cpu;diskBytesSec=$disk
        sharedGpuBytesMax=$sharedMax;sharedGpuBytesSum=$sharedSum;busiestGpuEnginePct=$gpuPeak
        workerCount=$workers.Count;workerWorkingSetBytes=$workerMemory
        llamaServerCount=$servers.Count;llamaServerWorkingSetBytes=$serverMemory
        monitorPid=$script:SelfPid;monitorCpuPct=$monitorCpuPct
        monitorWorkingSetBytes=[long]$own.WorkingSet64
        monitorPeakWorkingSetBytes=$script:PeakWorkingSetBytes
    }
    $obj=[pscustomobject]$row
    $script:Rows.Add($obj)
    Write-Output ($row|ConvertTo-Json -Compress -Depth 5)
}
$deadline=[DateTime]::UtcNow.AddSeconds($DurationSeconds)
$nextStartUtc=[DateTime]::UtcNow
while([DateTime]::UtcNow -lt $deadline){
    $now=[DateTime]::UtcNow
    if($now -lt $nextStartUtc){
        $waitMs=[int][Math]::Max(0,($nextStartUtc-$now).TotalMilliseconds)
        if($waitMs -gt 0){Start-Sleep -Milliseconds $waitMs}
    }
    $sampleStart=[DateTime]::UtcNow
    if($sampleStart -ge $deadline){break}
    Sample-ResourceState -SampleStartedUtc $sampleStart
    $nextStartUtc=$nextStartUtc.AddSeconds($SampleSeconds)
    $after=[DateTime]::UtcNow
    if($after -gt $nextStartUtc){
        $script:CadenceMisses++
        while($nextStartUtc -lt $after){$nextStartUtc=$nextStartUtc.AddSeconds($SampleSeconds)}
    }
}
$validCpu=@($script:Rows|Where-Object{$null -ne $_.monitorCpuPct})
$validSampleMs=@($script:Rows|Where-Object{$null -ne $_.sampleMs})
$validSpacing=@($script:Rows|Where-Object{$null -ne $_.sampleSpacingMs})
$ram=@($script:Rows|Where-Object{$null -ne $_.availableMiB}|ForEach-Object{$_.availableMiB})
$systemCpu=@($script:Rows|Where-Object{$null -ne $_.systemCpuPct}|ForEach-Object{$_.systemCpuPct})
$gpu=@($script:Rows|Where-Object{$null -ne $_.busiestGpuEnginePct}|ForEach-Object{$_.busiestGpuEnginePct})
$meanCpu=if($validCpu.Count){[Math]::Round((($validCpu.monitorCpuPct|Measure-Object -Average).Average),4)}else{$null}
$peakCpu=if($validCpu.Count){[Math]::Round((($validCpu.monitorCpuPct|Measure-Object -Maximum).Maximum),4)}else{$null}
$meanMs=if($validSampleMs.Count){[Math]::Round((($validSampleMs.sampleMs|Measure-Object -Average).Average),2)}else{$null}
$meanSpacing=if($validSpacing.Count){[Math]::Round((($validSpacing.sampleSpacingMs|Measure-Object -Average).Average),2)}else{$null}
$minSpacing=if($validSpacing.Count){[Math]::Round((($validSpacing.sampleSpacingMs|Measure-Object -Minimum).Minimum),2)}else{$null}
$maxSpacing=if($validSpacing.Count){[Math]::Round((($validSpacing.sampleSpacingMs|Measure-Object -Maximum).Maximum),2)}else{$null}
$summary=[ordered]@{
    type='summary';metricProfile=$MetricProfile;targetIntervalSeconds=$SampleSeconds
    durationSeconds=$DurationSeconds;sampleCount=$script:Rows.Count;cadenceMisses=$script:CadenceMisses
    partialSamples=@($script:Rows|Where-Object{$_.status -ne 'COMPLETE'}).Count
    monitorMeanCpuPct=$meanCpu;monitorPeakCpuPct=$peakCpu
    monitorPeakWorkingSetMiB=[Math]::Round($script:PeakWorkingSetBytes/1MB,2)
    meanSampleMs=$meanMs;meanStartSpacingMs=$meanSpacing
    minStartSpacingMs=$minSpacing;maxStartSpacingMs=$maxSpacing
    minAvailableMiB=if($ram.Count){($ram|Measure-Object -Minimum).Minimum}else{$null}
    meanSystemCpuPct=if($systemCpu.Count){[Math]::Round((($systemCpu|Measure-Object -Average).Average),2)}else{$null}
    peakSystemCpuPct=if($systemCpu.Count){[Math]::Round((($systemCpu|Measure-Object -Maximum).Maximum),2)}else{$null}
    peakGpuEnginePct=if($gpu.Count){[Math]::Round((($gpu|Measure-Object -Maximum).Maximum),2)}else{$null}
    workerSamples=@($script:Rows|Where-Object{$_.workerCount -gt 0}).Count
    llamaServerSamples=@($script:Rows|Where-Object{$_.llamaServerCount -gt 0}).Count
    scope='OBSERVATION_ONLY_NO_ADMISSION_NO_PROCESS_CONTROL'
}
Write-Output ($summary|ConvertTo-Json -Compress -Depth 5)
