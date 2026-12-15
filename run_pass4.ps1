# run_pass4.ps1 - fourth pass after run_pass3.ps1: rebuilds every chapter that is not PASS with the rules
# fixed during the night, then places and checks again. Waits for run_all.ps1 to finish first.
# Start:  Start-Process powershell -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File run_all.ps1' -WindowStyle Minimized
# Resumable: finished stages are listed in tools/run_pass4.state and skipped on the next run.
# Pause: create the empty file tools/STOP (the chapter build stops after the running chapter).
# Log: tools/progress.log (one line per step), full console output: tools/run_pass4.out
# Nothing is pushed and nothing is deleted (replaced files are moved to _old/).
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root
$env:PYTHONIOENCODING = 'utf-8'
$state = Join-Path $root 'tools\run_pass4.state'
$out = Join-Path $root 'tools\run_pass4.out'
$log = Join-Path $root 'tools\progress.log'
if (-not (Test-Path $state)) { New-Item -ItemType File $state | Out-Null }
function Log($m) { $l = "{0}`t{1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $m; Add-Content -Path $log -Value $l -Encoding utf8; Add-Content -Path $out -Value $l -Encoding utf8 }
$stages = @(
  @{n='build';     c=@('tools\convert_all.py','build','--resume')},
  @{n='place';     c=@('tools\stages.py','place')},
  @{n='front';     c=@('tools\stages.py','front')},
  @{n='images';    c=@('tools\stages.py','images')},
  @{n='pagecheck'; c=@('tools\stages.py','pagecheck')},
  @{n='checks';    c=@('tools\stages.py','checks')},
  @{n='manifest';  c=@('tools\stages.py','manifest')},
  @{n='indexes';   c=@('tools\stages.py','indexes')},
  @{n='report';    c=@('tools\stages.py','report')},
  @{n='pushprep';  c=@('tools\stages.py','pushprep')}
)
# wait until run_pass3.ps1 has finished (never read the PDF from two processes at once: this PC has 3.4 GB RAM)
while (-not (Select-String -Path $log -Pattern 'pass3: end' -Quiet)) { Start-Sleep -Seconds 60 }
Log "pass4: start (PID $PID)"
foreach ($s in $stages) {
  $done = Get-Content $state
  if ($done -contains $s.n) { Log "pass4: skip $($s.n) (already done)"; continue }
  if (Test-Path (Join-Path $root 'tools\STOP')) { Log "pass4: STOP file found, stopping before $($s.n)"; break }
  Log "pass4: stage $($s.n) START"
  & python @($s.c) *>> $out
  $code = $LASTEXITCODE
  if ($code -eq 0) { Add-Content -Path $state -Value $s.n; Log "pass4: stage $($s.n) DONE" }
  else { Log "pass4: stage $($s.n) FAILED (exit $code) - continuing with the next stage; see tools/run_pass4.out" }
  if ($s.n -eq 'build' -and (Test-Path (Join-Path $root 'tools\STOP'))) { Log "pass4: STOP during build"; break }
}
Log "pass4: end"
