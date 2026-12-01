#define MyAppName "N.U Launcher"
#define MyAppVersion "0.1.0-candidate"
#define MyAppPublisher "N.U — Niroo Universe"
#define MyAppExeName "NULauncher.exe"

[Setup]
AppId={{D74C3D12-86B8-4D2D-9A21-7B2A4E0A9137}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\\Programs\\N.U Launcher
DefaultGroupName=N.U Launcher
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\\..\\dist\\installer
OutputBaseFilename=N.U-Launcher-Gen1-Setup-0.1.0-candidate
SetupIconFile=..\\..\\dist\\nu-launcher.ico
UninstallDisplayIcon={app}\\{#MyAppExeName}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x86 x64

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a N.U Launcher desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: checkedonce

[Files]
Source: "..\\..\\dist\\NULauncher.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\\..\\dist\\background.bmp"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\\..\\dist\\nu-launcher.ico"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\\..\\dist\\README.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\\N.U Launcher"; Filename: "{app}\\{#MyAppExeName}"; WorkingDir: "{app}"; IconFilename: "{app}\\{#MyAppExeName}"
Name: "{autodesktop}\\N.U Launcher"; Filename: "{app}\\{#MyAppExeName}"; WorkingDir: "{app}"; IconFilename: "{app}\\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\\{#MyAppExeName}"; Description: "Launch N.U Launcher"; WorkingDir: "{app}"; Flags: postinstall nowait skipifsilent
