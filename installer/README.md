# Windows installer status

`build_windows.ps1` and the Inno Setup script are a starting point for the Windows build. The current executable launcher does not yet implement the full first-run setup dialog, saved user settings, folder pickers, AI-key test, browser auto-open, free-port selection or clean-machine acceptance test. Complete those before claiming the course installer criterion is met. Build and test on Windows 10/11; Linux cannot cross-compile this installer.
