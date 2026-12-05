# AppventiX AppEngine

!!! note
    Preview. This section describes version 1.0, which is not released yet.

AppventiX AppEngine turns an installer (MSI or EXE) into a tested, signed MSIX package. It builds and maintains its own clean packaging machines, the workers. Before you receive a package, the product installs it on a clean worker and starts the application. Each job is recorded, so you know what was built, when, and how. You can work from the application window, from scripts, or with an AI assistant, for one application or for many.

The Scheduler finds new versions of your applications in the WinGet catalogue and packages them for you. See [Scheduler](scheduler.md).

Think of it as a small workshop. The product is the office: it takes your orders, plans the work and keeps the signing keys. Each worker is a clean room, where one installer at a time is recorded and tested. A worker is a virtual machine: a separate Windows computer that exists only in software. So an installer never runs on the computer itself.

![The packaging workshop: the office is AppEngine, the clean rooms are the workers, and Hyper-V is the foundation](images/ov-workshop.png)

## How one job works

For an MSIX package, the product does these steps:

1. It puts a worker back to a clean baseline.
2. It installs your installer in the worker, and a capture engine records what the installer changes. The engine is the built-in engine or Microsoft's MSIX Packaging Tool. The built-in engine is experimental. It is the default until you save another one.
3. It signs the package on the host.
4. It installs the signed package on a clean worker and starts the application. This is the smoke test.
5. It puts the worker back to its baseline again.

![A job in four steps: clean, record, sign and test](images/ov-job.png)

You build the worker once, from Windows media that you supply. The product ships no Microsoft binaries.

## Where it runs

You install the product on one Windows computer, and the workers are on that same computer. It can be a physical computer, or a virtual machine on your server. In a virtual machine, "nested virtualization" must be on, because the workers are virtual machines in a virtual machine. The people who manage your server can turn it on.

![AppEngine on a physical computer, and in a virtual machine](images/ov-where.png)

