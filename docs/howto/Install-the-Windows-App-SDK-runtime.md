# HowTo: Install the Windows App SDK runtime for MSIX applications

Some MSIX applications depend on a Microsoft framework that is not part of the package: the Windows App SDK runtime (Windows App Runtime). The Notepad app is an example. AppventiX deploys the dependency packages from the **Dependencies** folder next to the package, so the application works without extra steps.

Machines with profile containers (FSLogix) are the exception. On these machines, MSIX packages are de-registered at logoff. Windows then also removes the runtime for the user, and can damage it when the profile is unloaded during that removal. Install the runtime for all users in the image to prevent this. This applies to virtual and physical machines that get MSIX applications and use profile containers.

## Overview

| Step | What you do |
|------|-------------|
| 1 | Find the runtime that a package needs |
| 2 | Download the installer |
| 3 | Install the runtime silently in the image with `--quiet` |
| 4 | Check that the runtime is installed |

## Step 1: Find the runtime that a package needs

When you import a package that needs a Windows App SDK runtime, for example from the Microsoft Store, the Management Console opens the **Windows App SDK runtime** window. It shows:

- The runtime, its minimum version and the package that needs it.
- The download link of the installer.
- The silent installation command.
- The machine groups that use profile containers.

**Copy** puts this information on the clipboard, including the download links. See [Windows App SDK runtime advice](../admin-guide/import-wizard/index.md#windows-app-sdk-runtime-advice) in the Import Wizard.

![The Windows App SDK runtime window: Microsoft.WindowsAppRuntime.2, minimum version 2.3.1.0, needed by Microsoft.WindowsNotepad, with the download link and the silent installation command](images/windows-app-sdk-runtime-message.png)

For a package that you imported before, right-click the package and select **Package Details**. The **Dependencies** field lists the dependency packages, for example `Microsoft.WindowsAppRuntime.2`, `Microsoft.VCLibs.140.00` and `Microsoft.VCLibs.140.00.UWPDesktop`. The messages at the top say if the **Dependencies** folder of the package exists.

![Package Details of Microsoft.WindowsNotepad, with Microsoft.WindowsAppRuntime.2 in the Dependencies field](images/windows-app-sdk-package-details.png)

Different runtime versions install side by side, and one version does not replace another. Install each runtime that your applications need.

## Step 2: Download the installer

Microsoft publishes a permanent link to the latest release of each version. Use the link that the **Windows App SDK runtime** window shows. For 64-bit Windows, for example:

| Version | Installer |
|---------|-----------|
| 1.4 | `https://aka.ms/windowsappsdk/1.4/latest/windowsappruntimeinstall-x64.exe` |
| 2.6 | `https://aka.ms/windowsappsdk/2.6/latest/windowsappruntimeinstall-x64.exe` |

## Step 3: Install the runtime silently

Run the installer elevated with `--quiet`, for example while you build the image:

```powershell
.\WindowsAppRuntimeInstall-x64.exe --quiet
```

The installer contains the packages it installs, so the machine does not need internet access to run it.

To download and install several versions in one go, for example in the build script of your image:

```powershell
$Versions = @('1.4', '2.6')

foreach ($Version in $Versions) {
    $Installer = Join-Path -Path $env:TEMP -ChildPath "WindowsAppRuntimeInstall-$Version-x64.exe"
    $Uri = "https://aka.ms/windowsappsdk/$Version/latest/windowsappruntimeinstall-x64.exe"

    Invoke-WebRequest -Uri $Uri -OutFile $Installer -UseBasicParsing
    $Process = Start-Process -FilePath $Installer -ArgumentList '--quiet' -Wait -PassThru

    if ($Process.ExitCode -ne 0) {
        throw "Windows App SDK runtime $Version failed with exit code $($Process.ExitCode)"
    }

    Remove-Item -Path $Installer -Force
}
```

When the image build has no internet access, download the installers in advance and run them from your build share.

## Step 4: Check the result

List the installed runtime packages:

```powershell
Get-AppxPackage -AllUsers -Name 'Microsoft.WindowsAppRuntime*' |
    Select-Object -Property Name, Version, Architecture
```

The runtime that the package needs shows up, with a version that is the same as the minimum version or higher.

## Where to install it

| Machine | Where |
|---------|-------|
| Non-persistent VDI | In the golden image, before you seal it |
| Persistent VDI | In the image, or with your software distribution tool on existing machines |
| Physical machines | In the image, or with your software distribution tool (for example Intune or Configuration Manager) |

!!! tip "Keep the runtime current"
    The `latest` links always point to the newest release of that version. Run the installers again when you update the image, so the runtime gets the security fixes from Microsoft.
