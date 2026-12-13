[Setup]
AppName=Price Change Explainer
AppVersion=1.0.0
DefaultDirName={autopf}\Price Change Explainer
DefaultGroupName=Price Change Explainer
OutputDir=output
OutputBaseFilename=PriceChangeExplainer-Setup-1.0.0
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "..\dist\PriceChangeExplainer.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Price Change Explainer"; Filename: "{app}\PriceChangeExplainer.exe"
Name: "{autodesktop}\Price Change Explainer"; Filename: "{app}\PriceChangeExplainer.exe"
