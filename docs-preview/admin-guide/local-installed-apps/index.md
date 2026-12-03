# Local Installed Apps

Local Installed Apps is new in AppventiX 6.0. The AppventiX Agent installs MSI and EXE installers silently on a machine, either for the machine itself or for user groups. When the task for an application no longer applies, the agent uninstalls it again.

You manage these installers in the same place as your App-V, MSIX and AppGo packages. In **App Delivery**, an MSI or EXE installer on a content store gets an **Install** button instead of **Publish**.

![App Delivery with App-V, MSIX, AppGo and Local Installed Apps](local-installed-apps-01.png)

## How it works

1. You enable local installed application management for a machine group in the agent settings.
2. You put an installer on a content store: import it from a file, or import it from a catalog (winget, Evergreen or Chocolatey).
3. You create an installation task for the installer in **App Delivery**. The task says how the application is installed, which machine groups and user groups it applies to, and how the agent detects that it is already installed.
4. The agent installs the application as SYSTEM, in the background, without a window.
5. When the installer leaves the content store, or no installation task applies to a machine anymore, the agent uninstalls the application (see [Uninstall](#uninstall)).

An installation task only runs on machines of the machine groups listed in the task that have local installed application management enabled in their agent settings.

## Enable Local Installed Apps for a machine group

Local Installed Apps is off by default. You enable it per machine group in the agent settings. Until you do, installers (.msi, .exe) cannot be imported with **Import from File**, and the catalog import is not available.

1. Open the agent settings of the machine group.
2. On the **General settings** tab, open the **Local Apps** tab.
3. Select **Enable local installed application management**.

The other **Local Apps** settings in the agent settings are described in [Local Installed Apps settings](../settings-local-installed-apps/index.md). The agent settings window is described in [Machine groups and agent settings](../settings-machine-groups-agent/index.md). The most important ones:

| Setting | Description |
|---|---|
| **Copy the installer to the machine before it is installed** | Enabled by default. The agent copies the installer from the content store to a protected folder on the machine, checks that it is the file the installation task was made for (SHA-256) and starts it from there. When disabled, the installer is checked and then started directly from the network share, which only works when the agent reaches the share with the machine account. The installer is always copied first for Azure Blob storage and when the agents use a specified account for the share. |
| **Keep the local copy of the installer after the installation** | Disabled by default. Enable it for Windows Installer packages that need their source for a repair. The copy stays in `C:\ProgramData\AppVentiX-Agent\LocalApps\Cache`. |
| **Show on-demand applications in the self-service window** | Enabled by default. Applications with an on-demand installation task are offered to the assigned users in the self-service window. |
| **Installation timeout (minutes)** | Default 60. An installer that has not finished by then is ended and the attempt counts as failed. An installation task can have its own timeout. |
| **Maximum installation attempts** | Default 3. After that, the application is not tried again on that machine until the installation task is changed in the Management Console. |
| **Install applications for the user at logon** | Enabled by default. Applications of automatic installation tasks assigned to a user group of the user are installed at logon, after Workspace Control and the App-V, MSIX and AppGo publishing. Progress shows in the refresh progress window. |
| **Install applications at a workspace refresh** | Enabled by default. The same check runs when the user refreshes the workspace, so a new application or version is installed without a logoff. |
| **Install machine scoped applications at machine start and when the refresh cycle runs** | Enabled by default. Machine scoped tasks are installed in the cache management part of the refresh cycle. An application that is already on the machine is skipped. The task priority decides the order. |
| **Automatically uninstall applications that left the content store or have no installation task** | Enabled by default. See [Uninstall](#uninstall). |

## Import an installer

There are two ways to get an installer onto a content store.

### Import from File

Use **Import from File** to import an MSI or EXE installer from your computer into a folder of its own on a content store. The same button imports .appv, .msix and .appgo files.

### Import from Catalog

Use **Import from Store** in the ribbon to import installers from the application catalogs (MSI and EXE for Local Installed Apps). See [Import wizard](../import-wizard/index.md) for the wizard itself. The catalog import is only available when Local Installed Apps is enabled for at least one machine group.

On the **Search the catalogs** tab:

1. Type at least two characters of the application name in **Application name:**.
2. Select the catalogs to search and click **Search**.
3. Select an application in the results. The list shows the catalog, application, publisher, latest version, package ID, whether it is on the content store, and a description.
4. If the application has more than one installer, choose one in **Installer:**.
5. Click **Import**.

The catalogs:

| Catalog | Description |
|---|---|
| **winget** | The Windows Package Manager community repository (Microsoft). Gives the download address, a SHA-256 checksum and the silent switches. |
| **Evergreen** | Evergreen (stealthpuppy.com): the current installers straight from the vendor. Often without a checksum. The silent switches are read from the installer. |
| **Chocolatey** | The Chocolatey community repository. A Chocolatey package is an installation script. The Management Console never runs it: it only reads the download address, checksum and silent arguments from it, and that does not work for every package. Click **Read the package** to download the package to your computer and look up its installer. |

Before the import:

- When the catalog gives a SHA-256 checksum, the download is compared with it before anything is copied to the content store.
- When the catalog has no checksum for the file, the download cannot be compared with anything. Only import it when you trust the download address.
- A Windows Installer file is installed with `/qn /norestart`. For an EXE, the silent arguments of the catalog are shown. When the catalog names none, they are read from the installer itself when it is a known installer type.
- An installer that installs per user is flagged. The agents install as SYSTEM, so use such an installer only when the vendor documents a machine-wide installation with it.

When the import is finished, the installer is listed in **App Delivery** after you close the wizard window. Click **Install** there to create its installation task. The installation arguments and the detection rule are filled in and can be checked in the task.

### Check for newer versions

The **Imported applications** tab lists the installers on the content stores that were imported from a catalog, with the imported version and the latest version the catalog has.

1. Click **Check again**.
2. Select an application that has a newer version.
3. Click **Get the new version...**.

The application is shown on the search tab with the installers of its latest version, ready to import. The version that is on the content store stays, and its installation tasks are not changed. The new version is imported next to it.

## Create an installation task

Click **Install** for an installer in **App Delivery**. The **Installation task** window opens. Click **Save installation task** when you are done.

### General

| Setting | Description |
|---|---|
| **Application name:** | The name of the application. |
| **Change icon...** | Pick an .exe, .ico or .png. The icon is shown in App Delivery and on the self-service tile. |
| **Version:** | The version this installer installs. The agent compares it with the version it finds on the machine. |
| **Publisher:** | The publisher of the application. |
| **Description:** | Shown to the user on the tile of the application in the self-service window (on-demand installation). |
| **Application ID:** | Identifies the application on the machines. Every version of the same application must have the same application ID, so the agent knows that a newer version replaces the older one. For an MSI this is its upgrade code. Use letters, digits, `-`, `_` and `.`. On a machine where several tasks for the same application ID apply, the highest version is installed. |
| **Read the installer again** | Reads the installer from the content store again. Use this after the installer file was replaced: the task is only executed for the exact file it was made for. |

The window shows the installer type, size and its SHA-256 checksum. The agents refuse a file that is not the one the task was made for. If the installer file was changed after the task was made, click **Read the installer again** and save the task.

### Deployment

Under **How is the application installed?**, choose one of three options:

| Option | Description |
|---|---|
| **Automatically on the machine** | Installed when the machine starts and whenever the cache management part of the refresh cycle runs. No user has to be logged on. |
| **Automatically for user groups** | Installed on the machine when a member of the user groups below logs on or refreshes the workspace. The progress is shown in the refresh progress window. |
| **On demand, from the self-service window** | Offered as a tile in the self-service window to the members of the user groups below. The user installs it with one click. |

Other settings on this tab:

| Setting | Description |
|---|---|
| **Priority:** | Automatic installations run in this order, the lowest number first (default 100). Give an application that others need a lower number. |
| User groups | Use **Add group...**, **Add Everyone** and **Remove** to manage the user groups. The list is not used for a machine installation. |
| Machine groups | Use **Add...** and **Remove** to manage the machine groups the task applies to. |

The shortcuts of a local installed application can also be managed with Workspace Control (a Shortcuts user setting).

### Installation

| Setting | Description |
|---|---|
| **Silent arguments:** | The arguments that make the installer run without any window. The installation runs in the background as SYSTEM: an installer that asks a question never finishes. For an MSI, `/qn` installs without a window and `/norestart` never restarts the machine. You can add properties or a transform, for example `TRANSFORMS=settings.mst ALLUSERS=1`. A verbose log is written on the machine automatically. |
| **Command:** | A preview of the command the agent runs. |
| **Success exit codes:** | Default `0,3010,1641`. The codes 3010 and 1641 mean: installed, restart needed. The agent never restarts the machine. |
| **Timeout (minutes):** | 0 means the timeout of the agent settings (default 60 minutes). |
| **The installer needs the other files in its folder (the folder belongs to this installer)** | The whole folder, with its subfolders, is copied to the machine before the installation (for example setup.exe with data files, or an MSI with a transform or cabinet files). Other .msi and .exe files in that folder are then treated as files of this installer and are no longer listed in App Delivery. Not available when the installer lies in the root of the content store: put an installer that needs other files in a folder of its own. |

If the installer technology is not recognized, no silent arguments are filled in. Enter the arguments the vendor documents for a silent installation (often `/S`, `/silent`, `/quiet` or `/qn`). Without them the installer waits for input that nobody can give and is ended at the timeout. If you save a task without silent arguments, the window warns you first.

### Detection

The agent uses the detection rule to tell that the application is already on a machine. It checks before an installation (found means nothing is installed) and again afterwards (not found means the installation counts as failed).

Choose a method in **Detect by:**

| Method | Description |
|---|---|
| **MSI product code** | Enter the **Product code:** of the MSI, for example `{23170F69-40C1-2702-2401-000001000000}`. Every version of a product normally has its own product code. |
| **Installed programs entry (name)** | Enter the **Program name:** as Windows shows it under Installed apps. `*` and `?` are wildcards: `Notepad++*` also matches `Notepad++ (64-bit x64)`. |
| **File or folder** | Enter a path on the machine, for example `%ProgramFiles%\7-Zip\7zFM.exe`. Environment variables of the machine are allowed. For a file, the file version is compared with the version below. |
| **Registry key or value** | Enter a **Registry key:** below HKEY_LOCAL_MACHINE, for example `HKLM\SOFTWARE\Vendor\Product`. The 64-bit and the 32-bit view are both checked. An empty **Value name:** means the key only has to exist. An empty **Data:** means the value only has to exist; a version number is compared as a version (at least this version). |
| **Script (exit code 0 = installed)** | Choose **PowerShell** or **CMD** in **Detection script:** and click **Edit script...**. |

The **Version:** list sets how the version is compared: **At least this version**, **Exactly this version** or **Any version**. An empty version box means the version of the General tab.

### Uninstall

| Setting | Description |
|---|---|
| **Uninstall the application automatically when it is no longer deployed** | Selected by default. When the installer is removed from the content store, or no installation task applies to a machine anymore, the agent uninstalls the application there. |
| **Uninstall command:** | Empty means automatic. Only fill this in when the automatic command does not work for this application. |
| **Arguments:** | The arguments for the uninstall command. Empty means automatic: for an MSI, `msiexec /x {product code} /qn /norestart`. For other installers, the agent uses the uninstall command the application registers in Windows when it is installed. When that command is not silent, enter a command with its silent arguments here. |

The agent only uninstalls when **Automatically uninstall applications that left the content store or have no installation task** is enabled in the agent settings of the machine group. It never uninstalls while a newer version is in the content store, and only an application that AppventiX installed itself. An application that was already on the machine is never removed.

The Management Console does not remove a local installed application from a machine itself. The agent uninstalls it when its installation task or its installer is removed, with the agent setting above enabled.

### In use

An installer usually fails while the application it replaces is running. On this tab you name the processes of the application.

| Setting | Description |
|---|---|
| **Processes to check:** | One process name per line, for example `notepad++.exe`. Leave empty to never ask. |
| **The user may postpone the installation** | Selected by default. |
| **Maximum number of times:** | 0 means no limit. After the last time the user can only close the application. |

Without processes the installation is simply tried. When it fails because the application is in use, the agent logs that.

### Scripts

Optional PowerShell or CMD scripts that the agent runs around the installer, on the machine as SYSTEM. Use them for what the installer does not do itself: a license file, a registry setting, removing a desktop shortcut.

| Setting | Description |
|---|---|
| **Before the installation (pre-install script)** | Choose the script language, click **Edit script...** to enter the script and **Remove** to delete it. With **Install the application also when this script fails** cleared (the default), the installer is not started when the script does not end with exit code 0, and the attempt counts as failed. |
| **After a successful installation (post-install script)** | The same options, run after a successful installation. |

In the scripts, these environment variables are available: `APPVENTIX_APPNAME`, `APPVENTIX_APPVERSION`, `APPVENTIX_APPID`, `APPVENTIX_INSTALLER` (the installer on the machine), `APPVENTIX_INSTALLERFOLDER` and, in the post-install script, `APPVENTIX_EXITCODE`. The result of a script is written to the AppventiX Agent event log (source LocalInstalled).

## On-demand installation

To make an application on demand, choose **On demand, from the self-service window** on the **Deployment** tab and add the user groups. The application is listed as a tile in the self-service window with its icon, name and **Description:**, and the user installs it with one click. See [Self-service](../self-service/index.md).

The agent setting **Show on-demand applications in the self-service window** must be enabled for the machine group. When it is disabled, on-demand applications are not offered on the machines of that group.

## When the application is in use

When an application in the **Processes to check:** list is running at the moment a new version has to be installed for a user, the user is asked to close the application or to postpone the installation. This happens at logon and at a workspace refresh.

The user sees an **Application update** window with the text "{application} is ready to be installed" and the running processes. The user chooses:

- **Close application and install**: the application is closed and the installation continues.
- **Postpone**: only offered when the task allows it. The installation is offered again the next time the user logs on or refreshes the workspace. The window shows how many times the user can still postpone. When the limit is reached, the user can only close the application.

Without a choice, the window closes after a countdown. When postponing is allowed, the installation is then postponed.
## Reports and inventory

Three places show what AppventiX installed where.

**Installed applications report.** Enable **Enable installed applications report** in the agent settings of the machine group (**Inventory & Report** tab, only shown when local installed application management is enabled). The agent then reports which applications are installed on the machine. The report **Installed applications** (**Report** button in the Management Console) shows on which machines an application is installed. The agent writes the list after an installation and at least once a day.

In **Include:**, choose what the report lists:

- **Installed by AppventiX only**: the applications the agent installed with an installation task (the default).
- **All installed applications**: every application in the installed programs list of Windows, with a mark on the ones AppventiX installed.

**Machine inventory.** The machine inventory shows the local installed applications (the eye icon in the Management Console). There is no user inventory for them, because they are installed for the whole machine.

**Agent GUI.** The **Local Apps** tab of the Agent GUI lists the applications installed on this machine by AppventiX, with the columns **Application**, **Version**, **Publisher**, **State**, **Installed by**, **Installed on**, **Details** and **Installer**. The state is **Installed by AppventiX**, **Installation failed** or **Already on the machine (not installed by AppventiX)**. Click **Refresh** to read the list again from the AppventiX Agent service.
