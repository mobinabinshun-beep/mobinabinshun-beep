# N.U Hardware Inventory 0.3
param([string]$OutputPath = "",[string]$Language = $env:NU_STUDIO_LANGUAGE)
# Read-only WMI inventory. No network, admin, registry, driver or system changes.
$ErrorActionPreference = "Continue"
$labels = @{
 en = @{unknown="Unknown";title="N.U Hardware Inventory";time="Report time: ";disclaimer="Read-only report; WMI may return incomplete information.";sections=@("Operating system","Processor","Memory (RAM)","Graphics and display driver","Physical disks","Drive space");os=@("Operating system: ","Version: ","OS architecture: ","Last boot: ");cpu=@("Processor: ","Cores: ","Logical processors: ","Reported maximum speed (MHz): ");ram=@("Module: ","Capacity: ","Speed: ","Total installed RAM: ");gpu=@("Name: ","Driver: ","Driver date: ","Reported memory: ","Status: ");disk=@("Model: ","Capacity: ","Interface: ");volume=@("Total: ","Free: ");readFail="Could not read information: ";bytes="bytes";mhz="MHz";gb="GB";mb="MB";saved="N.U report created:";privacy="Review this file and remove private information before sharing.";saveFail="Could not save report: "}
 zh = @{unknown="未知";title="N.U 硬件信息";time="报告时间：";disclaimer="只读报告；WMI 可能返回不完整的信息。";sections=@("操作系统","处理器","内存 (RAM)","显卡和显示驱动","物理磁盘","磁盘空间");os=@("操作系统：","版本：","系统架构：","上次启动：");cpu=@("处理器：","核心数：","逻辑处理器：","报告的最高速度 (MHz)：");ram=@("模块：","容量：","速度：","已安装 RAM 总量：");gpu=@("名称：","驱动程序：","驱动日期：","报告的显存：","状态：");disk=@("型号：","容量：","接口：");volume=@("总计：","可用：");readFail="无法读取信息：";bytes="字节";mhz="MHz";gb="GB";mb="MB";saved="N.U 报告已创建：";privacy="分享前请检查文件并删除私人信息。";saveFail="无法保存报告："}
 hi = @{unknown="अज्ञात";title="N.U हार्डवेयर जानकारी";time="रिपोर्ट समय: ";disclaimer="केवल-पठन रिपोर्ट; WMI की जानकारी अधूरी हो सकती है।";sections=@("ऑपरेटिंग सिस्टम","प्रोसेसर","मेमोरी (RAM)","ग्राफ़िक्स और डिस्प्ले ड्राइवर","भौतिक डिस्क","ड्राइव स्थान");os=@("ऑपरेटिंग सिस्टम: ","संस्करण: ","OS आर्किटेक्चर: ","अंतिम बूट: ");cpu=@("प्रोसेसर: ","कोर: ","लॉजिकल प्रोसेसर: ","रिपोर्ट की गई अधिकतम गति (MHz): ");ram=@("मॉड्यूल: ","क्षमता: ","गति: ","कुल स्थापित RAM: ");gpu=@("नाम: ","ड्राइवर: ","ड्राइवर तिथि: ","रिपोर्ट की गई मेमोरी: ","स्थिति: ");disk=@("मॉडल: ","क्षमता: ","इंटरफ़ेस: ");volume=@("कुल: ","खाली: ");readFail="जानकारी पढ़ी नहीं जा सकी: ";bytes="बाइट";mhz="MHz";gb="GB";mb="MB";saved="N.U रिपोर्ट बनाई गई:";privacy="साझा करने से पहले निजी जानकारी हटाएँ।";saveFail="रिपोर्ट सहेजी नहीं जा सकी: "}
 es = @{unknown="Desconocido";title="Inventario de hardware N.U";time="Fecha del informe: ";disclaimer="Informe de solo lectura; WMI puede devolver información incompleta.";sections=@("Sistema operativo","Procesador","Memoria (RAM)","Gráficos y controlador de pantalla","Discos físicos","Espacio en unidades");os=@("Sistema operativo: ","Versión: ","Arquitectura del SO: ","Último inicio: ");cpu=@("Procesador: ","Núcleos: ","Procesadores lógicos: ","Velocidad máxima indicada (MHz): ");ram=@("Módulo: ","Capacidad: ","Velocidad: ","RAM total instalada: ");gpu=@("Nombre: ","Controlador: ","Fecha del controlador: ","Memoria indicada: ","Estado: ");disk=@("Modelo: ","Capacidad: ","Interfaz: ");volume=@("Total: ","Libre: ");readFail="No se pudo leer la información: ";bytes="bytes";mhz="MHz";gb="GB";mb="MB";saved="Informe N.U creado:";privacy="Revisa el archivo y elimina los datos privados antes de compartirlo.";saveFail="No se pudo guardar el informe: "}
 pt = @{unknown="Desconhecido";title="Inventário de hardware N.U";time="Data do relatório: ";disclaimer="Relatório somente de leitura; o WMI pode fornecer informações incompletas.";sections=@("Sistema operativo","Processador","Memória (RAM)","Gráficos e driver de vídeo","Discos físicos","Espaço das unidades");os=@("Sistema operativo: ","Versão: ","Arquitetura do SO: ","Última inicialização: ");cpu=@("Processador: ","Núcleos: ","Processadores lógicos: ","Velocidade máxima indicada (MHz): ");ram=@("Módulo: ","Capacidade: ","Velocidade: ","RAM total instalada: ");gpu=@("Nome: ","Driver: ","Data do driver: ","Memória indicada: ","Estado: ");disk=@("Modelo: ","Capacidade: ","Interface: ");volume=@("Total: ","Livre: ");readFail="Não foi possível ler as informações: ";bytes="bytes";mhz="MHz";gb="GB";mb="MB";saved="Relatório N.U criado:";privacy="Revise o arquivo e remova dados privados antes de compartilhar.";saveFail="Não foi possível salvar o relatório: "}
 fr = @{unknown="Inconnu";title="Inventaire matériel N.U";time="Date du rapport : ";disclaimer="Rapport en lecture seule ; WMI peut fournir des informations incomplètes.";sections=@("Système d’exploitation","Processeur","Mémoire (RAM)","Graphiques et pilote d’affichage","Disques physiques","Espace des lecteurs");os=@("Système d’exploitation : ","Version : ","Architecture du système : ","Dernier démarrage : ");cpu=@("Processeur : ","Cœurs : ","Processeurs logiques : ","Vitesse maximale indiquée (MHz) : ");ram=@("Module : ","Capacité : ","Vitesse : ","RAM totale installée : ");gpu=@("Nom : ","Pilote : ","Date du pilote : ","Mémoire indiquée : ","État : ");disk=@("Modèle : ","Capacité : ","Interface : ");volume=@("Total : ","Libre : ");readFail="Impossible de lire les informations : ";bytes="octets";mhz="MHz";gb="Go";mb="Mo";saved="Rapport N.U créé :";privacy="Vérifiez le fichier et supprimez les informations privées avant de le partager.";saveFail="Impossible d’enregistrer le rapport :"}
 fa = @{unknown="نامشخص";title="گزارش سخت‌افزار N.U";time=$L.time;disclaimer=$L.disclaimer;sections=@("سیستم عامل","پردازنده","حافظه RAM","گرافیک و درایور نمایشگر","دیسک‌های فیزیکی","فضای درایوها");os=@($L.os[0],$L.os[1],$L.os[2],$L.os[3]);cpu=@($L.cpu[0],$L.cpu[1],$L.cpu[2],$L.cpu[3]);ram=@($L.ram[0],"ظرفیت: ","سرعت: ",$L.ram[3]);gpu=@($L.gpu[0],$L.gpu[1],$L.gpu[2],$L.gpu[3],$L.gpu[4]);disk=@($L.disk[0],"ظرفیت: ","رابط: ");volume=@("کل: ","آزاد: ");readFail=$L.readFail;bytes="bytes";mhz="MHz";gb="GB";mb="MB";saved=$L.saved;privacy=$L.privacy;saveFail=$L.saveFail}
 ar = @{unknown="غير معروف";title="جرد الأجهزة من N.U";time="وقت التقرير: ";disclaimer="تقرير للقراءة فقط؛ قد تكون معلومات WMI غير مكتملة.";sections=@("نظام التشغيل","المعالج","الذاكرة (RAM)","الرسوميات وبرنامج العرض","الأقراص الفعلية","مساحة محركات الأقراص");os=@("نظام التشغيل: ","الإصدار: ","معمارية النظام: ","آخر تشغيل: ");cpu=@("المعالج: ","الأنوية: ","المعالجات المنطقية: ","السرعة القصوى المبلغ عنها (MHz): ");ram=@("الوحدة: ","السعة: ","السرعة: ","إجمالي RAM المثبتة: ");gpu=@("الاسم: ","برنامج التشغيل: ","تاريخ برنامج التشغيل: ","الذاكرة المبلغ عنها: ","الحالة: ");disk=@("الطراز: ","السعة: ","الواجهة: ");volume=@("الإجمالي: ","المتاح: ");readFail="تعذرت قراءة المعلومات: ";bytes="بايت";mhz="MHz";gb="GB";mb="MB";saved="تم إنشاء تقرير N.U:";privacy="راجع الملف واحذف المعلومات الخاصة قبل مشاركته.";saveFail="تعذر حفظ التقرير: "}
}
if (-not $labels.ContainsKey($Language)) { $Language = "en" }
$L = $labels[$Language]
function Get-SafeValue($Value) {
  if ($null -eq $Value -or [string]::IsNullOrEmpty([string]$Value)) { return $L.unknown }
  return [string]$Value
}