The workers run on Hyper-V, which is a part of Windows. You do not need to know Hyper-V: [host preparation](prepare-host.md) turns it on and sets it up. [Requirements](requirements.md#how-the-parts-fit-together) has the pictures with all the parts.

## Three ways to use it

| | What it is | Where to read |
|---|---|---|
| **The application window** | Six tabs, Ctrl+1 to Ctrl+6: Build, Scheduler, Jobs, Workers, Prerequisites and Settings | All pages in this section, on the **GUI** tabs |
| **The command line** | `AppEngine.Cli.exe`, for scripts and pipelines | The **CLI** tabs, and [Command line](command-line.md) |
| **MCP clients** | AI agents, such as Claude Desktop or Google Antigravity | [AI agents (MCP)](mcp.md) |

!!! tip "GUI and CLI tabs"
    Where you can do a task in the window and on the command line, the page shows both as tabs. Select **GUI** or **CLI** once. The other pages then open on the same tab.

The AppEngine service runs every job, from the window, the command line and MCP. In **Services** its name is **AppventiX AppEngine**.

## The order of the work

The first time, go to [First use](first-use.md). It takes you from a bare host to your first package, step by step. [Initial configuration](initial-configuration.md) is the part about the settings: what is needed, what is recommended, and each default.

The order is fixed. The first time, allow half a day. Most of that time is a Windows installation.

1. [Check the requirements](requirements.md) of the host, and collect the media that you supply.
2. [Install](install.md) the product.
3. [Prepare the host](prepare-host.md): Hyper-V, the network switch, firewall rules and folder access.
4. [Stage the media](stage-media.md): the Windows ISOs and the packaging tool. Each worker build needs the packaging tool, whichever engine your jobs use.
5. [Build a worker image](build-image.md).
6. [Add a signing certificate](signing.md).
7. [Convert an installer](convert.md).

After that:

- [Jobs and packages](jobs.md): follow jobs, sign again, free disk space.
- [Export packages](export.md) to a share, for example for AppventiX Management Console.
- [Keep images current](maintain-images.md): update, rebuild and remove workers.
- [Prerequisites](prerequisites.md): runtimes that an application needs outside its package.
- [Recipes](recipes.md): what a job changes for one application, written once and applied each time.
- [Settings](settings.md), and [Troubleshooting](troubleshooting.md) when something stops.

## The main window

At the start, a small window shows the name, the version and the step: **Reading configuration…**, **Reading signing certificates…**, **Preparing the screens…** and **Opening…**. Then the main window opens.

| Part of the window | What it is |
|---|---|
| The six tabs at the top | **Build**, **Scheduler**, **Jobs**, **Workers**, **Prerequisites** and **Settings**. Ctrl+1 to Ctrl+6 open them. The Windows media is on **Settings > Media** |
| **RUNNING**, **QUEUED**, **FAILED TODAY** and **WORKERS FREE** | Counters. A click opens the **Jobs** or the **Workers** screen |
| The bell | [Notifications](jobs.md#notifications-the-bell) |
| The status bar at the bottom | Four buttons: the working directory, the service, the licence and the version. Each opens its page of **Settings** |

## Licence

The product has four editions: **Free**, **Trial**, **Basic** and **Pro**. With no licence installed, the product is the Free edition: three active applications, three scheduled items, one worker and one operation at a time. See [Editions](editions.md) for what each edition allows, how applications count, and what happens at a limit and at expiry.

**A licence is for one installation.** At its first start, the product makes an **installation ID**. Send this ID when you order a licence: the licence names it, and works on this installation only. A licence for another ID is refused with `AP-LC-008`, and one that names no ID with `AP-LC-009`. Only a trial may name no ID: it then works on any installation, for the 7 to 60 days that it runs. A restore from a backup brings back the ID of the backup, with its licence.

=== "GUI"

    **Settings > Licence** shows the installation ID with a **Copy** button, the edition, the applications that the licence counts, the workers that run now and, in Free, the workers that the host has and the **ACTIVE APPLICATIONS** card. **Install licence…** installs the licence file that you get.

=== "CLI"

    `AppEngine.Cli.exe status` shows the installation ID in its Licence group (`licence.installationId` with `--json`). MCP `service_status` shows it too. A licence is installed in the window only.

## Installers that need a restart

**The built-in engine supports a restart.** It restarts the worker, and the capture continues after the restart. Only the MSIX Packaging Tool cannot continue after a restart.

| | Built-in engine (the default) | MSIX Packaging Tool |
|---|---|---|
| The installer asks for a restart (exit code 3010 or 1641) | **Supported.** The worker restarts and the capture continues | The worker does not restart. The `RunOnce` work runs in the capture |
| Files that the installer replaces at the next start | **Supported.** In a silent install, the worker restarts and the capture continues. In an interactive install, click **Restart first** in the **Finish packaging** dialog | Refused (`AP-IN-013`) |
| `RunOnceEx` work of the installer | Not refused. When an entry stays in the package, the job warns (`AP-PK-009`) | Refused (`AP-IN-013`) |
| A restart in an interactive install | **Supported**, also when you or the installer restarts Windows | Not supported (`AP-IN-009`). Select the option to restart later |
| A silent installer that restarts Windows by itself | Not supported (`AP-IN-009`). Use an interactive install | Not supported (`AP-IN-009`) |

[Installers that ask for a restart](convert.md#installers-that-ask-for-a-restart) and [A restart in an interactive install](convert.md#a-restart-in-an-interactive-install) have the details.

## What is not supported

| Not supported | What you see |
|---|---|
| A restart, **with the MSIX Packaging Tool only** | Use the built-in engine: it [supports a restart](#installers-that-need-a-restart) |
| A network mode other than host-only | The **Advanced** settings show host-only, and you cannot change it |
| MSIs that install a driver | The job is refused before it starts (`AP-AN-013`). A package cannot install a driver |
| A silent installer that restarts Windows by itself | The job fails (`AP-IN-009`). Use an interactive install with the built-in engine |
| Windows Server 2022 as a worker | Microsoft publishes no capture driver for build 20348 |
