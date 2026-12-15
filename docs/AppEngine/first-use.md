# First use

This page takes you from a host without AppEngine to your first package. Do the parts in order. Each step has its text first, then its picture.

The pages for later are linked. You do not need them now.

!!! tip
    The steps are for the window (**GUI**). Where the command line can do a part too, there is a **CLI** tab.

## 1. Collect what you need

**The host.** This is the computer that runs AppEngine. Select a computer that you can restart. It must not do other important work, because host preparation changes Windows on it.

- Windows Pro, Enterprise, Education or Business. Windows Home has no Hyper-V.
- Virtualization (VT-x or AMD-V) is on in the firmware. No software can turn it on for you. To check it, open **Task Manager > Performance > CPU**: it shows **Virtualization: Enabled**.
- If the host is a virtual machine, **nested virtualization** is on for it, on the computer that runs it. Without it, no worker can start. On Hyper-V, run `(Get-VMProcessor <name>).ExposeVirtualizationExtensions` on that computer: it shows `True`.
- 16 GB of memory at least. A worker uses 8 GB of it while it runs.
- 60 GB of free disk space at least, for one worker. 200 GB is better.
- A local administrator account. The application always runs as administrator.
- Internet, for the downloads of the MSIX Packaging Tool and the Windows ADK.
- The .NET 10 Runtime (x64) and the ASP.NET Core 10 Runtime (x64). The installer stops without them. See [two runtimes](install.md#before-you-start-two-runtimes).

**The files that you supply.** Microsoft's files are not included with AppEngine. You supply them yourself:

- An installation ISO of a supported Windows release, for example Windows 11 25H2. AppEngine installs Windows on the worker from it. See [Supported Windows releases](requirements.md#supported-windows-releases).
- The Features on Demand ISO of the same release. For Windows 11, Microsoft calls it Languages and Optional Features. It is the only source of the capture driver, and the worker cannot make packages without that driver.
- The MSIX Packaging Tool. It is necessary also when you use the built-in engine.
- The licence file of the MSIX Packaging Tool. This is a second file. Without it, the tool installs on the worker but does not run.
- A Windows licence for the worker. The worker is a real Windows computer, so it needs its own licence.

On a host with internet, host preparation can download the MSIX Packaging Tool and its licence file from Microsoft. It does this only when you tick it on the **Media** page.

**A second computer with Windows 11.** You install the package there. Do not use the host or a worker: you want to see that the package works on a computer that did not make it.

[Requirements](requirements.md#what-you-supply) shows where you get each file. You can start with a different Windows release: see [Which release to start with](requirements.md#which-release-to-start-with).

## 2. Install AppEngine

=== "GUI"

    First install the two .NET runtimes. Then start `AppventiX-AppEngine-<version>.msi`. The installer has eight pages at a first installation.

    ### Welcome

    The installer tells you what it installs. Click **Next**.

    ![The installer: the Welcome page](images/fu-msi-welcome.png)

    ### End-User License Agreement

    1. Read the licence.
    2. Tick **I accept the terms in the License Agreement**. **Next** is then available.
    3. Click **Next**.

    ![The installer: the licence page](images/fu-msi-licence.png)

    ### Working directory

    The page is titled **Working directory**. Under the title, it shows: "For media, workers and packages. The program goes to Program Files." This folder is the **working directory**. It contains all large files: the Windows media, the disks of the workers, the jobs, the logs and your finished packages. AppEngine needs 60 GB there for one worker, and 200 GB is better. The program itself does not go there: it always goes to `C:\Program Files\AppventiX\AppEngine`.

    The label above the box is in bold: "Working directory. It holds tens of gigabytes, and you cannot change it later:". See [Select the working directory with care](install.md#select-the-working-directory-with-care).

    1. Enter a folder on a disk with much free space, for example `D:\AppEngine`. Do not use only a drive, such as `D:\`.
    2. Click **Next**.

    ![The installer: the folder page](images/fu-msi-folder.png)

    ### Improvement data

    The host can keep records that help AppventiX to make AppEngine better. **Off** keeps nothing. **Minimal** keeps how each job and each worker build ended, with codes and durations, and no application names. **All** also keeps the name and the version of each application that is not internal. The records stay on this host: AppEngine does not send them.

    Keep **Off** if you are not sure. You can change it later, on **Settings > Improvement data**. [Improvement data](settings.md#improvement-data) lists each item that a level keeps. Click **Next**.

    ![The installer: the Improvement data page](images/fu-msi-improvement.png)

    ### Product updates

    With **Check for updates** ticked, the host service asks AppventiX if a newer version is published. It asks when it starts, and then every 24 hours. It does not download or install anything. Leave the box ticked, or untick it, and click **Next**. You can change it later, on [Settings > Product updates](settings.md#product-updates).

    <!-- PICTURE fu-msi-updates.png: the Product updates page of the installer, with Check for updates ticked -->

    ### AI agents

    An AI agent is a program, such as Claude, that can build packages on this host for you. It is optional. The box gives your account access for that, and you can do it later on **Settings > AI agents (MCP)**. Leave the box as it is, and click **Next**. [AI agents (MCP)](mcp.md) has the details.

    ![The installer: the AI agents page](images/fu-msi-agents.png)

    ### Ready to install

    Click **Install**. When Windows asks for permission, click **Yes**. The installation takes about a minute. It also adds a Windows service, which runs your jobs. [What the installer does](install.md#what-the-installer-does) lists all changes.

    ![The installer: the Ready to install page](images/fu-msi-ready.png)

    ### Completed

    AppEngine is installed. Nothing runs on Hyper-V yet: that is part 4. The page has the box **Prepare this host now**. At a first installation, it is ticked.

    1. Leave **Prepare this host now** ticked.
    2. Click **Finish**.
    3. When Windows asks for permission, click **Yes**.

    Host preparation starts. Go to [part 4](#4-prepare-the-host). You start the application after host preparation.

    At an upgrade, the box is not ticked. A repair or a removal does not show it.

    <!-- PICTURE fu-msi-finish.png: the Completed page with the box Prepare this host now, ticked -->

    ![The installer: the Completed page](images/fu-msi-finish.png)

=== "CLI"

    In an elevated prompt:

    ```
    msiexec /i AppventiX-AppEngine-<version>.msi /qn ACCEPTEULA=1 WORKINGDIR=D:\AppEngine IMPROVEMENTDATA=Off
    ```

    An unattended installation shows no Completed page, and does not start host preparation. The application starts host preparation at its first start.

### After the installation

**How you know that it worked:** the Start menu has **AppEngine**.

If the installer stops, see [Install](install.md).

## 3. Start the application

=== "GUI"

    ### Open it

    In the Start menu, click **AppEngine**. When Windows asks for permission, click **Yes**: the application needs administrator rights to control Hyper-V. A small window shows the start.

    ![The start window](images/fu-start-splash.png)

    ### On a new host, host preparation starts at once

    The application keeps a record when host preparation applies its changes. On a host without this record, the application goes to **Settings > This host** and starts host preparation at once. You do not click a button. Go to [part 4](#4-prepare-the-host).

    If host preparation is open already, for example from the installer, the application does not start it a second time.

    ### If you close host preparation before Apply

    Nothing changes this computer, and the application asks you nothing. It checks this host and shows **Settings > This host**. The tabs **Build** and **Workers** are grey: they do not work before part 4. You see many lines that fail. This is correct, and part 4 repairs them. The service, at the bottom of the window, shows **OK** after part 4.

    The next start of the application opens host preparation again. Or click **Prepare this host…**: see [part 4](#4-prepare-the-host).

    **NEXT STEPS**, at the end of the list, is for after host preparation. Do not do these steps now.

    ![Settings, This host: the host is not ready to build](images/fu-start-this-host.png)

=== "CLI"

    ```
    AppEngine.Cli status
    ```

    The command line does not check the host. On a new host, the status is not OK. This is normal.

### The result of part 3

**How you know that it worked:** host preparation is open, on page 1. If you closed it, **Settings > This host** is open, and **Result** shows that this host is not ready to build. [The main window](index.md#the-main-window) describes the parts of the window.

## 4. Prepare the host

Host preparation makes this Windows computer ready: it turns on Hyper-V, makes a network for the workers, and closes the folders of AppEngine. It is a wizard with nine pages. You look at pages 1 to 7 and click **Next**. Nothing changes this computer before page 8, **Apply**, so you can close the wizard before that without a risk. Page 3, **Media**, asks what AppEngine must get. Apply then gets the software and prepares the Windows media too. Page 9, **Result**, shows if this host can build a worker.

=== "GUI"

    ### Open host preparation

    Host preparation opens by itself: from the Completed page of the installer, or at the first start of the application. If it is not open, start it yourself:

    1. Go to **Settings > This host**.
    2. The button is at the end of the card **HOST CHECKS**. Scroll down if you do not see it. Click **Prepare this host…**.

    ![The button Prepare this host, at the end of the card HOST CHECKS](images/fu-start-prepare-button.png)

    ### The bar at the top

    The bar at the top shows the nine pages. The top right corner shows, for example, "Step 1 of 9". A tick marks each page behind you. **This host** has its own mark:

    - A blue circular arrow: **Apply the changes** repairs what needs action.
    - An orange warning mark: something needs you.
    - After **Apply the changes**, a tick when nothing is left, or a red cross when a change failed. A blue circular arrow shows that the rest is done after the restart or the sign-in.

    ### Page 1: What this will change

    This page lists all that host preparation can change on this computer. It changes only what is necessary: for example, it leaves Hyper-V as it is when Hyper-V is already on. Read the list, and show it to your security team if they must know. On page 3, **Media**, you choose what to get. After the changes to this host, Apply downloads it, copies the ISO files and prepares them. [Prepare the host](prepare-host.md) has the details. Click **Next**.

    ![Host preparation, page 1: What this will change](images/fu-prep-1.png)

    ### Page 2: Working directory

    The page shows the folder that you selected in the installer. You cannot change it here. Below it are the folders for the media that you supply:

    - **`_import`** has one folder for each Windows release that AppEngine supports. A release has its own folder because each worker is built from the two ISOs of one release. Apply copies the ISO files of page 3 into the folder of their release.
    - **`Distro\Tools\MsixPackagingTool`** is for the MSIX Packaging Tool and its licence file. One copy is sufficient for all releases.

    The release decides where your packages can run. **Windows 11 25H2**, **24H2** or **22H2** is for packages for Windows 11. **Windows 10 22H2** is for packages that must run on Windows 10 and 11. **Server 2025** is for packages for Windows Server.

    AppEngine also makes folders that it fills itself. `Distro\OS` gets the prepared Windows media. `Workers` gets the disks of the workers. `jobs` gets the files of each job. `Packages` gets your finished packages, and `Logs` gets the logs. `Distro\Tools` gets one folder for each tool of this host: `WindowsSdk`, `PSF`, `AppGo`, `ArtifactSigning` and `ADK`. [What lives where](install.md#what-lives-where) lists them all.

    You do not copy files now. Apply puts the software and the ISO files of page 3 into these folders. Click **Next**.

    ![Host preparation, page 2: Working directory](images/fu-prep-2.png)

    ### Page 3: Media

    This page asks what AppEngine must get. Nothing is downloaded or copied on this page. **Apply the changes**, on page 8, does the work after the changes to this host. The page has two parts: **Software that AppEngine does not include** and **Windows releases**.

    ![Host preparation, page 3: Media, with the software rows and every release ready](images/fu-prep-media.png)
    <!-- PICTURE fu-prep-media.png: take again. Page 3 now has the row Azure Artifact Signing client tools (product CH-1707). Each tool has its own folder under Distro\Tools: MsixPackagingTool, WindowsSdk, PSF, AppGo, ArtifactSigning, ADK (product CH-1727) -->

    ### Tick the software

    Each row is a program that AppEngine does not include. A row shows **Required** or **Optional**, what Apply does, where the program comes from, and a **Licence terms** link. A required program that is not on this host shows a red **Action needed** in place of the green **Required**. This stays until you tick its download or add its files. The line at the bottom of the window shows each program that is left. A program that is on this host already shows its state and has no tick. The ticks start off.

    | Row | Required | What you do |
    |---|---|---|
    | **MSIX Packaging Tool** | Yes | Tick it. Apply downloads version 1.2024.405.0 and its licence file from Microsoft. Each worker gets this tool, also when your jobs use the built-in engine |
    | **Windows SDK tools (MakeAppx, SignTool, MakeCat)** | Yes | Tick it. Apply gets them from NuGet, and keeps only files signed by Microsoft |
    | **Windows ADK Deployment Tools** | Yes, to prepare ISO files | Tick it. Apply downloads and installs them. Without the tick, Apply leaves the ADK alone |
    | **Microsoft's Package Support Framework (PSF)** | Yes | Tick it. **Settings > Jobs** can select it in place of Tim Mangan's. A package then gets the launcher only, with no file redirection. It comes from NuGet, and AppEngine checks the SHA-256 of each file |
    | **Tim Mangan's Package Support Framework (PSF)** | Yes | Tick it. Each MSIX job puts this PSF in its package by default. It comes from GitHub, signed by TMurgent Technologies LLP |
    | **AppGo Capture Tool** | No: only for jobs that capture with it | When the AppventiX Management Console is on this host, jobs use its copy, and the row shows **Ready**. Else click **Add file…**, and select the file that AppventiX gave you. You can also add it later on **Settings > Media**. When jobs cannot use the console's copy, the row shows why |
    | **Azure Artifact Signing client tools** | No: only for jobs that sign with Azure Artifact Signing | Tick it if you sign with Azure. Apply gets them from NuGet, and keeps them only when each file is signed by Microsoft |

    Each tick is your agreement to that download, under the licence of its publisher. AppEngine records who agreed to each download, and when.

    On a host with no internet, some rows have **Copy link** and **Add file…**: the Windows SDK tools, both PSFs and the Azure client tools. Copy the address, download the file on another computer, and add it here. See [Prepare the host](prepare-host.md).

    **On a host with no internet,** download the two files of the MSIX Packaging Tool on another computer: [Stage media](stage-media.md#1-the-packaging-tool) shows where. Then click **Add files…** on its row, and select the package and the licence file. Hold Ctrl and click the second one. Apply copies them. **Remove** takes them off the page.

    ### The Windows ISO files

    A worker is a Windows computer that AppEngine builds itself. For that it needs two files of the same Windows release. The two files are ISOs. An ISO is one file that contains a full disc.

    - **The Windows ISO** installs Windows on the worker.
    - **The Features on Demand ISO** has the driver that records what an installer changes. For Windows 11, Microsoft calls it **Languages and Optional Features**. Windows 11 24H2 and 25H2 use the same one, and Windows Server 2025 uses that one too.

    You get both with a volume licence, in the Microsoft 365 admin center: **Billing > Your products > Volume licensing**. You need the role VL Administrator or Product download manager. If you do not have that page, ask the person who manages the licences of your organization.

    ### Add the ISO files

    1. Click **Add ISO files…**.
    2. Select the Windows ISO and the Features on Demand ISO. Hold Ctrl and click the second one. You can select the files of several releases at once.
    3. Wait. The page reads each file at once: it mounts the ISO and reads what it is. The name of the file does not count.

    A moving bar shows on the release and at the bottom of the window while a file is read. This can take a minute. **Next** waits until the file is read.

    The window shows the drives of the account that runs host preparation. If you have a separate administrator account, your network drive can be missing. Then type the path of the share as the file name, for example `\\server\share`.

    ![Host preparation, page 3: a file that is read, a Features on Demand ISO without a release, and a file that cannot be used. Next waits](images/fu-prep-media-reading.png)

    ### What the page shows

    The page sorts the files into releases. A release or a group shows a badge:

    | The page shows | Meaning | Do this |
    |---|---|---|
    | The release with **complete** | Its Windows ISO and its Features on Demand ISO are there. The Windows ISO line shows the edition and the build | Nothing |
    | The release with a red **Action needed** and a line that names the missing ISO | One of the two is there | Add the other one, or let it wait. Apply copies the one that is there, and **Settings > Media** shows the other as a next step |
    | **Features on Demand ISO without a release**, with **select a release** | A Features on Demand ISO shows only that it has the capture driver, not its release | Select the release in **For release**. When exactly one release waits for its Features on Demand ISO, the page selects that one. It does this also when it reads the Features on Demand ISO first |
    | **Not known yet**, with **reading** | The page reads the file now | Wait |
    | **Cannot be used**, with **wrong** | The file is not a Windows ISO or a Features on Demand ISO. Or its build has no capture driver, or AppEngine does not build its release | Do what the line tells you |
    | The release with **wrong** | Two Windows ISO files of one release | Remove one of them |

    **Remove** takes a file off the list. The file stays on the disk.

    ### If you do not have the ISO files yet

    Tick **I add the media later**. Then **Next** goes on without ISO files. The **Result** page names this step, and **Settings > Media** shows it with a mark. You add the media in [part 6](#6-prepare-the-windows-media).

    ![Host preparation, page 3: I add the media later is ticked](images/fu-prep-media-later.png)

    ### Go on

    **Next** goes on when one release is complete, or when **I add the media later** is ticked. When you run host preparation again, a release that is ready on this host counts too: the page shows it with a check. The bottom bar shows what Apply does, or what **Next** waits for. Click **Next**.

    After **Apply the changes** on page 8, you cannot change this page. To add media after that, use **Settings > Media** in the application, or run host preparation again.

    ### Page 4: The hypervisor

    The hypervisor is the part of Windows that runs virtual machines. AppEngine uses Microsoft Hyper-V. A worker is a virtual machine, and it is connected to an **internal switch**. That is a network inside this computer. A worker can talk to this host on it, but not to your network or the internet. So an installer that runs in a worker cannot reach your network. You can allow internet later: see [Internet for a worker](worker-internet.md).

    The page shows the settings of that network. You can type in the fields, but AppEngine uses only the defaults. **Leave each field as it is.**

    - **Hypervisor:** where the workers run. The only choice is **Microsoft Hyper-V**. Leave this.
    - **Virtual switch:** the name of the internal switch. Workers always use `PkgRobot-Internal`. Leave this. With a different name, host preparation makes a switch that no worker uses.
    - **Host address:** the address of this host on that switch. Workers may connect only to `172.31.7.1`. Leave this.
    - **Host port:** the port that the workers connect to, `8443`. The page does not keep a different value. Leave this.
    - **Managed name prefix:** the page shows `PKG-`, but AppEngine does not use this value. Leave this. The real prefix is `PKGMGR-`. AppEngine changes only virtual machines with that prefix. **You can change that one** on **Settings > Workers**, before you build the first worker.
    - **Worker folder:** where the disks of the workers go. They always go to the folder `Workers` in the working directory. Leave this. For a different disk, select a different working directory when you install.

    Click **Next**. If **Next** is not available, a field is empty or not valid: put the default back.

    <!-- PICTURE fu-prep-3.png: page 4, The hypervisor. Capture it again with the bar of nine steps -->

    ![Host preparation, page 4: The hypervisor](images/fu-prep-3.png)

    ### Page 5: This host

    AppEngine now checks this computer: Windows, Hyper-V, memory, disk space, folders, certificates and firewall. Each line is one check. The buttons above the list filter it:

    - **Needs action:** this stops AppEngine. Something must change.
    - **Worth knowing:** AppEngine can work, but look at it.
    - **Fine:** nothing to do.

    The page opens on **Needs action** when something needs action, and on **All** when nothing does.

    The last column shows who repairs a line:

    - **Fixed when you apply the changes**: page 8 does it.
    - **Restart first. Then apply the changes again.**: the line waits for Hyper-V, so you do nothing now. On a new host, the PowerShell module, the virtual switch and the host address show this.
    - **You can do this on step 3, Media, or later on Settings > Media.**: Apply does it when you add the media on page 3. On a new host, the **Media** line and a warning about the ADK show this. Such a line has a blue information mark: it is a next step, and needs no action.
    - **You must do this: the wizard cannot do it.**: read the line. It shows what you do.

    Repair the lines that need you first. For example, if **Hardware virtualisation** fails, host preparation does not turn on Hyper-V: go back to [part 1](#1-collect-what-you-need).

    **NEXT STEPS**, above the tables, lists what comes after host preparation, for example the Windows media. It leaves out what Apply does with the media of page 3. When Apply does all of them, **NEXT STEPS** is not there. It is not a fault, and you do nothing about it now. A filter button does not hide it.

    See [What happens to each line](prepare-host.md#what-happens-to-each-line). Click **Next**.

    <!-- PICTURE fu-prep-4.png: page 5, This host, on a new host. Capture it again with the bar of nine steps -->

    ![Host preparation, page 5: This host](images/fu-prep-4.png)

    ### Page 6: Accounts

    AppEngine uses this account to sign in to a worker and to run the capture there. The account is local to the worker: it does not exist on this host or in your domain. AppEngine makes the password when it builds the worker, and keeps it encrypted on this host. Normally, you never need to know or use this account.

    Leave **Account name** and **Generate it** as they are. A worker that you build in the window always gets the account `pkgbuilder` and a generated password, so a different choice here changes nothing. See [The account of a worker](prepare-host.md#the-account-of-a-worker). Click **Next**.

    <!-- PICTURE fu-prep-6.png: page 6, Accounts. Capture it again with the bar of nine steps -->

    ![Host preparation, page 6: Accounts](images/fu-prep-6.png)

    ### Page 7: The authority

    The authority is a private certificate authority of this host. Each worker gets a certificate from it, and uses that to prove who it is. So only workers of this host can connect to this host. It does not sign your packages, and your other computers do not trust it.

    It stays in the certificate store of this computer, and its key cannot be exported. It is valid for 20 years, and there is nothing to buy. An uninstall does not remove it: without it, the existing workers cannot connect after a new installation. Normally, you never touch it. See [The authority](prepare-host.md#the-authority).

    There is nothing to select on a new host. Click **Next**.

    <!-- PICTURE fu-prep-7.png: page 7, The authority. Capture it again with the bar of nine steps -->

    ![Host preparation, page 7: The authority](images/fu-prep-7.png)

    ### Page 8: Apply

    The page lists the changes that it makes. The last column shows which changes need a restart or a new sign-in. Under the changes, the table **Media** lists what Apply does with the media of page 3. Click **Apply the changes**. This takes some minutes.

    <!-- PICTURE fu-prep-8.png: page 8, Apply, before the run, with the table Media. Capture it again with the bar of nine steps -->

    ![Host preparation, page 8: Apply, before the run](images/fu-prep-8.png)

    ### The media rows

    After the changes to this host, Apply does the **Media** rows, one after the other. Each row shows a moving bar while it works. The media does not wait for a restart: it runs before you restart.

    1. Apply downloads each program that you ticked, and copies the files that you added. A program that is there already shows **Already on this host.**
    2. It copies the ISO files of each release into `_import\<release>` in the working directory.
    3. It prepares each complete release with **Scan and prepare**. This needs the ADK Deployment Tools. It takes some minutes for each release.

    **Scan and prepare** makes a copy of each ISO that a worker build can use. The copy of the Windows ISO starts without a key press, because nobody sits at the worker. From the Features on Demand ISO, it takes only the capture driver. Your own ISOs do not change.

    **Stop** stops the media. What is complete stays. A row that did not run shows **Not started. Settings > Media can do this later.** While the media runs, **Close** and **Restart now** wait.

    ![Host preparation, page 8: Apply while the media rows run, with Stop](images/fu-prep-apply-media.png)

    ### Restart

    When Hyper-V was off, the page asks for a restart. Windows can only start Hyper-V when it starts. The wizard keeps your media choices in the data folder.

    1. Save your other work.
    2. Click **Restart now**. It waits while the media runs.
    3. Click **Yes**.

    **SETTLED BY THE RESTART** lists the lines that wait only for it. They are not a fault.

    <!-- PICTURE fu-prep-restart.png: page 8 after the first run, Restart now. Capture it again with the bar of nine steps -->

    ![Host preparation: the changes are in place, and this machine has to restart](images/fu-prep-restart.png)

    ### Apply again

    Sign in to Windows. Host preparation opens by itself on page 8. It shows "The changes from before the restart are done. Apply checks the media that you chose." Now that Hyper-V is there, it can make the internal switch and its address.

    1. The other pages start from their defaults. If you changed an item there, set it again.
    2. Click **Apply the changes** again. It does not start by itself. What is done already is not done again. A release that was copied and prepared before the restart shows **Already on this host** at once.

    If the wizard cannot use your media choices, it opens on page 3, **Media**, and shows why. Add the media again there, or later on **Settings > Media**. A file that is not there any more after the restart is named, and its release waits for **Settings > Media**.

    ![Host preparation after the restart: Apply goes on with the media that you chose](images/fu-prep-continue-media.png)

    ### Apply is done

    The table shows what the wizard did. **Done** and **Did not take** count the media rows too. If the page shows "You must still do some things", read that list: each line shows what you do.

    **NEXT STEPS** leaves out what the media rows did. A media row that did not work shows what to do.

    If the page asks you to sign out, do that after the wizard. If you apply again before the sign-out, the page shows "This account is already in Hyper-V Administrators." This is not an error.

    Click **Next**.

    ### Page 9: Result

    This page is the end of host preparation. One sentence shows if this host can build a worker and run a job:

    - "This host can build a worker and run a job." The button is **Open AppEngine**. The bottom bar shows "Host preparation is done."
    - "This host cannot build a worker yet. Do the steps below first." The page shows each step that remains. When a step of the media remains, the button is **Open Settings > Media**. The bottom bar shows "Host preparation is done, but some steps remain."

    **What is ready** lists Hyper-V with the accounts and the authority, the MSIX Packaging Tool and the Windows SDK tools. Then it lists the Windows ADK Deployment Tools, the two PSFs and the Windows releases. Last are the optional programs: the AppGo Capture Tool and the Azure Artifact Signing client tools. An optional program that is not there does not stop the host.

    ![Host preparation, page 9: Result, this host can build a worker and run a job](images/fu-prep-result.png)

    ![Host preparation, page 9: Result after I add the media later, with Open Settings > Media](images/fu-prep-result-later.png)

    ### After the wizard

    The application reads its new settings only when it starts.

    1. Close the application, if it is open.
    2. If page 8 asked you to sign out, click **Close**. Sign out of Windows and sign in again: Windows reads your groups at sign-in. Then start **AppEngine** from the Start menu.
    3. If not, click **Open AppEngine** or **Open Settings > Media**. The application starts, and host preparation closes.

=== "CLI"

    In an elevated prompt:

    ```
    AppEngine.PrepareHost.exe --apply
    ```

    With exit code 3010, restart the host and run it again. With 3011, sign out and sign in. Before part 6, exit code 1 is normal: the output then lists "Next steps, before you build a worker:". `--apply` has no Media page: it installs the ADK Deployment Tools when their check fails, and gets no other media. See [Prepare the host](prepare-host.md).

### The result of part 4

**How you know that it worked:** the tabs **Build** and **Workers** are not grey. The service, at the bottom of the window, shows **OK**. It has no worker yet, so **Settings > Status** shows a warning on the **Workers** line. This is normal until part 7.

If a tab is still grey, look at **Settings > This host**. See [Is the host ready?](prepare-host.md#is-the-host-ready) and [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

![The main window after host preparation: all tabs are available](images/fu-unlocked.png)

### Look at the notifications

**Notifications** (the bell at the right of the top bar) has one message: "This host has no worker, so no job can run. Build a worker on the Workers screen." This is normal until part 7. Click the bell to read it.

![Notifications: this host has no worker](images/fu-bell.png)

### Look at the next steps

Click **Settings > This host**. When no step remains, **Result** shows "This host is ready to build.", and there is no list. When a step remains, for example after **I add the media later**, **Result** shows "This host is prepared. Do the next steps before you build a worker." **NEXT STEPS** then lists the work of part 6.

![Settings, This host: the host is prepared, and NEXT STEPS](images/fu-prepared.png)

## 5. Do the initial configuration

Two settings are necessary for the first package: the Windows SDK tools and a certificate. The others can wait: see [Initial configuration](initial-configuration.md).

### Get the Windows SDK tools

A worker makes the package, but this host checks, corrects and signs it. For that, it uses three small tools of the Windows SDK: `makeappx`, `signtool` and `makecat`. AppEngine does not contain them, so you download them once. It downloads them from Microsoft and checks their signature. If this host has no internet, see [The packaging tools of the host](signing.md#the-packaging-tools-of-the-host).

If you ticked **Windows SDK tools** on page 3 of host preparation, Apply got them, and the tools are there. Go to [Look at the tools](#look-at-the-tools).

1. Click the **Settings** tab.
2. In the list, click **Media**.
3. On the row **Windows SDK tools (MakeAppx, SignTool, MakeCat)**, click **Download**. A moving bar shows on the row while it downloads, and the other buttons wait.

![Settings, Media: the card SOFTWARE](images/media-software.png)

### Look at the tools

**How you know that it worked:** the row has a green mark and shows "Ready. Each file is signed by Microsoft." The result of the download is under the row, with its time.

![Settings, Media: each program ready](images/media-ready.png)
<!-- PICTURE media-ready.png: take again. Each tool has its own folder under Distro\Tools, and each row of Software has Open folder (product CH-1727) -->

### Make a test certificate

Windows installs an MSIX package only when it is signed, and only when the computer trusts the signature. For this first package, a **test certificate** is sufficient. AppEngine makes it, and it is free. The computer that gets the package must trust it first: you do that in part 9. An AppGo package does not need a certificate.

For packages that go to your users, a certificate that their computers already trust is recommended. A test certificate also works: the AppventiX Agent automatically installs the certificates in the `Certificates` folder of the Content Store. See [MSIX certificates](../admin-guide/msix-certificates/index.md).

If you already have a certificate for production, see [Signing](initial-configuration.md#6-signing) instead.

1. In the list, click **Signing**.
2. Keep the subject. Click **Generate a test certificate**.

![Settings, Signing](images/fu-signing.png)

### Look at the certificate

**How you know that it worked:** the card shows the new certificate. Remember the file after **Public certificate**: you copy it in part 9. It is not secret. The private key stays on this host. [A test certificate](signing.md#a-test-certificate) has the details.

![The card TEST CERTIFICATE with the result](images/fu-signing-cert.png)

## 6. Prepare the Windows media

**Did the Result page of host preparation show that a release is prepared? Then go to [part 7](#7-build-the-first-worker).** If you ticked **I add the media later**, or a step of the media remains, do the steps below on **Settings > Media**.

### Put the files in place

On **Settings > Media**, **Add ISO files…** in the card **Windows releases** copies ISO files into the folder of the selected release. On the row **MSIX Packaging Tool**, **Download** gets the tool from Microsoft, and **Add files…** copies its two files. [The Windows ISO files](#the-windows-iso-files) shows where you get them.

You can also copy the files yourself, with File Explorer. The folders are closed to other accounts, because AppEngine trusts what is in them.

1. Use an account that is an administrator of this host. Click **Continue** when Windows asks for permission to a folder.
2. Copy the two Windows ISOs to `_import\Windows11-25H2` in the working directory.
3. Copy the two files of the MSIX Packaging Tool to `Distro\Tools\MsixPackagingTool` in the working directory.

**Copy** the files, do not move them. A moved file can keep its old permissions, and the tabs can become grey again. If that happens, click **Prepare this host…** and apply.

### Scan and prepare

**Scan and prepare…** reads the two ISOs and makes a copy of each that a worker build can use. The copy of the Windows ISO starts without a key press, because nobody sits at the worker. From the Features on Demand ISO, AppEngine takes only the capture driver. Your own ISOs do not change. You do this one time for each release.

=== "GUI"

    1. Click the **Settings** tab, then **Media** in the list.
    2. In the card **Windows releases**, click **Look again**.
    3. Select **Windows11-25H2**.
    4. Click **Scan and prepare…**.

    ![Settings, Media: a release that waits for Scan and prepare](images/media-releases-waiting.png)

    ### Wait

    Each ISO takes some minutes. A moving bar and a line in the card show what AppEngine does. You can use the other tabs, but do not close the application.

=== "CLI"

    The command line does not prepare media. Use the window.

### The result of part 6

**How you know that it worked:** the state of the release is **ready**. See [What Settings > Media shows](stage-media.md#what-settings-media-shows) for the other states. When a file is missing, see [Stage media](stage-media.md).

![Settings, Media: the releases are ready](images/media-releases.png)

## 7. Build the first worker

A worker is a virtual machine with a clean Windows. AppEngine installs an application on it, records what the installer changes, and makes the package from that. After each job, AppEngine puts the worker back to its clean state, so one application never sees another.

You build a worker one time. Later you only update it: see [Keep images current](maintain-images.md).

=== "GUI"

    ### Open the window

    Click the **Workers** tab. Click **Build a worker…**.

    ![The Workers screen without workers](images/fu-workers.png)

    ### Fill it in

    Most fields are correct already. **Windows activation** is the one that you decide. **KMS server** activates Windows on the worker against the KMS server of your organization. The worker is not on your network, so AppEngine sends the request through this host. **Not activated** leaves Windows without activation, and it shows notifications. The worker can still make packages. With both, you need a Windows licence for the worker. See [Windows activation](build-image.md#windows-activation).

    1. **Windows release:** keep `Windows11-25H2`.
    2. **Edition:** keep the default.
    3. **Machine name:** the window suggests a name. For this guide, replace the part after `PKGMGR-` with `001`.
    4. **Address:** leave it empty. AppEngine selects a free address.
    5. **Windows activation:** click **KMS server** and type the name of your server. Without a KMS server, click **Not activated** and tick the confirmation.
    6. **Prerequisites:** leave **None**.
    7. Click **Build image**.

    ![The Build a worker window, filled in](images/fu-worker-form.png)

    ### Wait for the build

    A build takes 30 to 60 minutes. AppEngine makes the virtual machine and installs Windows on it. This is the longest part. Then it installs the packaging tool and its agent, and turns off what disturbs a capture. At the end, it makes some empty captures, to learn what Windows changes by itself. It saves this clean state and turns the worker off.

    A bar shows the steps. Step 4 shows **Skipped**: this is correct, it is only for an update. You can close this window, but do not close the application. [The steps of a build](build-image.md#the-steps-of-a-build) describes each step.

=== "CLI"

    Close the application. Then, in an elevated prompt:

    ```
    AppEngine.Cli worker build PKGMGR-001 --medium Windows11-25H2 --kms-server kms.example.com
    ```

### The result of part 7

**How you know that it worked:** the worker shows **Ready** on the **Workers** screen. The service uses the first worker immediately. The worker is off: a job starts it.

If a step fails, see [When a build fails](build-image.md#when-a-build-fails).

## 8. Make the first package

This example uses 7-Zip. It is small and free, and its installer needs nothing else.

=== "GUI"

    ### Find 7-Zip

    WinGet is the public catalogue of applications of Microsoft. AppEngine searches it, downloads the installer and checks that the file is the one from the catalogue. If you have an MSI, you can click **Select file…** instead.

    1. Click the **Build** tab.
    2. Click **From WinGet…**.
    3. Type `7zip.7zip` and click **Search**.
    4. Select the package. Then select the `x64` installer of the type `wix`. That is an MSI, and an MSI installs without questions.
    5. Click **Use selected**.

    ![The From WinGet window](images/first-winget.png)

    ### Check the first column

    AppEngine reads the installer and fills in the fields. **Name** and **Publisher** are what Windows shows. From them, AppEngine makes the **identity** of the package. Windows uses the identity to see that a later package is an update, so it must not change.

    If there is a warning under **Name**, remove the version from the name, for example `7-Zip`. Keep the other fields. If AppEngine shows that the installer is not signed, decide if you trust it.

    ![Column 1 of the Build screen with the MSI of 7-Zip, after Select file. There is a warning under Name](images/fu-build-installer.png)

    ### Check the second column

    **Must run on** decides which worker makes the package. **Signing** is the certificate. **Silent** means that the installer runs without a window, so you do not have to click. All fields are in [Convert an installer](convert.md#set-up-the-job).

    1. **Must run on:** keep **Windows 11 only**.
    2. **Signing:** your test certificate.
    3. Change nothing else.

    ### Build

    Now AppEngine does the work. It starts the worker and runs the installer there. It records what the installer changes: files, registry and shortcuts. This is the **capture**. On this host, it makes the package from the capture and signs it. Then it puts the worker back to its clean state, installs the package and starts the application. This is the **smoke test**: the job is **Built** only if the application starts and continues to run. See [What the job does](convert.md#what-the-job-does).

    1. Look at **BEFORE THE JOB STARTS**. A red mark is a reason why you cannot build. An orange mark is a note.
    2. Click **Build**.
    3. The **Jobs** screen opens with the job selected. Follow the job there. **Notifications** also shows its state.

=== "CLI"

    ```
    AppEngine.Cli certificates
    AppEngine.Cli convert D:\Installers\7z2603-x64.msi --certificate-thumbprint <thumbprint>
    ```

    Exit code 0 means that the package is built. `convert` needs a file: it does not search WinGet.

### The result of part 8

**How you know that it worked:** the job shows **Built** on the **Jobs** screen. **Open package folder** opens File Explorer with your `.msix` file selected.

If the job fails, the **Jobs** screen shows why and what to try. See [Running a job](troubleshooting.md#running-a-job). Without a licence, AppEngine is the Free edition, and 7-Zip is now one of your three active applications: see [Editions](editions.md).

## 9. Install the package on a test machine

Use a different computer with Windows 11. An MSIX package installs for one user, and Windows keeps its files apart from other applications. Before that, the computer must trust the certificate. Only an administrator can say that, so step 3 and step 4 use two different windows.

1. Copy the `.msix` file to it.
2. Copy the `.cer` file of the test certificate to it. Its folder on the host is `C:\ProgramData\AppventiX\AppEngine\certificates`. Use PowerShell as administrator.
3. On the test machine, open PowerShell as administrator. Trust the certificate:

    ```powershell
    Import-Certificate -FilePath .\<thumbprint>.cer -CertStoreLocation Cert:\LocalMachine\TrustedPeople
    ```

4. Open PowerShell as the user. Install the package:

    ```powershell
    Add-AppxPackage .\<package>.msix
    ```

**How you know that it worked:** 7-Zip File Manager is in the Start menu and starts. To remove the package, use **Settings > Apps** of Windows.

With a certificate from a public authority, skip steps 2 and 3. Skip them also on a machine where the AppventiX Agent installs the certificate. If Windows tells you that it cannot verify the publisher, the computer does not trust the certificate: see [A test certificate](signing.md#a-test-certificate).

## 10. Add the first scheduled item

Optional. The Scheduler looks for new versions of an application in WinGet. When there is a new version, the service downloads its installer, checks it and makes the package with the same settings as your build. The name and the identity stay the same, so Windows sees the new package as an update. When something is different from before, for example the signer, the Scheduler holds the version until you decide: see [When a version is held](scheduler.md#when-a-version-is-held).

=== "GUI"

    Each automatic build accepts the licence terms of the vendor, so the window asks you for that one time. Keep the interval.

    1. On the **Build** screen, select 7-Zip again with **From WinGet…**.
    2. Click **Schedule…**.
    3. Tick the box to accept the licence of the vendor.
    4. Click **Save**.
    5. Click the **Scheduler** tab. The item is in the list.

    ![The Scheduler screen, before you add an item](images/first-scheduler-empty.png)

=== "CLI"

    ```
    AppEngine.Cli schedule add 7zip.7zip --installer-type msi --signing-profile <id> --accept-terms
    ```

### The result of part 10

**How you know that it worked:** the item shows its **Next check**. See [Scheduler](scheduler.md).

## Next steps

- [Initial configuration](initial-configuration.md): the other settings.
- [Signing](signing.md): replace the test certificate.
- [Export packages](export.md): copy each package to a share.
- [Convert an installer](convert.md): EXE installers, AppGo and App Attach.
- [Recipes](recipes.md): keep what an application needs.
- [Prerequisites](prerequisites.md): runtimes outside the package.
- [Keep images current](maintain-images.md): update the worker, for example each month.
- [Back up, restore and move](backup-restore.md): make the first backup.
- [AI agents (MCP)](mcp.md): let an AI agent build packages.

When something goes wrong, go to [Troubleshooting](troubleshooting.md). For an `AP-` code, go to [Error codes](error-codes.md).