function Add-Section($Title, $Lines) {
  $script:Report.Add("")
  $script:Report.Add("=== " + $Title + " ===")
  foreach ($line in $Lines) { $script:Report.Add([string]$line) }
}

$Report = New-Object System.Collections.ArrayList
[void]$Report.Add($L.title)
[void]$Report.Add($L.time + (Get-Date -Format "yyyy-MM-dd HH:mm:ss"))
[void]$Report.Add($L.disclaimer)

try {
  $os = Get-WmiObject Win32_OperatingSystem
  $osLines = @(
    $L.os[0] + (Get-SafeValue $os.Caption),
    $L.os[1] + (Get-SafeValue $os.Version),
    $L.os[2] + (Get-SafeValue $os.OSArchitecture),
    $L.os[3] + (Get-SafeValue $os.LastBootUpTime)
  )
  $L.sections[0] $osLines
} catch { $L.sections[0] @($L.readFail + $_.Exception.Message) }

try {
  $processors = @(Get-WmiObject Win32_Processor)
  $cpuLines = @()
  foreach ($cpu in $processors) {
    $cpuLines += $L.cpu[0] + (Get-SafeValue $cpu.Name)
    $cpuLines += $L.cpu[1] + (Get-SafeValue $cpu.NumberOfCores)
    $cpuLines += $L.cpu[2] + (Get-SafeValue $cpu.NumberOfLogicalProcessors)
    $cpuLines += $L.cpu[3] + (Get-SafeValue $cpu.MaxClockSpeed)
  }
  $L.sections[1] $cpuLines
} catch { $L.sections[1] @($L.readFail + $_.Exception.Message) }

