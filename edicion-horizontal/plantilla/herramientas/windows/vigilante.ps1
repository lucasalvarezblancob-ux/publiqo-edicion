# Vigilante del analisis de referencias (Windows). Lo lanza cada 5 min la tarea programada "EdicionHorizontal-Vigilante"
# (instalar_vigilante.ps1). Solo toca NUESTROS procesos: los python/node/bash de la carpeta de edicion y lo que lancen
# (ffmpeg, ffprobe, yt-dlp). Cualquier otro proceso: solo se apunta en el log, nunca se cierra.
#   1) Apunta la RAM libre.
#   2) Recorta la memoria de trabajo (EmptyWorkingSet) de nuestros procesos: libera RAM sin cerrar nada.
#   3) Si una cola lleva > $MinColgado min sin latido (refs\<tipo>\_analisis\latido.json) o la RAM libre baja de
#      $RamMin %, mata el proceso de NUESTROS mas pesado y deja relanzar.flag: la siguiente "cola_refs.py avanzar" repite ese paso.
#   4) RELANZA SOLO: si una cola (refs\<tipo>\_analisis\cola.json) esta parada (se cayo, la mato este vigilante o se paro
#      por falta de RAM) y le queda trabajo, lanza "cola_refs.py avanzar --tipo <tipo>" en segundo plano en cuanto la RAM
#      libre es >= $RamCola %. Asi la cola no se queda parada nunca. (Lo que no puede relanzar es a Claude: ver la ficha y
#      marcar "hecho" lo hace la sesion de Claude, con su propio cron.)
#   5) Cuando TODOS los videos de una cola estan hechos o saltados, lanza "cola_refs.py limpiar": borra todos los videos.
#   6) Procesos "No responde" que no son nuestros: solo aviso en el log.
param(
  [Parameter(Mandatory = $true)][string]$Carpeta,     # carpeta de edicion (la que tiene personal\LEEME.md)
  [int]$RamMin = 15, [int]$MinColgado = 10, [int]$RamCola = 25
)
$ErrorActionPreference = "SilentlyContinue"
$An = Join-Path $Carpeta "refs\dinamicos\_analisis"; New-Item -ItemType Directory -Force -Path $An | Out-Null
$Log = Join-Path $An "vigilante.log"
function Apunta($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m" | Add-Content -Path $Log -Encoding utf8 }

Add-Type -Namespace Vig -Name Mem -MemberDefinition '[DllImport("psapi.dll")] public static extern bool EmptyWorkingSet(IntPtr h);'
$os = Get-CimInstance Win32_OperatingSystem
$libre = [math]::Round($os.FreePhysicalMemory * 100 / $os.TotalVisibleMemorySize, 1)

# "Nuestros" = los python/node/bash cuya linea de comandos o ejecutable esta en ESTA carpeta de edicion (en sus tres
# formas: C:\..., C:/... y /c/... de Git Bash) y todos sus descendientes (ffmpeg, ffprobe, yt-dlp que lanzan).
# Un ffmpeg o un python de otra carpeta o del sistema NO cuenta.
$carpetaN = (Resolve-Path $Carpeta).Path.ToLower().TrimEnd('\')
$formas = @($carpetaN, $carpetaN.Replace('\', '/'), ('/' + $carpetaN.Substring(0, 1) + $carpetaN.Substring(2).Replace('\', '/')))
$todos = Get-CimInstance Win32_Process
$raices = $todos | Where-Object {
  $n = $_.Name.ToLower(); $cl = "$($_.CommandLine)".ToLower(); $ex = "$($_.ExecutablePath)".ToLower()
  ($n -in @("python.exe", "pythonw.exe", "node.exe", "bash.exe", "sh.exe")) -and (@($formas | Where-Object { $cl.Contains($_) -or $ex.Contains($_) }).Count -gt 0)
}
$ids = New-Object System.Collections.Generic.HashSet[int]
foreach ($r in $raices) { [void]$ids.Add([int]$r.ProcessId) }
do {
  $antes = $ids.Count
  foreach ($p in $todos) { if ($ids.Contains([int]$p.ParentProcessId)) { [void]$ids.Add([int]$p.ProcessId) } }
} while ($ids.Count -gt $antes)
$nuestros = $todos | Where-Object { $ids.Contains([int]$_.ProcessId) }
$recortados = 0
foreach ($p in $nuestros) {
  $h = (Get-Process -Id $p.ProcessId).Handle
  if ($h) { if ([Vig.Mem]::EmptyWorkingSet($h)) { $recortados++ } }
}
$os2 = Get-CimInstance Win32_OperatingSystem
$libre2 = [math]::Round($os2.FreePhysicalMemory * 100 / $os2.TotalVisibleMemorySize, 1)

# latido de cada cola (refs\<tipo>\_analisis)
$colgado = $false; $paso = ""; $colas = @()
foreach ($d in (Get-ChildItem -Directory (Join-Path $Carpeta "refs"))) {
  $a = Join-Path $d.FullName "_analisis"
  if (-not (Test-Path (Join-Path $a "cola.json"))) { continue }
  $c = [pscustomobject]@{ Tipo = $d.Name; An = $a; Viva = $false }
  $lat = Join-Path $a "latido.json"
  if (Test-Path $lat) {
    $j = Get-Content $lat -Raw | ConvertFrom-Json
    if ($j.pid -and $j.paso -ne "parado") {
      $edad = ((Get-Date) - [datetime]$j.hora).TotalMinutes
      $vivo = Get-Process -Id $j.pid
      if (-not $vivo) { Apunta "La cola $($d.Name) (pid $($j.pid), $($j.paso) $($j.video)) ya no existe: la relanzo"; New-Item -Force -Path (Join-Path $a "relanzar.flag") | Out-Null }
      else {
        $c.Viva = $true; $paso += "[$($d.Name)] $($j.paso) $($j.video) "
        if ($edad -gt $MinColgado) { $colgado = $true; Apunta "Cola $($d.Name) sin latido desde hace $([math]::Round($edad)) min ($($j.paso) $($j.video))" }
      }
    }
  }
  $colas += $c
}

if (($colgado -or $libre2 -lt $RamMin) -and $nuestros) {
  # el mas pesado de los nuestros que no sea la propia cola (la cola es la que relanza)
  $vic = $nuestros | Where-Object { "$($_.CommandLine)" -notmatch "cola_refs.py" } | Sort-Object WorkingSetSize -Descending | Select-Object -First 1
  if ($vic) {
    Stop-Process -Id $vic.ProcessId -Force
    foreach ($c in $colas) { New-Item -Force -Path (Join-Path $c.An "relanzar.flag") | Out-Null }
    Apunta "MATADO $($vic.Name) pid $($vic.ProcessId) ($([math]::Round($vic.WorkingSetSize/1MB)) MB) - motivo: $(if ($colgado) {'colgado'} else {"RAM libre $libre2 %"}). Se repetira el paso."
  }
}

# relanzar las colas paradas con trabajo pendiente, y limpiar las que han terminado
$Py = Join-Path $Carpeta "herramientas\.venv\Scripts\python.exe"
foreach ($c in $colas) {
  if ($c.Viva) { continue }
  # (en PowerShell 5.1 ConvertFrom-Json devuelve el array como UN objeto: se asigna primero y luego se envuelve)
  $crudo = Get-Content (Join-Path $c.An "cola.json") -Raw -Encoding utf8 | ConvertFrom-Json
  $cola = @($crudo)
  if ($cola.Count -eq 0) { continue }
  # trabajo = algo a medias, o pendientes y sitio para bajar otro (los "listo" esperan a que Claude los vea)
  # max abiertos: el ultimo --max-abiertos con que se lanzo la cola (ajustes_cola.json); si no, 2
  $max = 2; $aj = Join-Path $c.An "ajustes_cola.json"
  if (Test-Path $aj) { $m = (Get-Content $aj -Raw | ConvertFrom-Json).max_abiertos; if ($m) { $max = [int]$m } }
  $enCurso = @($cola | Where-Object { $_.estado -in @("bajado", "precalculado", "listo") })
  $trabajo = @($cola | Where-Object { $_.estado -in @("bajado", "precalculado") -or ($_.estado -eq "pendiente" -and $_.intentos -lt 3 -and $enCurso.Count -lt $max) })
  $errores = @($cola | Where-Object { $_.estado -eq "error" })
  $abiertos = @($cola | Where-Object { $_.estado -notin @("hecho", "saltado") })
  $sinLimpiar = @($cola | Where-Object { -not $_.limpio })
  foreach ($e in $errores) { Apunta "AVISO cola $($c.Tipo): $($e.id) en error ($($e.error)). Lo arregla Claude y 'reintentar'." }
  $out = Join-Path $c.An "cola_auto.log"; $err = Join-Path $c.An "cola_auto.err.log"
  if ($trabajo.Count -gt 0) {
    if ($libre2 -lt $RamCola) { Apunta "Cola $($c.Tipo) parada con trabajo, pero RAM libre $libre2 % < $RamCola %: espero al siguiente turno"; continue }
    if (-not (Test-Path $Py)) { Apunta "No encuentro $($Py): no puedo relanzar la cola $($c.Tipo)"; continue }
    Start-Process -FilePath $Py -ArgumentList @("herramientas\cola_refs.py", "avanzar", "--tipo", $c.Tipo, "--ram-min", "$RamCola") `
      -WorkingDirectory $Carpeta -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError $err
    Apunta "RELANZADA la cola $($c.Tipo) ($($trabajo.Count) video(s) con trabajo; RAM libre $libre2 %)"
  }
  elseif ($abiertos.Count -eq 0 -and $sinLimpiar.Count -gt 0 -and (Test-Path $Py)) {
    Start-Process -FilePath $Py -ArgumentList @("herramientas\cola_refs.py", "limpiar", "--tipo", $c.Tipo) `
      -WorkingDirectory $Carpeta -WindowStyle Hidden -RedirectStandardOutput $out -RedirectStandardError $err
    Apunta "COLA $($c.Tipo) TERMINADA ($($cola.Count) videos): lanzo 'limpiar' (borra todos sus videos). Detalle en $out"
  }
}

# procesos de otros que no responden: solo aviso
$noResp = Get-Process | Where-Object { $_.MainWindowHandle -ne 0 -and -not $_.Responding }
foreach ($p in $noResp) {
  if ($nuestros.ProcessId -notcontains $p.Id) { Apunta "AVISO: '$($p.ProcessName)' (pid $($p.Id)) no responde. No lo toco." }
}
Apunta "RAM libre $libre % -> $libre2 % (recortados $recortados de $(@($nuestros).Count) nuestros)$(if ($paso) {" - cola: $paso"})"
# el log no crece sin fin: se queda con las ultimas 2000 lineas
$l = Get-Content $Log; if ($l.Count -gt 2000) { $l | Select-Object -Last 2000 | Set-Content $Log -Encoding utf8 }
