# Install

The installer is `AppventiX-AppEngine-<version>.msi`. It installs the program to `%ProgramFiles%\AppventiX\AppEngine`, always.

## Download

[Download the latest AppEngine](https://github.com/AppVentiX/AppEngine-Releases/releases/latest/download/AppventiX-AppEngine.zip). This link always gives the newest release.

The zip holds the MSI and its hash file, `AppventiX-AppEngine-<version>.msi.sha256`. Extract the zip, then start the MSI. Older versions are on the [releases page](https://github.com/AppVentiX/AppEngine-Releases/releases).

## Before you start: two runtimes

Install two runtimes from Microsoft first. Get them on Microsoft's page [Download .NET 10.0](https://dotnet.microsoft.com/download/dotnet/10.0):

1. In the section **.NET Runtime 10.0.n**, download the **x64** installer for Windows.
2. In the section **ASP.NET Core Runtime 10.0.n**, download the **x64** installer for Windows.
3. Run both installers. `n` is the newest patch.

The ASP.NET Core Runtime installer does not install the .NET Runtime, so you need both. The .NET 10 Desktop Runtime is not necessary.

If a runtime is missing, the MSI stops before it installs anything. It shows "AppEngine needs the .NET 10 Runtime (x64)…" or "AppEngine needs the ASP.NET Core 10 Runtime (x64)…". Install that runtime, then start the MSI again.

## Run the installer

=== "GUI"

    1. Start `AppventiX-AppEngine-<version>.msi`.
    2. Read the welcome page and accept the licence.
    3. On the folder page, select the **working directory**. The default is `C:\AppEngine`.
    4. On the **Improvement data** page, select **Off**, **Minimal** or **All**. Off is selected. See [Improvement data](settings.md#improvement-data).
    5. On the **Product updates** page, leave **Check for updates** ticked, or untick it. See [Product updates](settings.md#product-updates).
    6. On the **AI agents** page, leave the box as it is, and click **Next**. This page shows only at the first installation on a host.
    7. On the **Ready to install** page, click **Install**.
    8. On the last page, leave **Prepare this host now** ticked, and click **Finish**. Host preparation starts. Windows asks for an administrator first. See [Prepare the host](prepare-host.md).

    **The last page.** At a first installation, the box **Prepare this host now** is ticked. At an upgrade, it is not ticked. A repair or a removal does not show it. If you untick the box, the application starts host preparation at its first start.

    **The Product updates page.** With **Check for updates** ticked, the host service asks AppventiX if a newer version is published. It asks when it starts, and then every 24 hours. Untick the box, and AppEngine sends no request. At an upgrade, the box shows the choice of this host. You can change it later on **Settings > Product updates**.

    **The AI agents page.** Tick **Add my account to AppventiX AppEngine Operators (only needed for AI agents)** only when you want to connect an AI agent to this host. After the installation, sign out of Windows and sign in again. The box is grey when your account is not an administrator of this host. See [AI agents (MCP)](mcp.md).

    !!! note
        The folder page is titled **Working directory**. Under the title, it shows: "For media, workers and packages. The program goes to Program Files." The program always goes to `%ProgramFiles%\AppventiX\AppEngine`.

=== "CLI"

    Install with no user interface. Accept the End-User License Agreement with `ACCEPTEULA=1`: without it, the installation stops with a message. Give the working directory with `WORKINGDIR`:

    ```
    msiexec /i AppventiX-AppEngine-<version>.msi /qn ACCEPTEULA=1 WORKINGDIR=D:\AppEngine
    ```

    Without `WORKINGDIR`, the installer uses the value of an earlier installation, or `C:\AppEngine`.

    An unattended installation shows no last page, and does not start host preparation. The application starts host preparation at its first start on this host. Or run `AppEngine.PrepareHost.exe --apply`: see [Prepare the host](prepare-host.md).

    The installer asks which improvement data this host keeps: **Off**, **Minimal** or **All**. Off is selected. For an unattended installation, add `IMPROVEMENTDATA=Off`, `Minimal` or `All`.

    `CHECKFORUPDATES=0` turns the product update check off, and `CHECKFORUPDATES=1` turns it on:

    ```
    msiexec /i AppventiX-AppEngine-<version>.msi /qn ACCEPTEULA=1 CHECKFORUPDATES=0
    ```

    Without `CHECKFORUPDATES`, an installation turns the check on, and an upgrade keeps the choice of this host. The installer ignores a value that is not `0` or `1`. It writes the answer to `HKLM\Software\AppventiX\AppEngine`, value `CheckForUpdates`. AppEngine uses it until you change the setting on **Settings > Product updates**. See [Product updates](settings.md#product-updates).

    `OPERATORS` adds accounts to **AppventiX AppEngine Operators**, at an installation and at an upgrade. Use it only when an AI agent must use this host:

    ```
    msiexec /i AppventiX-AppEngine-<version>.msi /qn ACCEPTEULA=1 OPERATORS="DOMAIN\group;HOST\user;S-1-5-21-..." /l*v install.log
    ```

    - Start it elevated or as SYSTEM (Intune, Configuration Manager). An approval during the installation is not sufficient: the value is then not used.
    - You can give users, domain groups, Entra accounts and their SIDs. Groups that stand for many accounts, local groups, computer accounts and service accounts are refused.
    - Give at most 50 names, 256 characters for each name, 8,192 in total.
    - A name that cannot be added does not stop the installation. The log has a line with "Added" or "Not added" for each name.
    - The installer never removes a member that was there. A repair and a removal change no member.

The installer also creates the working directory, closed from the start, before it starts the service. Only `Administrators`, `SYSTEM` and `Hyper-V Administrators` can change it. The virtual machines can write in it. When the folder is already there, the installer does not change it.

An upgrade does not stop for a folder that is already there. An installation on a host that had AppEngine before does not stop either. Host preparation checks the folder in **Working directory access**. See [Folder access](prepare-host.md#folder-access).

A first installation on a host checks a folder that is already there. It stops if an account that is not an administrator owns the folder, can write it, or can replace it from a folder above. It also stops if the folder contains a link. The installer then names the folder and each problem, and installs nothing. If nothing in the folder is yours, delete it. If it has files that you need, move them to a different folder, then delete it. Then run the installer again. You can also give the installer a different working directory.

**The working directory must be a folder, not a drive.** A first installation with the root of a drive, for example `WORKINGDIR=D:\`, stops and installs nothing. Run the installer again and give a folder, for example `D:\AppEngine`. A host that already has the root of a drive as its working directory keeps it at an upgrade.

When the service starts, it examines the working directory again. The window and the command line do this too when they start. If the folder is not safe, none of them writes in it. See [Troubleshooting](troubleshooting.md#running-a-job).

## Check the installation

| Check | Correct result |
|---|---|
| The Start menu | **AppEngine** is there |
| **Services** (`services.msc`) | **AppventiX AppEngine** shows **Running**, with startup type **Automatic** |
| The registry, `HKLM\Software\AppventiX\AppEngine` | The value `WorkingDirectory` contains the folder that you selected |
| `net localgroup "AppventiX AppEngine Operators"` | The group exists. It has no members, unless you added them at the installation |

If the service is not running, start it in **Services**. If it does not start, read `<workingDir>\Logs\service-<date>.log`.

## Select the working directory with care

The working directory contains tens of gigabytes of media and all worker disks. **You cannot change it after the installation.** The installer writes it to the registry, `HKLM\Software\AppventiX\AppEngine`, value `WorkingDirectory`. AppEngine reads that value. An upgrade keeps the value.

## What the installer does

- It installs the application, the command line, the host preparation wizard and the MCP relay.
- It adds the Windows service **AppventiX AppEngine**. The service runs every job.
- It creates the local group **AppventiX AppEngine Operators**. It adds only the members that you ask for. Members can use AppEngine from MCP clients.
- It creates the data folder `%ProgramData%\AppventiX\AppEngine`. Only `Administrators`, `SYSTEM` and `Hyper-V Administrators` can change it.

If the data folder is already there and is not safe, the installation stops. Nothing is installed. The message shows the folder and each problem: an owner that is not an administrator, write access for other accounts, or a refused file. The installer also judges the folder `secrets` in it, where the passwords of the workers are. It stops when `secrets` is a link, or when an account that is not an administrator owns it or a file in it. A file in it that is open to other accounts also stops it.

- If nothing in the folder is yours, delete the folder.
- If it contains data of AppEngine, run host preparation and apply **Data folder access** and **Password folder**. Delete each file that it names. Then start the installer again.

## Uninstall

Uninstalling keeps the working directory, the data folder, the channel certificate authority and the `WorkingDirectory` registry value. A later installation then finds the same folder.

A first installation that fails removes its changes, but two empty folders can stay. These are
the data folder and, when the installation made it, the working directory. Only administrators
can change them. The next installation examines them and uses them. You can also delete them.

Uninstalling removes `NT SERVICE\AppEngineService` from `Administrators` and from `Hyper-V Administrators`. It also removes the inbound firewall rules that host preparation made. These are the rules named "AppEngine DNS sinkhole", "AppEngine worker channel", and "AppEngine KMS relay", with or without "(service)" or "(command line)". A rule with one of these names for a different program stays, and so do all other rules. The group `AppventiX AppEngine Operators` stays, with its members. An upgrade removes none of these. When a first installation fails, the installer also removes the service from `Administrators`.

**An upgrade cannot change the working directory.** If the host has a working directory and the installation gives a different one, the installation stops and names both folders. A silent installation ends with that error. Remove `WORKINGDIR=` from the command line, or give the folder that the host has.

## What lives where

The application creates these folders under the working directory. It does this at host preparation, and again each time it starts. A folder that you delete comes back empty.

```
<workingDir>\
  _import\<release>\   drop folders: put the two ISOs of a release here
  Distro\
    OS\<release>\ISO   prepared installation media (AppEngine fills this)
    OS\<release>\FOD   prepared capture driver media (AppEngine fills this)
    Tools\             one folder for each tool, and only its note at the top:
      MsixPackagingTool\  the MSIX Packaging Tool bundle and its licence (you fill this)
      WindowsSdk\         makeappx, signtool, makecat (AppEngine fills this)
      PSF\                the Package Support Framework (AppEngine fills this):
        Microsoft\        Microsoft's PSF
        TimMangan\        Tim Mangan's PSF and the Visual C++ runtime
      AppGo\              AppGo Capture Tool.exe (you add it)
      ArtifactSigning\    the Azure Artifact Signing client tools (AppEngine fills this)
      ADK\                adksetup.exe, when you put it here by hand
    Prerequisites\     the files of the prerequisites library
  Workers\<name>\      one folder for each worker, with its disks
  jobs\<job id>\       one folder for each job
  Packages\            finished packages, each in a folder of its own
  Logs\                logs of the application, the service and the preparations
```

Each folder that you fill has a `.what-goes-here.txt` note. Each folder under `Distro\Tools` has one too.

**Put only the files of a tool in the folder of that tool.** Another file stops the tool in that folder: a job that needs the tool fails, and its row on **Settings > Media** names the file. The reason: a program loads a DLL from its own folder first, and `adksetup.exe` runs as an administrator.

**Earlier versions kept the tools in other places**: up to 0.3.1 in `<workingDir>\Tools`, in 0.3.2 in `Distro\Tools\Host`. This version does not move them. On such a host the tools are missing: get them again on **Settings > Media**, or put each file in the folder of its tool. Then delete the old folders.

The data folder `%ProgramData%\AppventiX\AppEngine` contains:

| File or folder | What it contains |
|---|---|
| `appengine.db` | Jobs, images, workers and package identities |
| `agent-channel.json` | The worker listener: address, port, certificate thumbprints, the worker list and the worker limits |
| `host.json` | Host settings, for example the managed name prefix, housekeeping and export |
| `secrets\` | Worker passwords, encrypted, one file for each worker |
| `certificates\` | Channel certificates, and the public certificate (`.cer`) of each test certificate. Never your signing key |
| `diagnostics\` | Support information files |

Next: [Prepare the host](prepare-host.md).