try {
  $modules = @(Get-WmiObject Win32_PhysicalMemory)
  $totalBytes = 0
  $ramLines = @()
  foreach ($module in $modules) {
    if ($module.Capacity) { $totalBytes += [double]$module.Capacity }
    $ramLines += ($L.ram[0] + (Get-SafeValue $module.DeviceLocator) + $L.ram[1] + (Get-SafeValue $module.Capacity) + $(" " + $L.bytes + " | " + $L.ram[2]) + (Get-SafeValue $module.Speed) + $(" " + $L.mhz) + ")
  }
  if ($totalBytes -gt 0) { $ramLines += ($L.ram[3] + [Math]::Round($totalBytes / 1GB, 2) + $(" " + $L.gb) + ") }
  $L.sections[2] $ramLines
} catch { $L.sections[2] @($L.readFail + $_.Exception.Message) }

try {
  $videos = @(Get-WmiObject Win32_VideoController)
  $gpuLines = @()
  foreach ($gpu in $videos) {
    $gpuLines += $L.gpu[0] + (Get-SafeValue $gpu.Name)
    $gpuLines += $L.gpu[1] + (Get-SafeValue $gpu.DriverVersion)
    $gpuLines += $L.gpu[2] + (Get-SafeValue $gpu.DriverDate)
    if ($gpu.AdapterRAM) { $gpuLines += $L.gpu[3] + [Math]::Round(([double]$gpu.AdapterRAM / 1MB), 0) + $(" " + $L.mb) }
    $gpuLines += $L.gpu[4] + (Get-SafeValue $gpu.Status)
  }
  $L.sections[3] $gpuLines
} catch { $L.sections[3] @($L.readFail + $_.Exception.Message) }

try {
  $disks = @(Get-WmiObject Win32_DiskDrive)
  $diskLines = @()
  foreach ($disk in $disks) {
    $diskLines += $L.disk[0] + (Get-SafeValue $disk.Model) + $L.ram[1] + (Get-SafeValue $disk.Size) + " bytes$L.disk[2] + (Get-SafeValue $disk.InterfaceType)
  }
  $L.sections[4] $diskLines
} catch { $L.sections[4] @($L.readFail + $_.Exception.Message) }

try {
  $volumes = @(Get-WmiObject Win32_LogicalDisk -Filter "DriveType=3")
  $volumeLines = @()
  foreach ($volume in $volumes) {
    $freeGB = "نامشخص"
    $sizeGB = "نامشخص"
    if ($volume.FreeSpace) { $freeGB = [Math]::Round(([double]$volume.FreeSpace / 1GB), 2).ToString() + " GB" }
    if ($volume.Size) { $sizeGB = [Math]::Round(([double]$volume.Size / 1GB), 2).ToString() + " GB" }
    $volumeLines += ($volume.DeviceID + " | کل: " + $sizeGB + " | آزاد: " + $freeGB)
  }
  $L.sections[5] $volumeLines
} catch { $L.sections[5] @($L.readFail + $_.Exception.Message) }

$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($OutputPath)) { if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }; $OutputPath = Join-Path $desktop "NU-Hardware-Report.txt" }
$outputDirectory = Split-Path -Parent $OutputPath
if (-not (Test-Path $outputDirectory)) { New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null }
try {
  $Report | Out-File -FilePath $OutputPath -Encoding UTF8
  Write-Host ""
  Write-Host $L.saved
  Write-Host $OutputPath
  Write-Host $L.privacy
} catch {
  Write-Host $L.saveFail $_.Exception.Message
  exit 2
}
