# First use

This page takes you from a host without the product to your first package. Do the parts in this order. Each part says what to do, what you see, and how you know that it worked. The linked pages have the details.

| Part | Your time | Waiting time |
|---|---|---|
| [1. Collect what you need](#1-collect-what-you-need) | 30 minutes | Downloads |
| [2. Install the product](#2-install-the-product) | 10 minutes | - |
| [3. Start the application](#3-start-the-application) | 5 minutes | - |
| [4. Prepare the host](#4-prepare-the-host) | 15 minutes | A restart and a sign-in |
| [5. Do the initial configuration](#5-do-the-initial-configuration) | 15 minutes | - |
| [6. Prepare the OS media](#6-prepare-the-os-media) | 10 minutes | Some minutes for each ISO |
| [7. Build the first worker](#7-build-the-first-worker) | 5 minutes | 30 to 60 minutes |
| [8. Make the first package](#8-make-the-first-package) | 10 minutes | The time of one job |
| [9. Install the package on a test machine](#9-install-the-package-on-a-test-machine) | 10 minutes | - |
| [10. Add the first scheduled item](#10-add-the-first-scheduled-item) | 5 minutes | - |

!!! tip "GUI and CLI"
    Select **GUI** or **CLI** once. All tabs on the page follow. On the command line, use an elevated prompt. The program is `AutomatedPackaging.Cli.exe` in `%ProgramFiles%\Automated Packaging`.

## 1. Collect what you need

Use a host that you can restart. It must not be a computer with other important work.

| What | Needed | Remarks |
|---|---|---|
| Windows Pro, Enterprise, Education or Business | Needed | Windows Home has no Hyper-V |
| VT-x or AMD-V | Needed | Turn it on in the firmware of the host |
| Memory | Needed | 16 GB minimum, 32 GB recommended |
| Free disk space | Needed | 60 GB for one worker, 200 GB for more. The volume must be NTFS or ReFS |
| A local administrator account | Needed | The application always runs elevated |
| .NET 10 Runtime (x64) and ASP.NET Core 10 Runtime (x64) | Needed | Two installers. See [Install](install.md#before-you-start-two-runtimes) |
| A Windows installation ISO and its Features on Demand ISO | Needed | Both from the same Windows release |
| The MSIX Packaging Tool bundle and its licence file | Needed | Two files. Also necessary when you use the built-in engine |
| A Windows licence for each worker | Needed | A KMS server activates the worker. Without one, you confirm that your organization has the licence |
| A code signing certificate | Recommended | For a first test, the product can make a test certificate |
| Internet on the host | Recommended | For the packaging tools, the ADK and WinGet |
| A second computer with Windows | Recommended | To install the package. It must not be the host |

The product ships no Microsoft binaries. [Requirements](requirements.md) says where to get each item.

**Select one Windows release to start with.** Windows 11 25H2 is a good first release: the Build screen starts with the target **Windows 11 only**.

| Your packages must run on | Build the first worker from | The target on the Build screen |
|---|---|---|
| Windows 11 | `Windows11-25H2`, `Windows11-24H2` or `Windows11-22H2` | **Windows 11 only** |
| Windows 10 and Windows 11 | `Windows10-22H2` | **Windows 10 and 11** |
| Windows Server | `Server2025` | **Windows Server** |

## 2. Install the product

=== "GUI"

    1. Install the two .NET runtimes.
    2. Start `AutomatedPackaging-<version>.msi`. Windows asks for administrator rights.
    3. Answer the pages of the installer:

    | Page | What to answer | Can you change it later? |
    |---|---|---|
    | Welcome | Continue | - |
    | Licence | Read the licence and accept it | - |
    | Folder | Select the **working directory**. The default is `C:\AutomatedPackaging`. Select a folder on the volume with the free space. It must not be the root of a drive | **No** |
    | **Improvement data** | **Off**, **Minimal** or **All**. **Off** is selected | Yes, on **Settings > Improvement data** |
    | Ready to install | Start the installation | - |

    !!! warning "The folder page is not about the program folder"
        The folder page has the standard text of a Windows installer. The folder that you select is the working directory. The program always goes to `%ProgramFiles%\Automated Packaging`.

=== "CLI"

    ```
    msiexec /i AutomatedPackaging-<version>.msi /qn WORKINGDIR=D:\AutomatedPackaging IMPROVEMENTDATA=Off
    ```

**How you know that it worked:**

- The Start menu has **Automated Packaging**.
- In **Services**, **AppVentiX Automated Packaging** shows **Running** and **Automatic**. Its account is `NT SERVICE\AutomatedPackaging`. You do not give it a password.
- The local group **AppVentiX Packaging Operators** is there. It is empty.

**The operators group.** Members of the group can use the product from an AI agent (MCP). Add your account only if you use an AI agent:

```
net localgroup "AppVentiX Packaging Operators" <your account> /add
```

Then sign out of Windows and sign in again: Windows reads group membership only at sign-in. For the application and the command line, the group is not necessary.

If the installer stops, see [Install](install.md) and [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

## 3. Start the application

=== "GUI"

    1. Start **Automated Packaging** from the Start menu. Windows asks for administrator rights.
    2. A small start window shows the name, the version and the step: **Reading configuration…**, **Reading signing certificates…**, **Preparing the screens…** and **Opening…**.
    3. The main window opens.

    ![The tabs at the first start: Build, Workers and OS media are grey](images/first-start-tabs.png)

    ![Settings, This host: the result says that this host is not ready to build](images/first-start-this-host.png)

    | Part of the window | What it is |
    |---|---|
    | The seven tabs at the top | **Build**, **Scheduler**, **Jobs**, **Workers**, **OS media**, **Prerequisites** and **Settings**. Ctrl+1 to Ctrl+7 open them |
    | **RUNNING**, **QUEUED**, **FAILED TODAY** and **WORKERS FREE** | Counters. A click opens the **Jobs** or the **Workers** screen |
    | The bell | [Notifications](jobs.md#notifications-the-bell) |
    | The status bar at the bottom | Four buttons: the working directory, the service, the licence and the version. Each opens its page of **Settings** |

    **On a new host, three tabs are locked: Build, Workers and OS media.** The application checks the host at each start. They stay locked while a check fails that **Prepare this host…** can put right. The application then opens **Settings > This host**. This is not a fault.

    When you use a locked tab, the window says, for example: "Build is not available until this host is prepared. Settings > This host says what to do."

    **How you know that it worked:** **Settings > This host** is open. **Result** says "This host is not ready to build: … check(s) fail, … of which Prepare this host can put right." The card **HOST CHECKS** has a line for each item that does not pass. The service button in the status bar can show **Problem** now: the service runs, but it cannot run jobs before part 4.

=== "CLI"

    ```
    AutomatedPackaging.Cli status
    ```

    The command shows the service, the versions and the host. Before part 4, exit code 1 is normal: the service runs, but it cannot run jobs yet. The command line does not run the host checks.

## 4. Prepare the host

Host preparation is the only part of the product that changes Windows on this host: Hyper-V, a network switch, firewall rules and folder access.

=== "GUI"

    1. On **Settings > This host**, card **HOST CHECKS**, click **Prepare this host…**.
    2. Host preparation opens. It has eight pages. Click **Next** on pages 1 to 7. Nothing changes until the last page.

    | # | Page | What to do the first time |
    |---|---|---|
    | 1 | **What this will change** | Read the list of changes |
    | 2 | **Working directory** | Check the folder. You selected it at installation |
    | 3 | **The hypervisor** | Change nothing. The defaults are correct |
    | 4 | **This host** | Read the checks. See below |
    | 5 | **Media** | Look at what is missing. You can supply it later |
    | 6 | **Accounts** | Change nothing |
    | 7 | **The authority** | Change nothing. Host preparation creates the authority |
    | 8 | **Apply** | Click **Apply the changes** |

    ![Host preparation, page 1: What this will change](images/wizard-what-changes.png)

    ![Host preparation, page 4: This host, with the filter buttons and the columns Product, What was found and What happens](images/first-wizard-this-host.png)

    **Page 4, This host.** Use the buttons **All**, **In the way**, **Worth knowing** and **Fine** to filter the checks. Each shows a number. The column **WHAT HAPPENS** says what happens to the item:

    | **WHAT HAPPENS** says | Meaning |
    |---|---|
    | "Nothing to do." | The check passes |
    | "Fixed when you apply the changes." | **Apply the changes** repairs it. You do nothing |
    | "Needs you: the wizard cannot do this." | Repair it yourself. Read the item: it says how. Then click **Re-read this host** |

    At the first run, many items are in the way. This is normal. Only the items of the last type need you: for example, virtualization that is off in the firmware, or too little disk space. **Channel configuration** can say that it needs you on a new host. Apply the changes first: they write its certificate thumbprints. Then read the checks again.

    The items **Media** and **Working directory** stay in the way until you supply the media and prepare it. You do that in part 6. They do not lock a tab.

    **Page 8, Apply.** After the run, the page says what to do next:

    | The page says | Do this |
    |---|---|
    | "The changes are in place. This machine has to restart before they take effect…" | Click **Restart now**. After your sign-in, host preparation opens again on this page. Click **Apply the changes** again |
    | "The changes are in place. Sign out and sign in again before you run a job…" | Sign out of Windows and sign in again |
    | "This host is ready. Close the Automated Packaging window and open it again…" | Close the application and start it again |
    | "Some things are still in the way, and each one below says what to do about it." | Read **STILL IN THE WAY**. Repair each item, then apply again. Media that is missing does not prevent the next part |

    On a host without Hyper-V, you usually do all of it: apply, restart, apply again, sign out and sign in.

=== "CLI"

    ```
    AutomatedPackaging.PrepareHost.exe --check
    AutomatedPackaging.PrepareHost.exe --apply
    ```

    Exit code 3010: restart the host and apply again. Exit code 3011: sign out and sign in. Exit code 1: something is in the way. Before part 6, this is the media. Exit code 0: the host is ready. See [Prepare the host](prepare-host.md).

**How you know that it worked:** the tabs **Build**, **Workers** and **OS media** are available, and the service button in the status bar shows **OK**. **Settings > This host** then shows one of these:

| **Result** says | Tabs | Meaning |
|---|---|---|
| "This host is not ready to build: … check(s) fail, … of which Prepare this host can put right." | Locked | Run host preparation, or run it again |
| "This host is not ready to build: … check(s) fail, and none of them can be put right automatically." | Available | Each line says what you do. With only **Media** and **Working directory** in the list, go to the next part |
| "This host is ready to build." | Available | The host is ready. On a new host, you see this after part 6 |

After a repair, click **Check this host**. The button reads the host again and also checks Hyper-V. If a check continues to fail, look for its name in [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

## 5. Do the initial configuration

Open **Settings** (Ctrl+7) and go through [Initial configuration](initial-configuration.md). For the first package, two items are necessary:

1. **Settings > This host**: click **Get the packaging tools**.
2. **Settings > Signing**: a certificate. For a test, click **Generate a test certificate**.

## 6. Prepare the OS media

The product builds a worker from your Windows media. It first makes a copy of each ISO that installs without a key press.

1. Put the MSIX Packaging Tool bundle and its licence file in `<workingDir>\Distro\Tools`.
2. Put the Windows installation ISO and the Features on Demand ISO in the folder of the release, for example `<workingDir>\_import\Windows11-25H2`.

These folders are closed to a normal Explorer window. Use an elevated prompt or an elevated PowerShell to copy the files.

=== "GUI"

    1. Click the **OS media** tab (Ctrl+5).
    2. Click **Look again**.
    3. Select the release in the list. The panel at the right shows its **Drop folder**. The button beside it opens the folder. A right-click on the release has **Open drop folder** too.
    4. Click **Scan and prepare…**. Do not close the application. Each ISO takes some minutes.

    ![The OS media screen: the list of the releases, and the panel of the selected release](images/os-media.png)

    | What you see | Meaning |
    |---|---|
    | **1 waiting** on the **OS media** tab | One release in the list is not **ready** yet. You put files in its folder, or prepared only one of its ISOs. An empty release folder does not count. The tab shows the count on all screens |
    | The state **not staged** | Nothing is prepared for this release |
    | The state **partway** | One of the two ISOs is prepared. The panel names the one that is missing |
    | The state **ready** | Both ISOs are prepared |
    | "Preparing media needs the ADK Deployment Tools (oscdimg), which are not installed…" | Apply host preparation again: it installs them. Then click **Look again** |

    **How you know that it worked:** the panel says "Installation media and capture driver both staged — ready to build a worker." On **Settings > This host**, click **Check this host**. **Result** says "This host is ready to build."

=== "CLI"

    The command line does not prepare media. Use the window.

See [Stage media](stage-media.md) for each file and where it comes from.

## 7. Build the first worker

=== "GUI"

    1. Click the **Workers** tab (Ctrl+4), then **Build a worker…** (Ctrl+N).
    2. Fill in the **Build a worker** window:

    | Field | What to enter the first time |
    |---|---|
    | **Windows release** | The release that you prepared |
    | **Edition** | Shows only when the ISO has more than one. Keep the default |
    | **Machine name** | `PKGMGR-` and a name, for example `PKGMGR-001`. 15 characters at most |
    | **Address (optional)** | Leave it empty. The box shows the address that the worker gets |
    | **Windows activation** | **KMS server** with the name of your server. Or **Not activated**, and tick the confirmation that your organization has a licence |
    | **Prerequisites** | **None** for the first worker |

    ![The Build a worker window with no media: Windows release, Machine name, Address, Windows activation and Prerequisites](images/first-build-worker.png)

    3. Click **Build image**. If something is in the way, the window shows it at the left of the button.

    A bar shows the steps. Hold the pointer on a segment to see its name. You can close the window: the build goes on. Click **Build a worker…** to see it again. Do not close the application.

=== "CLI"

    Close the application first. Then:

    ```
    AutomatedPackaging.Cli worker build PKGMGR-001 --medium Windows11-25H2 --kms-server kms.example.com
    ```

A build takes 30 to 60 minutes. Windows installs itself in the first half. A build runs twelve steps, and the bar has thirteen segments: segment 4, **Install Windows updates**, is for an update of a worker. It shows **Skipped**. [The steps of a build](build-image.md#the-steps-of-a-build) describes each step.

**How you know that it worked:**

- The **Build a worker** window shows each step with its time.
- The **Workers** screen has a card with the name of the worker and the state **Ready**.
- The counter **WORKERS FREE** shows `1/1`.

The worker is off. This is correct: a job starts it.

**If a step fails:**

1. Read the `AP-` code and the reason under the steps in the **Build a worker** window.
2. Find the step in [Building a worker image](troubleshooting.md#building-a-worker-image), and repair the cause. The most common one: the licence file of the packaging tool is missing.
3. On the **Workers** screen, click **Incomplete machines…**. A build that fails does not remove its machine.
4. Tick **I understand this permanently deletes the machine and its disks**, and click **Remove**.
5. Build the worker again. You can use the same name.

## 8. Make the first package

Use a small application for the first package. This example uses 7-Zip from the WinGet catalogue. It is free, its installer is an MSI, and it needs nothing else. The catalogue needs internet on the host. You can also use an MSI that you have.

=== "GUI"

    **Select the installer.**

    1. Click the **Build** tab (Ctrl+1).
    2. Click **From WinGet…**. For an MSI that you have, click **Select file…** (Ctrl+O), or drop the file on the page.
    3. The **From WinGet** window opens. Type `7zip.7zip` and click **Search**. Select the package.
    4. The list shows its installers. **Recommended** marks one. For this example, select the `x64` row with the type `wix`.
    5. Click **Use selected**. The service downloads the file and checks its SHA-256. The form then fills itself.

    ![Column 1 of the Build screen before you select an installer: Select file and From WinGet](images/first-build-empty.png)

    ![The From WinGet window: the box for a package ID or a name, and Search](images/first-winget.png)

    **Check the form.** For the first package, only **Signing** and **Must run on** can need a change:

    | Column | Field | For the first package |
    |---|---|---|
    | 1 | **From WinGet** | Shows the package and its signer. 7-Zip can say that the installer is not signed. Decide if you trust it |
    | 1 | **Installer folder** | Leave the tick off |
    | 1 | **Publisher**, **Name**, **Version** | Filled from the MSI. Keep them |
    | 1 | **Identity**, **Manifest publisher** | Information. The product makes them |
    | 2 | **Output** | **MSIX** |
    | 2 | **Must run on** | The target of your worker. A target without a worker is grey |
    | 2 | **Machine** | **Automatic** |
    | 2 | **Install mode** | **Silent** |
    | 2 | **Arguments** | `/qn` is filled in for an MSI. Keep it |
    | 2 | **Signing** | Your certificate, or the test certificate |
    | 2 | **Engine** | Information: "Built-in (experimental). Change the engine in Advanced." on a new installation |
    | 2 | **Recipe** | **None** |
    | 2 | **More**, **Logs** | Change nothing |
    | 3 | **Program to start** | **Automatic** |
    | 3 | **Prerequisites** | None |
    | 3 | **Internal** | Leave the tick off |

    **Build it.** Look at **BEFORE THE JOB STARTS**, at the bottom of column 3. **Check again** reads the state again. A red warning mark is a reason why **Build** is not available. An orange mark is a note. "Captures on …" names the image that the job uses. Click **Build** (Ctrl+Enter).

    **Follow the job.** The bar shows the steps. Click **Open in Jobs** to see the job and its log on the **Jobs** screen. Right-click the job there to see all that you can do with it.

=== "CLI"

    ```
    AutomatedPackaging.Cli certificates
    AutomatedPackaging.Cli check D:\Installers\7z2603-x64.msi --certificate-thumbprint <thumbprint>
    AutomatedPackaging.Cli convert D:\Installers\7z2603-x64.msi --certificate-thumbprint <thumbprint>
    ```

    The command shows the log while the job runs. Exit code 0 is built, 1 is refused, 2 is failed. The command line does not search WinGet: give it a file.

**How you know that it worked:**

- The Build screen says "Built `<file>` in `<folder>`.", and the job shows **Built** on the **Jobs** screen.
- The job ran the smoke test: it installed the signed package on a clean worker and started the application.
- The package is `<workingDir>\Packages\<PackageName>_<Version>.msix`. On the **Jobs** screen, **Open folder** opens the folder.

If the job fails, its detail on the **Jobs** screen shows the code, a headline, what to try, and **Copy diagnostic**. See [Running a job](troubleshooting.md#running-a-job). The starter allowance counts five packages: see [Licence](index.md#licence).

## 9. Install the package on a test machine

Use a computer or a virtual machine that is not the host and not a worker. Its Windows must agree with **Must run on**.

1. Copy the `.msix` file to the test machine.
2. If you signed with a test certificate, the test machine must trust it. Copy the public certificate, `%ProgramData%\AppVentiX\Automated Packaging\certificates\<thumbprint>.cer`, to the test machine. Use an elevated prompt on the host.
3. On the test machine, in an elevated PowerShell:

    ```powershell
    Import-Certificate -FilePath .\<thumbprint>.cer -CertStoreLocation Cert:\LocalMachine\TrustedPeople
    ```

4. As the user who uses the application:

    ```powershell
    Add-AppxPackage .\<PackageName>_<Version>.msix
    ```

**How you know that it worked:** 7-Zip File Manager is in the Start menu and starts. To remove the package, use **Settings > Apps** of Windows.

With a certificate from a public authority, steps 2 and 3 are not necessary. If Windows says that the publisher cannot be verified, the machine does not trust the certificate (`AP-VF-004`). The package itself is correct.

## 10. Add the first scheduled item

The Scheduler watches the WinGet catalogue, and builds each new version with the same settings.

=== "GUI"

    1. On the **Build** screen, with 7-Zip from **From WinGet…** in the form, click **Schedule…** beside **Build**.
    2. Read the warnings and the signer. Keep **Interval (hours)** and leave **Times of day** empty.
    3. Tick "I accept the licence and terms of the vendor…" and click **Save**.
    4. Open the **Scheduler** tab (Ctrl+2). The item is in the list, with **Next check**. **Check now** checks it at the next pass.
    5. To change the item, select it and click **Edit**. The **Edit** window has the schedule and all settings of the Build form. **Save** keeps them for the next job. The Build screen does not change.

    ![The Scheduler screen without items](images/first-scheduler-empty.png)

=== "CLI"

    ```
    AutomatedPackaging.Cli schedule add 7zip.7zip --installer-type msi --signing-profile <id> --accept-terms
    ```

    `certificates` gives the ID. `schedule change` changes an item.

**How you know that it worked:** after the check, **Last check** shows **Job added**, or **Up to date** when there is no newer version. See [Scheduler](scheduler.md).

## When something goes wrong

| What you see | Where to look |
|---|---|
| A tab is grey | **Settings > This host** |
| The service button in the status bar does not show **OK** | **Settings > Status**: the line that failed has the action under it. **Start** shows when the service is stopped |
| A job failed | The detail and the log of the job on the **Jobs** screen. **Open log file** shows the full log |
| You need help from AppVentiX | On the **Jobs** screen, right-click the job and click **Collect support information**. Without a job, use **Settings > Diagnostics**. Read the file before you send it: the product does not send it |
| An `AP-` code | [Error codes](error-codes.md) |
| A symptom | [Troubleshooting](troubleshooting.md) |

## Next steps

- [Signing](signing.md): replace the test certificate.
- [Export packages](export.md): copy each package to a share, for example for AppVentiX Central View.
- [Convert an installer](convert.md): EXE installers, interactive installs, AppGo and App Attach.
- [Recipes](recipes.md): keep what an application needs.
- [Prerequisites](prerequisites.md): runtimes outside the package.
- [Keep images current](maintain-images.md): update the worker, for example each month.
- [Back up, restore and move](backup-restore.md): make the first backup.
- [AI agents (MCP)](mcp.md): let an AI agent build packages.
