# Settings

The **Settings** tab (Ctrl+6) has its pages in six groups, in a list at the left. One group is open at a time. Click a heading to open its group and its first page. The Up and Down arrow keys go through the pages of all groups. A closed group shows the warning mark when one of its pages has it. **Find a setting**, above the list, finds a setting by a word, and shows only the pages that have it. Empty the box to see all pages again. The blue question marks at the right of a page explain the page, its cards and its fields: point to one, or press Tab to it. The tab opens on **Status** when no page has the warning mark, else on the first page that has it. A link from another screen, for example the **Licence** button, opens its own page. Settings are set in the application window. The command line uses them, and cannot change them. The exclusion list, the installer repair rules and the improvement data level are the exceptions: the command line can change them too. See [Exclusions](#exclusions) and [Installer repair rules](#installer-repair-rules).

| Group | Page | What it contains |
|---|---|---|
| **General** | **Status** | The state of the service and of this host. See [Status](#status) |
|  | **Product updates** | **Check for product updates**, in the card **Update check**. See [Product updates](#product-updates) |
|  | **Improvement data** | **Off**, **Minimal** or **All**. See [Improvement data](#improvement-data) |
|  | **Appearance** | **Follow Windows**, **Light** or **Dark**, and the keyboard shortcuts of the window |
| **Setup** | **Host preparation** | The card **Host checks**, with **Check this host** and **Prepare this host…** |
|  | **Media** | The software that AppEngine does not ship, and the Windows releases: see [Media](#media) |
|  | **Folders** | The finished packages folder, the working directory, the data folder, and **Housekeeping** |
|  | **Licence** | The licence state, the edition, its use against the limits and the installation ID. **Install licence…** installs a licence file. See [Licence](#licence) |
| **Build** | **Jobs** | The defaults of each new job: the conversion engine and the AppGo files. See [Jobs](#jobs) |
|  | **Signing** | Signing certificates, a test certificate, Azure Artifact Signing profiles, and the timestamp servers. See [Signing](signing.md) |
|  | **Recipes** | The recipes of this host, and the kept recipes of the jobs that succeeded. See [Recipes](recipes.md) |
|  | **Exclusions** | What a capture leaves out of a package, layer by layer, and the installer repair rules. See [Exclusions](#exclusions) |
|  | **Export** | The list of export locations, **After an export**, and **Time limit for an export**. See [Export packages](export.md) |
| **Workers** | **Workers** | The managed name prefix, the size of a new worker, and the worker internet. See [Workers](#workers) |
| **Integrations** | **AI agents (MCP)** | How to connect an MCP client, its [members](#members-of-appventix-appengine-operators), and what an agent may do. See [AI agents (MCP)](mcp.md) |
| **Support** | **Diagnostics** | **Collect support information**. See [Diagnostics](#diagnostics) |
|  | **Record steps** | Writes the steps that you do in the window to a file. See [Record steps](#record-steps) |
|  | **Configuration** | The configuration bundle, and **Backup**. See [Configuration bundle](#configuration-bundle) and [Back up, restore and move](backup-restore.md) |

## Host preparation

The application checks the host when it starts, when host preparation closes, and when you click **Check this host**. **Prepare this host…** starts host preparation. See [Prepare the host](prepare-host.md).

### Package Support Framework

Some applications write into their own installation folder. A package does not allow this. The Package Support Framework (PSF) puts a launcher in front of the programs of the application. With Tim Mangan's PSF, it also redirects such a write to a copy for each user.

Each MSIX job puts PSF in its package, unless the job or its recipe turns it off. An AppGo job does not use PSF.

AppEngine knows two PSFs, and ships neither of them:

- **Tim Mangan's PSF**, pinned at `v2026.11.14` from GitHub. This is the default. The package gets the launcher, and a fixup with the Visual C++ runtime that it loads when the application needs one. With `MFRFixup`, a write into the folder of the application goes to the copy of the user.
- **Microsoft's PSF**, `Microsoft.PackageSupportFramework` 1.0.240212.1 from NuGet, the last release of Microsoft. The package gets the launcher only, with no file redirection, until you set fixups by hand. A write into the folder of the package then fails, as without PSF.

Both are required media. A job needs its PSF. That is the PSF that **Settings > Jobs** selects, unless the job or its recipe selects the other one.

1. On **Settings > Media**, on the row of each PSF, click **Download**. Host preparation ticks both on its Media step.
2. On **Settings > Jobs**, select the PSF for jobs, if you want Microsoft's PSF. See [Jobs](#jobs). To select the other PSF for one job, use **PSF for this job** in **Advanced**, `--psf-kind` on the command line, or `psfKind` in a recipe. See [Advanced settings](convert.md#advanced-settings).
3. To set fixups, arguments or scripts yourself, see [Set the PSF of an application by hand](convert.md#set-the-psf-of-an-application-by-hand).
4. To make a package without PSF, select **Off** in **PSF for this job** in the **Advanced** settings of the job. On the command line, give `--no-psf` to `convert`. In a recipe, set `"psf": false`.

The files of Microsoft's PSF are not signed. AppEngine keeps them only when the NuGet package and each file have the SHA-256 that AppEngine records. The pinned release of Tim Mangan's PSF is not signed, so AppEngine keeps its files by their SHA-256 too. Any other release must be signed by TMurgent Technologies LLP. Each runtime file must be signed by Microsoft. Before each job with PSF, it checks the files of the PSF of the job again. Without them, this is a fault of the host, not of the job. The job waits in the queue, with `AP-PK-011`, and keeps its place. The **Jobs** screen shows "Waiting:", the PSF and the code. When you download the PSF, the queue checks again every 30 seconds, and the job starts. The Scheduler waits too. See [A job waits for the host](convert.md#a-job-waits-for-the-host). If the files change after the job started, the job fails with `AP-PK-011`. The **Status** page shows a red line while one of the two is missing.

Each PSF has its own folder: `<workingDir>\Distro\Tools\PSF\Microsoft` and `<workingDir>\Distro\Tools\PSF\TimMangan`. Put nothing else in `Distro\Tools\PSF`. After an update from an earlier version, click **Download** on both rows again: the folders now also contain the files for the fixups that you set by hand. Until then, a job waits in the queue (`AP-PK-011`).

Before version 1.0 the files of Tim Mangan's PSF were at the top of that folder. The rows of both PSFs on **Settings > Media** name such files. Move them into the folder `TimMangan`, or delete them and click **Download** on both rows.

A package gets the PSF files of the bitness that each program runs with. A .NET program that is built for any CPU runs as a 64-bit process on an x64 package, also when its file says 32-bit. It gets the 64-bit PSF. Every other program gets the PSF of its own file.

The smoke test checks the fixup. It reads the modules of the started application. The job log shows the fixup that it found. When the fixup did not load, the job shows a warning, and **Retry without PSF** on the **Jobs** screen builds the job again with PSF off. See [Retry without PSF](jobs.md#retry-without-psf). The record of the job shows which PSF AppEngine put in, and in how many programs. When the modules could not be read, the job log tells you.

After the download of Tim Mangan's PSF, AppEngine asks GitHub at start if the fork has published a newer release. Microsoft has published no release since 2024, so AppEngine does not ask for Microsoft's PSF. If it has, AppEngine downloads that release one time, in the background. It checks that TMurgent Technologies LLP signed each of the files, and it keeps nothing. AppEngine remembers the result for that release.

- **The files are signed.** A notification in **Notifications** (the bell at the right of the top bar) shows that the release is available. The card offers **Adopt** with the name of the release. Jobs continue to use your release until you adopt the new one. Adopt downloads the release again and runs the same checks.
- **The files are not signed.** No notification shows. **Settings > Media** shows one line: the release, the date of the release, and that it cannot be adopted. It has no **Adopt** button for that release. A newer release gets a new check.
- **Not now** hides the notification for that release. It comes again only for a newer release.
- **On a host with no internet**, the question gets no answer, and nothing shows.
- If **Adopt** refuses a release, AppEngine shows why, under **LAST ACTION** at the right of the section. It gives each reason one time, with the files under it. AppEngine keeps the release that you have, and it does not offer the refused release again.

## Media

**Settings > Media** has the software that AppEngine does not ship, and the Windows releases that workers are built from. It opens also on a host that is not prepared. Each button then shows what it waits for.

=== "GUI"

    The card **Software** has a row for each program: the MSIX Packaging Tool, the Windows SDK tools (MakeAppx, SignTool, MakeCat), the Windows ADK Deployment Tools, Microsoft's Package Support Framework (PSF), Tim Mangan's Package Support Framework (PSF), the AppGo Capture Tool, and the Azure Artifact Signing client tools. Each row shows if this host has the program, where it comes from, and its folder. Each program has its own folder under `<workingDir>\Distro\Tools`, and **Open folder** on its row opens it. The row of the ADK names the folder where the ADK is installed; before that, the folder for `adksetup.exe`.

    - **Download**, **Download again**, **Download and install** (the ADK) and **Check for a newer release** (Tim Mangan's PSF) go to the network only when you click them.
    - Each click shows its result under its row, with its time. **LAST ACTION** keeps the last three results.
    - While one download runs, its row shows a moving bar and **Cancel**. The other buttons wait.
    - AppEngine records each download that you click: your account, the time, the item and its version. The support information contains this record.
    - **Download** on the row of the Azure Artifact Signing client tools gets them from NuGet, as **Get the client tools** on **Settings > Signing** does. It keeps them only when each file is the file of the pinned version and is signed by Microsoft. **Open Signing** opens **Settings > Signing**, where the Azure profiles are.

    The card **Windows releases** has **Add ISO files…**, **Open drop folder**, **Look again**, **Scan and prepare…** and **Stop**: see [Stage media](stage-media.md). A line beside the buttons shows why one of them waits.

    While a release waits for its media, the **Media** row of the list shows a count, for example **2 waiting**, and **Notifications** has an entry with a **Media** button.

    **A host with no internet.** Four rows have **Copy link** and **Add file…**: the Windows SDK tools, both PSFs and the Azure Artifact Signing client tools. Tim Mangan's PSF has **Copy links** and **Add files…**. **Add file…** shows while the program is not on this host.

    1. Click **Copy link** on the row. A menu has a line for each address.
    2. Click the line of a file to copy its address. Or click **Copy all, with file names and SHA-256**.
    3. On a computer with internet, download each file. Then copy the files to this host.
    4. Click **Add file…** on the row, and select the files.

    AppEngine does the checks of a download on the files, with no network, and puts them in the same folder. When it refuses a file, the row shows why, and the folder does not change. Nothing is recorded as a download. Host preparation does the same on its Media step.

    | Row | Files to download |
    |---|---|
    | Windows SDK tools | `microsoft.windows.sdk.buildtools.10.0.28000.2705.nupkg` from NuGet. Each tool must be signed by Microsoft |
    | Microsoft's PSF | `microsoft.packagesupportframework.1.0.240212.1.nupkg` from NuGet. The text of **Copy all** gives the SHA-256 that AppEngine checks |
    | Tim Mangan's PSF | `ZipRelease.zip-v2026-11-14.zip` of release v2026.11.14 from GitHub, and `Microsoft.VCLibs.x64.14.00.Desktop.appx` and `Microsoft.VCLibs.x86.14.00.Desktop.appx` from Microsoft. The two packages give the Visual C++ runtime. When the folder has the runtime already, the release file is enough |
    | Azure Artifact Signing client tools | `microsoft.artifactsigning.client.1.0.128.nupkg` from NuGet |

    **The offline media kit** gets the files of all these rows at one time. **Save the offline download script…** and **Import media kit…** are below the rows. A row whose **Download** failed also shows **Save the offline download script…**.

    1. Click **Save the offline download script…**, and select a folder, for example on a USB drive. AppEngine saves `Save-AppEngineMediaKit.ps1` and `appengine-media.json` there.
    2. On a computer with internet access, run the script with Windows PowerShell 5.1 or later: `powershell.exe -ExecutionPolicy RemoteSigned -File .\Save-AppEngineMediaKit.ps1`. It downloads each file, compares each SHA-256 that the list gives, and writes `AppEngine-media-kit.zip`.
    3. Copy the zip file to this host. Click **Import media kit…** and select it.

    AppEngine checks the kit again with its own records, not with the list in the kit. It refuses the whole kit when a file is missing, a SHA-256 is not correct, or the zip file has another file or a folder. Then it does **Add file…** for each program that is not on this host, and each row shows its result. The kit also contains the MSIX Packaging Tool and its licence file. The Windows ISO files and the ADK are not in it.

    ![Settings, Media: the card SOFTWARE](images/media-software.png)

=== "CLI"

    The command line does not download software or prepare media. Use the window, or host preparation. For a host with no internet, the command line can save the offline download script and import the media kit: see [The offline media kit](command-line.md#the-offline-media-kit).

## Licence

**Settings > Licence** shows what this installation is licensed for. See [Editions](editions.md) for the limits of each edition.

=== "GUI"

    - The **state** of the licence, and who it is for and until when. A licence that ends, or that AppEngine cannot use, shows its code. AppEngine then works as the Free edition.
    - The **edition**: Free, Basic or Pro.
    - **Applications**: the applications that the licence counts, against its limit, with the lines bought. For example `187 of 250 (Pro 100 + 50 + 100)`. At 80 percent or more, the line is a warning, and **Notifications** has a notification (`AP-LC-013`). Click the count to open the counted applications: the name, the publisher, the days of the first and last package, and a status. In Basic and Pro, an application past the limit is orange: it gets new versions while the licence is valid. In Free, the window lists every application, and an application that is not active is red: it gets no new versions.
    - **Workers**: the jobs that run now, against the limit. For example `2 of 4 running (Pro 3 + 1)`.
    - **Workers built**, in Free and in the 30 days after a paid licence ends: for example `1 of 1`.
    - **Operations**, in Free and in those 30 days: one at a time on all workers.
    - The **installation ID**, with **Copy**. Send it when you order a licence.
    - **ACTIVE APPLICATIONS**, in Free: the applications with a package, and which of them get new versions. See [Active applications in Free](editions.md#active-applications-in-free).
    - **Install licence…** installs a licence file. A file for another installation (`AP-LC-008`), with no installation (`AP-LC-009`), for an edition that this version does not know (`AP-LC-015`), or with no end date (`AP-LC-018`) is not installed. The licence that you had stays.

=== "CLI"

    `status` shows the licence state and the installation ID in its Licence group. The command line does not install a licence: use the window.

## Product updates

AppEngine can tell you when AppventiX publishes a newer version. The setting is **Check for product updates**, in the card **Update check** on **Settings > Product updates**. It is on by default. The installer asks it first: see [Install](install.md).

When the check is on, the host service sends one request when it starts, and then one every 24 hours. After a request that gets no answer, it tries again in one hour. The request goes to an AppventiX address over HTTPS. The server sees the IP address of this host and the AppEngine version. AppEngine sends nothing else.

The request goes through the upstream proxy of **Settings > Worker internet**, when one is set. Without one, it uses the proxy settings of Windows for the account of the host service, not your own settings.

The application window does not send a request. It shows what the last check of the host service found.

=== "GUI"

    The card **Update check** shows what the last check found. **Settings > Status** shows it too, with the time of the check, on the line **Product updates**.

=== "CLI"

    `status` shows what the last check of the host service found, with the time of the check, on the line **Product updates**. The MCP tool `service_status` shows the same line. The command line does not send a request, and it does not change the setting.

The answer is the file `ae-releases.json`, which AppventiX signs with the key that also signs licences. The file names the newest release, and it can name a pre-release. AppEngine uses the file only when the signature is correct. It also refuses a file with a lower issue number than the last file that it used. Thus an old file cannot hide a security update.

- **A newer version is available.** A notification shows in **Notifications**. For a security update, it has a warning mark. Click **Download page…** or **Release notes…** to open the page in your browser.
- **The application does not download or install the update.** You download the MSI and install it yourself.
- **Not now** hides the notification of that version until the application starts again.
- **On a host with no internet**, the check gets no answer, and nothing shows. It tries again in one hour.
- **After an upgrade**, the card shows that the host service has not checked yet, until the host service of the new version checks.

The check is off, and the host service sends no request, when you untick **Check for product updates**. The host service reads the setting before each request, so the change applies at once. When you tick it again, the host service asks in less than one minute. It is also off in a build without an address for the update information: only a release of AppEngine sets the address. Then the box is not available, and the card shows why.

**Also show pre-releases** is off by default. A pre-release is a version that AppventiX publishes before its release, so that you can test it. It is the same build that later becomes the release. With the tick, the notification shows the highest version, and shows when it is a pre-release. When this host runs a pre-release, **Product updates** and **Status** show this. When that version becomes the release, they show "the newest".

![Settings, Product updates in a release: Check for product updates and Also show pre-releases](images/settings-product-updates.png)

**Check for updates** on the **Prerequisites** screen is a different check. It looks for newer prerequisites.

## Status

**Settings > Status** shows the state of the service and of this host. It changes nothing, except **Start**.

The page starts with **Needs attention**: one row for each entry of Settings that has the warning mark. A row gives the reason, and **Open** opens that entry. With no mark, it shows "Nothing needs attention: Settings shows no marks." The service is not in that list: its state is on this page. A missing PSF is in the list. Jobs need the PSF that **Settings > Jobs** selects, and its files can be missing or not usable. Then the **Host preparation** entry shows "This host is not ready to build" and that PSF. The **Media** entry starts with "Not ready" and shows each PSF that jobs cannot use, also the PSF that is not selected. Both entries and the **Settings** tab show the warning mark. Download the PSF on **Settings > Media**. The groups follow under **Everything else**.

<!-- PICTURE settings-status-attention.png, settings-status.png, ic-jobs.png, ic-workers.png and the picture of Improvement data: take again. The explanations are now behind question marks at the right -->
![Settings, Status: Needs attention with two entries](images/settings-status-attention.png)

The page has eight groups: Service, Versions, Connections, Environment, Packaging tools, Work, Licence and certificates, and Recent problems. A line that AppEngine judges is OK, Warning or Failed, with a mark and a word. A fact with nothing to judge, such as the account, has a neutral mark and no word. A line that needs action has the action under it. It works when the service is stopped: Windows gives the state.

After host preparation and before the first worker, the service shows **OK**, and the line **Workers** shows a warning. **Host checks** can show "Prepared, 2 next steps on Host preparation".

- **Versions** shows the version of the window, of the service, the database schema, .NET and **Agent for workers**. The last is the version of the agent file that AppEngine puts on a worker. If it differs from the window, repair AppEngine or install it again.
- **Work** shows the running and queued jobs, the free workers, **Images out of date** (the same judgement as the Workers screen: a required update is Failed, a recommended update is a Warning) and the **Next Scheduler check**.
- **Packaging tools** shows each tool that a job or an image build can use, with its version. These are the built-in engine, the MSIX Packaging Tool with its licence, and the AppGo Capture Tool. The others are the Package Support Framework, the Windows SDK tools and the ADK Deployment Tools. A tool that is not on this host is information only. A tool that is there and that a job refuses is a warning, with the reason. The AppGo Capture Tool shows its signer. A known unsigned build shows its file date and the start of its SHA-256. The line of the AppGo Capture Tool starts with where the file comes from: the AppventiX Management Console or the tools folder. The line under it gives the path of the file that jobs use. When the console has the tool and jobs do not use it, the line is a warning with the reason. MCP shows the source, not the path. The status reads the files, and runs no tool.
- **Recent problems** lists the newest failed jobs with their error code. MCP shows the job ID and the code only.

=== "GUI"

    - **Start** shows only when the service is stopped. It asks Windows to start the service.
    - **Refresh** reads the status again.
    - **Copy status** copies the text without names that identify your organisation or your host.
    - On the line **Host checks**, click **Open Host preparation** to see the checks.

    ![Settings, Status: the group Packaging tools](images/settings-status.png)

    The status bar at the bottom of the window has four buttons: the working directory (opens **Folders**), the service (opens **Status**), the licence (opens **Licence**) and the version (opens **Product updates**). The service shows OK, Starting, Problem, Different version, Not answering, Stopped or Not installed. The window reads it every 15 seconds. It shows "Not answering" after two misses in a row. **Notifications** announces once when the service goes bad, and once when it is well again. It does not speak at a normal start, or for a state that you caused with **Start**.

    The licence button shows "Licensed", or a short text: "Licence: 12 days left", "Licence: grace period", "Licence: expired", "Licence: clock is wrong", "Free edition" or "No licence". The tooltip has the whole sentence. The folder button and the version button show the folder and the number only; their tooltips show what they are.

=== "CLI"

    ```
    AppEngine.Cli status
    AppEngine.Cli status --json
    ```

    The exit code is 0 when the service is OK and no line failed, and 1 when it is not. A warning alone gives 0. The command shows "Not checked yet" for the host checks: only the window runs them.

## Members of AppventiX AppEngine Operators

On **Settings > AI agents (MCP)**, this card shows the accounts that can use this host through MCP. Each account has its name, its kind and its SID. When Windows does not know a SID, or a domain does not answer, the card tells you.

- **Name or SID** and **Add** add one account: a user, a domain group or an Entra account. The account must sign out of Windows and sign in again.
- **Remove** removes one member, after a question. An open session keeps its access until it signs out.

Add only accounts that you trust: the service that runs their jobs is an administrator. See [AI agents (MCP)](mcp.md).

## Appearance

The application follows the app mode of Windows by default. **Light** or **Dark** overrides it. The choice applies at once, and only for your account. Host preparation uses the same choice when it starts.

The card **Keyboard shortcuts** lists the shortcuts of the window. Ctrl+1 to Ctrl+6 open the tabs, from **Build** to **Settings**.

## Exclusions

An exclusion is a path that a capture leaves out of a package. **Settings > Exclusions** shows all the exclusions that a job uses, in layers:

| Layer | Where it comes from | What you can do |
|---|---|---|
| **Built-in rules** | AppEngine. `FL-001` to `FL-035` are for the packaging tool. `BI-001` and up are for the built-in engine | Read them. Each rule has a switch. Click the switch to turn the rule off on this host, and again to turn it on. `FL-001` and `FL-002` stay on, and their switch cannot change |
| **Rules of this host** | You | Add, change and remove rules. Export them to a file, and import them on a different host |
| **Image** | The calibration of the image, when it was built or updated | Read them. An **Update** of the image calibrates them again |
| **Job** | The **Additional exclusions** of the job, in its **Advanced** settings | Change them for each job |
| **Recipes** | One list: the recipe files of this host and the recipes that it kept of earlier jobs, with a detail pane. They are on **Settings > Recipes**. See [Recipes](recipes.md) | Read them, use one on Build, or save one as a file. Add a recipe with **Add recipe...** or the command line |

=== "GUI"

    Open **Settings > Exclusions**. The section reads the list again each time you open it.

=== "CLI"

    ```
    AppEngine.Cli exclusions list
    AppEngine.Cli exclusions list --json
    ```

    The list shows each built-in rule with its ID and its state: `on`, `off` or `always-on`. Then it shows the rules of this host with their IDs and notes. Then, for each image, it shows the set for the packaging tool and how many entries the built-in engine calibrated. Run the `exclusions` commands from an elevated prompt. They can run while the window is open.

An AI agent can read the list with the MCP tool `list_exclusions`. MCP cannot change the list. See [AI agents (MCP)](mcp.md).

### The image's calibration

The **Image** card shows the set of the selected image for the packaging tool. Below the set, a line shows how many entries the built-in engine calibrated on the image. The built-in engine leaves these entries out of each capture on that image. An image with no calibration of the built-in engine cannot run the built-in engine. An **Update** of the image calibrates it. You cannot change the sets of an image.

### Write a rule

Each rule has one path. It removes the path and everything below it. A rule has no wildcards. Write the rule in one of these forms:

- A full path, for example `C:\ProgramData\Vendor\Logs`.
- A path in the profile of the packaging account, for example `%USERPROFILE%\AppData\Local\Vendor`.
- A registry key, for example `HKLM\SOFTWARE\Vendor\Telemetry` or `HKCU\Software\Vendor`.
- A service, for example `SERVICE\VendorUpdate`.

Both engines use the same rules. AppEngine gives each engine the rule in the form that it reads. AppEngine refuses a rule that removes a whole drive, a whole hive or the whole profile. It also refuses the whole `HKCU\Software\Classes` key, because the package then loses its COM and file type keys.

=== "GUI"

    1. Type the rule in the box. Optionally, type a note.
    2. Click **Add**.

    To change a rule, select it, click **Edit**, change the boxes, and click **Save change**. To remove a rule, select it and click **Remove**.

=== "CLI"

    ```
    AppEngine.Cli exclusions add "C:\ProgramData\Vendor\Logs" --note "Logs of the vendor"
    AppEngine.Cli exclusions change HO-001 "HKLM\SOFTWARE\Vendor\Telemetry"
    AppEngine.Cli exclusions remove HO-001
    ```

    `exclusions add` gives the ID of the new rule. `exclusions change` keeps the ID, and keeps the note when you give no `--note`. A rule that the screen refuses is refused here too, with the same reason, and exit code 1.

The next job uses the change. A job that runs now keeps the rules that it started with.

### IDs and the evidence of a job

Each rule has an ID. A rule of this host is `HO-001`, `HO-002` and up. The ID of a removed rule is not used again. Each job writes `exclusions.json` into its folder. The file lists each rule that the job used, each rule that is off, and what each engine got. The evidence of the built-in engine gives the ID of the rule that removed each entry.

### Turn off a built-in rule

!!! warning
    Turn off a built-in rule only when a package needs what the rule removes. Without the rule, your packages can contain files and keys that Windows itself wrote.

=== "GUI"

    Click the switch beside the rule to turn it off, and then click **OK**. If you click **Cancel**, the switch stays on. Click the switch again to use the rule again.

    <!-- Picture to take again: Settings > Exclusions with the switches (BL-610). -->

=== "CLI"

    ```
    AppEngine.Cli exclusions turn-off FL-003
    AppEngine.Cli exclusions turn-off FL-003 --confirm
    AppEngine.Cli exclusions turn-on FL-003
    ```

    Without `--confirm`, the command shows what the rule removes and the warning, and changes nothing.

`FL-001` and `FL-002` stay on. While a built-in rule is off, the Settings list shows a warning sign beside **Exclusions**, or beside the heading **Build** while that group is closed.

`FL-005` to `FL-016` remove state of a different computer from a package that the packaging tool makes. A repackaged installer can contain this state from the computer that made it. Examples are the files and keys of the Edge browser of that user, and a cache of sign-in tokens. Other examples are the Start menu caches and the notification data of Windows. The package then brings the state to each computer. Three of these rules name files that Windows writes on the worker during a capture. The built-in engine removes the same state with its own rules.

| Rule | What it removes |
|---|---|
| `FL-005`, `FL-006` | The folders `Microsoft\Edge` and `Microsoft\TokenBroker` in `%USERPROFILE%\AppData\Local` |
| `FL-007` to `FL-009` | `C:\Windows\appcompat`, and the file `ngen.log` of .NET Framework 4 (64-bit and 32-bit) |
| `FL-010` to `FL-013` | `HKCU\Software\Microsoft\Edge`, and the keys of the Edge browser in the Edge updater. The keys of a WebView2 runtime stay |
| `FL-014` to `FL-016` | `CloudStore` and `UFH\SHC` in `HKCU\Software\Microsoft\Windows\CurrentVersion`, and `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Notifications\Data` |
| `FL-017` to `FL-021` | In `HKLM\SOFTWARE\WOW6432Node\Microsoft\EdgeUpdate`: the state of the Edge browser, the `CurrentState` keys of the updater and of the WebView2 Runtime, `UsageStats` and `PersistedPings` |
| `FL-022` | `C:\Windows\SystemTemp`, the temporary folder of programs that run as SYSTEM |
| `FL-023`, `FL-024` | `C:\Windows\Temp\DiagOutputDir\Whesvc` and `C:\Windows\Temp\Whesvc`, the traces of a Windows service |
| `FL-025` to `FL-035` | What Explorer writes for the desktop of the worker. The views of folders: `Shell\Bags` and `Shell\BagMRU`, also in `Local Settings` of the user's classes. In `HKCU\Software\Microsoft\Windows\CurrentVersion`: `Explorer\CabinetState`, `RunMRU`, `TypedPaths`, `BannerStore`, `SessionInfo`, `Discardable\PostSetup\ShellNew` and `Shell Extensions\Cached` |

`FL-017` to `FL-021` remove what the Edge updater of the worker writes during a capture. The registration of a WebView2 Runtime stays in the package. An application reads that registration to find the runtime.

`FL-022` removes the temporary files that programs write when they run as SYSTEM. The Edge updater writes two files there when an installer updates it. It also tells Windows to delete these files at the next restart. Because the package does not contain the folder, the job does not stop for these deletes. The `C:\Windows\Temp` folder has no rule of its own: a package keeps the files that an installer puts there.

`FL-023` and `FL-024` remove the traces of the Windows service Whesvc. Windows writes them when a program starts slowly or reacts slowly to input, for example during an installer in an interactive job. The built-in engine removes them with `BI-110` to `BI-112`. Other files in `C:\Windows\Temp` stay in the package.

`FL-025` to `FL-035` remove what Explorer writes for the desktop of the worker. Explorer writes the place of the icons on the desktop in each job. When you use the desktop in an interactive job, it also writes the history of the Run box and the folder options, for example. The built-in engine removes the same keys with `BI-017`, `BI-028`, `BI-088`, `BI-113` and `BI-114`. An application registers its shell extensions in `HKLM` or in the classes, and these stay in the package.

### Export and import

The export file contains the rules of this host and the built-in rules that are off. An import adds the rules of such a file that this host does not have. It also turns off the built-in rules that the file turned off. If one rule in the file is not correct, AppEngine imports nothing.

=== "GUI"

    Click **Export…** and select a file. On the other host, click **Import…** and select the file.

    If the list turns off built-in rules that are on here, the application names them and asks first, as it does for one rule. Click **OK** to import, or **Cancel** to import nothing.

=== "CLI"

    ```
    AppEngine.Cli exclusions export D:\Exports\exclusions.json
    AppEngine.Cli exclusions import D:\Exports\exclusions.json
    ```

    `exclusions export` does not write over a file. Give the name of a new file.

    `exclusions import <file> [--confirm] [--json]`: Adds the rules of a file that `exclusions export` or **Export…** made. It skips the rules that the list has already. It turns off the built-in rules that the file turned off. If the file turns off a built-in rule that is on, give `--confirm`. Without it, the command shows the rules, shows the warning and changes nothing. A file with one bad rule adds nothing.

### Installer repair rules

Some MSI files contain registry rows from the computer that made them. A repackaging tool can copy them from its own computer. Examples are the run history of Windows, the proxy settings of a user, and files that the computer had to rename at its next start. On a worker, these rows can stop the installation, or send the connections of the worker to a proxy that is not there.

Before a job, AppEngine reads the MSI with the installer repair rules. When a rule matches a row, AppEngine makes a transform of its own for that job. The transform removes the rows from the installation. The MSI does not change. The job applies the transform after your own transforms, with both engines. Each row that a rule removes shows in the job log, with the code `AP-AN-014`.

The **Installer repair rules** card is a list of its own, beside the exclusions. An exclusion works after the installer, on what the capture found. A repair rule works before the installer, on the rows of the MSI.

| Rule | What it removes | Why |
|---|---|---|
| `IR-001` | `HKLM\SYSTEM\CurrentControlSet\Services\bam\State` and all keys below it | Windows writes this key for each program that ran. Windows protects it, and the installation fails with error 1406. This occurs in an installation for one user |
| `IR-002` | The values `ProxyEnable`, `ProxyServer` and `ProxyOverride` of `HKCU\Software\Microsoft\Windows\CurrentVersion\Internet Settings`, and the key `Wpad` below it | The proxy settings of the user who made the MSI. On the worker, they send connections to a proxy that is not there |
| `IR-003` | The values `PendingFileRenameOperations` and `PendingFileRenameOperations2` of `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager` | The files that the computer which made the MSI had to rename or delete at its next start |
| `IR-004` | The value `Inno Setup: User` of each key in `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall` whose name ends with `_is1` | The name of the user who ran the original setup on the computer that made the MSI. The package brings the name to each computer. The other values of the key stay |
| `IR-005` | The values `LastUsedSource` and `InstallSource`, and the key `SourceList\Net`, in the registration that Windows Installer keeps for a product | The folder from which a different product was installed on the computer that made the MSI. The folder name can contain the name of a user. The registration of that product stays |

Only a built-in rule can have a `*` in a key. It stands for any characters in one key name.

The Build screen, `inspect`, `check` and the MCP tools `inspect_installer` and `check_job` show the rows before the job starts. The job writes `installer-repair.json` into its folder, with each rule that matched, its rows and the hash of the transform. The job also leaves out the copy of its transform that Windows Installer keeps for an installation for one user. `exclusions.json` lists it as rule `PR-001`.

An interactive job does not apply the transform: you run the installer yourself, and the job log shows the rows. An EXE installer, or an MSI that writes these rows through a custom action, cannot be read before the job. The rules read the MSI only: a row that one of your transforms adds is not seen.

#### Turn off a repair rule

To keep the rows that a built-in rule removes, turn off the rule. The next job keeps them.

=== "GUI"

    Click the switch beside the rule to turn it off, and then click **OK**. If you click **Cancel**, the switch stays on. Click the switch again to use the rule again. A rule of your own has no switch: click **Remove**.

=== "CLI"

    ```
    AppEngine.Cli repair-rules list
    AppEngine.Cli repair-rules turn-off IR-002
    AppEngine.Cli repair-rules turn-on IR-002
    ```

#### Add a repair rule

Write one registry key on each line:

- `HKLM\SOFTWARE\Vendor\Key` removes the key, its values and all keys below it.
- `HKCU\Software\Vendor\Key|Name` removes one value of the key.

A key starts with `HKLM`, `HKCU`, `HKCR` or `HKU`, and has at least two levels below the hive. A key has no wildcards. A row of the MSI with `-1` as its root is `HKCU` or `HKLM` at install time, so both match it. A row whose key contains a property, such as `[SID]`, does not match. A rule of this host gets the ID `IH-001`, `IH-002` and up. The ID of a removed rule is not used again.

=== "GUI"

    1. Type the keys in the box, one on each line.
    2. Type the reason. The job shows it with each row. Optionally, type a case.
    3. Click **Add**.

    To remove a rule of this host, click **Remove** beside it, and then click **OK**.

=== "CLI"

    ```
    AppEngine.Cli repair-rules add "HKCU\Software\Vendor\App\Recent Files" --reason "The recent files of the computer that made the MSI."
    AppEngine.Cli repair-rules remove IH-001
    ```

    Run the `repair-rules` commands from an elevated prompt. Put each key in quotes: a space or the `|` character splits it in the shell otherwise. A rule that the screen refuses is refused here too, with the same reason, and exit code 1.

The next job uses the change. A job that runs now keeps the rules that it started with.

## Configuration bundle

**Settings > Configuration** has the card **Configuration bundle**. **Export configuration…** writes one JSON file with the configuration of this host. You can keep it in a configuration repository, and import it on a new host. The command line has no command for the bundle. The file has:

- the package identities, and the signing history of each application;
- the signing profiles, by thumbprint only;
- the images, each with its build specification;
- the installer repair rules of this host, and the built-in repair rules that are off;
- the exclusions of this host, and the built-in exclusions that are off.

The file has no passwords, no private keys and no certificate content. The message after the export gives the number of each item.

**Import configuration…** adds what this host does not have. It changes nothing that is already here:

- A package identity that this host has with a different name stays as it is. The message names it.
- A signing profile needs its certificate on this host before it can sign.
- A repair rule or an exclusion that this host has already is not added again. A repair rule with the same keys is the same rule, also with a different reason.
- A new repair rule gets the next `IH-` ID of this host. A new exclusion gets the next `HO-` ID.
- The import checks each rule as **Add** does. If a rule is not correct, the import does not add it, and adds the other rules. The message shows each rule that it did not add, with the reason.

If the file has built-in rules off that are on here, the import asks first. Click **Yes** to turn them off on this host too. Click **No** to keep them on: the import adds the other items. `FL-001` and `FL-002` always stay on. A rule that this version does not know also stays on.

## Backup

**Settings > Configuration** has the card **Backup**. **Back up now…** writes the job history and the settings of this host to a new folder. **Restore…** opens host preparation on its **Restore a backup** page, and closes the application. See [Back up, restore and move](backup-restore.md).

A backup is not the configuration bundle. The bundle has settings between hosts and merges them. A backup contains the whole database, and a restore replaces it.

## Diagnostics

**Collect support information** writes one zip file for AppventiX support to `<dataFolder>\diagnostics\`.

1. Tick the jobs whose logs go in, at most 10. The newest failed job that has a log is ticked when you open the section. A job that was refused before it started has no log, and housekeeping removes old logs. The manifest then shows "refused or removed, so there is no log".
2. Click **Collect support information**. A moving bar shows while AppEngine writes the file. This takes up to a minute, and you can use the rest of the window.

To collect the support information of one job, right-click the job on the **Jobs** screen and click **Collect support information**. See [Jobs and packages](jobs.md).

The screen gives the path of the file, what is in it and what redaction replaced. The file contains:

- the AppEngine version, the operating system, the data folder and the licence state,
- the licence ID and the installation ID, in `manifest.txt`. They identify your organisation, so that support can find your order. Redaction does not replace them,
- the checks of **Host preparation**,
- the 20 newest jobs, and the logs of the jobs that you ticked. When the error code of a job wraps another code, `causeCode` gives that code. Each job also shows where it came from, and the scheduled item and version that added it,
- the settings of this host (`settings.json`): the PSF, the default engine, and the names and kinds of the export locations. Also the worker internet switch, its limits and whether an upstream proxy is set, the MCP switches, the retention days and the improvement data level. It has no address, sign-in, certificate, folder or password,
- the state of each tool of **Settings > Media** (`media.json`): both PSFs, the packaging tool, the SDK tools, the ADK, AppGo and the Azure client tools. It has the text of the page and the source,
- for each of these jobs, the log of the installer and of the packaging tool (the last 4 MB of each), what the built-in engine kept, and the repair rules and exclusions of the job, at most 16 MB for each job,
- for each of these jobs, the PSF plan (`psf-plan.json`), the WinGet packages that the installer needed (`dependencies.json`), the package manifest that MakeAppx got (`package-manifest.xml`) and all that MakeAppx wrote (`makeappx.txt`), also when it refused the package. At most 1 MB of each of the last two,
- for a job whose start test failed (`AP-VF-001`, `AP-VF-002`, `AP-VF-003`), or whose session ended in the start test: what AppEngine got from the worker before it put the worker back. These are the `bootstrap.log` and `agent.log` of the worker, the Application and System events, the processes, and the open windows, for example a dialog and its text. With them is `start-test.json`: the exit code of the process that the start test started, and each process of the package with its parent and the PSF DLLs that it loaded. This is also so for an AppGo package. A job that collected more than once has `guest-evidence-2` and on, at most 5 folders. Only `.log`, `.txt` and `.json` files go in, at most 4 MB of each. They are redacted like the other files,
- the images, workers, claims and holds of this host,
- the host service as Windows has it (`service.json`): its state, how it starts, its account and the version of its program,
- Windows events of the last 7 days (`events.json`): the errors and warnings about the host service, the errors of AppEngine's programs, and the errors and warnings of Hyper-V that name a worker of AppEngine. Never an event of another virtual machine,
- Hyper-V (`hypervisor.json`): the processors, the memory, the default configuration version, the internal switch and the NAT networks. For each worker of AppEngine: its state, generation, configuration version, processors, memory, disks, checkpoints, network adapters and integration services. No paths,
- this host (`host.json`): the AppEngine version and its upgrades, and the database version. The Windows build and the Hyper-V version. The processor, the memory and the free space of each volume. Also the time zone and the clock, the WinHTTP proxy ("direct" or "proxy"), the .NET runtime and a snapshot of the load. Also Microsoft Defender's exclusions against the advice in [Requirements](requirements.md#antivirus-on-the-host): yes or no for each folder and process, never the list,
- the licence (`licence.json`): its state, edition, end date and limits, and what this host uses. Not the holder,
- the Scheduler (`scheduler.json`): each scheduled item, the installer that it asks for, and what its last check found. A refusal has the code `AP-IN-022`,
- the queue (`queue.json`): the jobs that wait, their priority, where each came from, and why each waits. Not the job settings,
- the agents (`agents.json`): the agent version that this host gives its workers. For each worker: the agent version of its image, and if an Update is recommended or required,
- the end date of each certificate that AppEngine uses on this host (`certificates.json`), by its role. Never a key, a subject or a thumbprint,
- the 20 newest worker builds, updates and cleans, and the log of the newest one that failed,
- the three newest reports of host preparation,
- when the newest Apply of host preparation could not turn on a Windows feature: the last 4 MB of `dism.log` and of `CBS.log`,
- the logs of the last 7 days, also the MCP audit log.

Before a file goes into the zip file, redaction replaces these values with a numbered name, for example `<host-1>`:

- the names of this host, its domain and its users, and the name of the licence holder,
- the names of the workers, also as the computer name in the worker, and the account of each worker. This includes a worker that was removed, and a name in the name of a file, for example `prep-worker-1-update-....log`. An account after one of these names, as in `DOMAIN\name`, is replaced too,
- certificates, certificate subjects, thumbprints (also the first 8 characters before `…`), GUIDs such as tenant IDs,
- e-mail addresses, domain names, IP addresses, server and share names,
- folder names outside the data folder, the working directory, Windows, Program Files, ProgramData and `C:\AppEngine` in a worker (file names stay),
- registry values, and the values of MSI properties and installer switches (their names stay). This includes the property lines of a verbose `msiexec` log, for example `Property(S): NAME = value`, so a ProductVersion there shows as `<value>`,
- Windows account and domain SIDs (`S-1-5-21-...`), as `<sid-1>`. Well-known SIDs such as `S-1-5-18` stay.

A version number of four parts has the same form as an IP address. It stays where the text or the name of the field shows that it is a version, for example the version of a job.

Redaction cannot find a name that it does not know, for example the name of another computer in a log line. A window title stays as the worker showed it, with the names and forms above replaced. Read the file before you send it. AppEngine does not send the file. The manifest also lists the failed jobs with their codes, the failed host checks and which jobs have evidence from the worker.

A part that Windows or Hyper-V cannot read in 60 seconds stays out, and the manifest names it with the reason. The other parts still go in.

It does not contain worker passwords, the licence file, installers or packages. Not in the file: other files that a job collected for you. The file counts them. Attach them yourself when necessary. They are not redacted.

An AI agent can write the same file with the MCP tool `collect_support_bundle`. See [MCP](mcp.md).

### Record steps

**Settings > Record steps** writes the steps that you do in the application to a file.
Support reads the file to see what happened before a problem.

1. Click **Start**.
2. Do the steps that cause the problem.
3. Go back to **Settings > Record steps** and click **Stop**.
4. Go to **Settings > Diagnostics** and click **Collect support information**. The zip file includes the steps file.

The file is `<workingDir>\Logs\steps-<date>-<time>.log`. Click **Show** to open it. Each start makes a
new file. Record steps stops after 30 minutes or 2000 steps, and when AppEngine closes.

Each line has the time, the screen, the step and the name of the control. A step is a screen or a
dialog that opens, a button that you click, or a setting that you change. The name is the text that
AppEngine gives the control, for example `Collect support information`.

| The control | What the line shows |
|---|---|
| A button | Its name |
| A check box, a radio button or a switch | Its name and `on` or `off` |
| A text box or a password box | Its name and `changed`. One line each time that you go into the box and type |
| A list or a drop-down list | Its name and `changed` when you select an item |
| A control in an item of a list | Its type and the name of the list, for example `a button in the list JobList` |
| A dialog | The name of its class, not its title |

**Never in the file:** text that you type, passwords, paths, file names, the names of jobs, and the
text of the items in a list. The file has no pictures of the window, unless you tick **Take a
picture of the window for each step** (below). A message box is not a step.
`manifest.txt` names each steps file in the zip file.

An example of the lines:

```
# AppEngine Record steps. Names only, never values. It stops after 30 minutes or 2000 steps.
# Time | Screen | Step | Control | State
2026-11-14 00:00:47 | Settings > Appearance | screen opened | Settings > Appearance
2026-11-14 00:00:47 | Settings > Appearance | selection changed | Settings sections | changed
2026-11-14 00:01:08 | Settings > Diagnostics | screen opened | Settings > Diagnostics
2026-11-14 00:01:20 | Settings > Diagnostics | button clicked | Stop Record steps
# Stopped: You stopped Record steps.
```

#### Pictures of the window

Record steps can also keep one picture of the window for each step. Support then sees what the
screen showed, for example the state of a dialog. When a click closes a dialog, the picture of that step shows the window behind the dialog.

1. Tick **Picture of the window for each step**. The tick is off each time the application
   starts.
2. Click **Start**, do the steps, and click **Stop**.
3. Click **Review the pictures**.
4. Select each picture and look at it. **Next picture** goes to the next one that you did not see.
5. Untick **Keep this picture** for each picture that must not go to support. **Remove all**
   unticks all of them.
6. Click **Use the kept pictures**. AppEngine deletes the pictures that you removed.
7. Go to **Settings > Diagnostics** and click **Collect support information**.

!!! warning "Redaction cannot read a picture"
    A picture can show host names, user names, job names and paths. Look at each picture before
    you keep it. Remove each picture that must not go to AppventiX support.

The pictures are in `<workingDir>\Logs\steps-<date>-<time>-captures\step-<n>.png`. The number is
the step in the steps file. A picture shows only the window of the application, also when another
window is in front of it. Record steps keeps 100 pictures or 50 MB at most for each steps file. After
that, it writes only the steps, and the steps file tells you.

**Use the kept pictures** is available only when you saw each picture that you keep. The zip file
takes a picture only after your review, and only if the picture did not change after it. A picture
that you did not review stays out, and `manifest.txt` shows how many. After the application
restarts, review the pictures again. In the zip file, the pictures are in `captures\`.

### Improvement data

**Improvement data** helps AppventiX make AppEngine better. Select a level: **Off**, **Minimal** or **All**. Off is the default. The installer asks for the level. While the level is not Off, the host keeps one record for each job, each worker build and each worker update. The support information does not contain these records.

Settings and `improvement set` also write the level that they save to the value of the installer. Without `IMPROVEMENTDATA`, a silent installation uses the value that is there, or Off.

**At an upgrade**, the question shows the level of this host: the level saved on Settings or with the command line, else the answer of the install before. If you select a different level, or give a different `IMPROVEMENTDATA`, AppEngine uses it. If the answer is the same, the level stays. When the level goes down, or a policy limits it, AppEngine removes the records of a higher level. It does this when the application starts and when the host service starts.

If AppEngine cannot write the value, Settings and `improvement set` save the level and tell you. Then the question at an upgrade can show an earlier level. The application writes the value again each time it starts.

=== "GUI"

    Go to **Settings > Improvement data**. Under **Level**, select **Off**, **Minimal** or **All**. A level above the policy of your organisation is not available. Then the line under the buttons shows, for example, "Set by your organisation: Minimal at most."

    ![Settings, Improvement data: the levels Off, Minimal and All, and Show and Save](images/settings-improvement-data.png)

=== "CLI"

    | Command | What it does |
    |---|---|
    | `improvement [--json]` | Shows the improvement data level of this host: Off, Minimal or All, and how many records the outbox has. If a policy of your organisation limits the level, it shows "Set by your organisation" |
    | `improvement set <Off\|Minimal\|All> [--json]` | Sets the improvement data level, as **Settings > Improvement data** does. A level above the policy of your organisation is refused with exit code 1. Off removes the records. The level is also written for the question at an upgrade |

**Minimal collects:**

- For a job: how it ended, its error code, its duration and the exit code of the installer.
- For a job: MSI or EXE, the install mode, the target, and the number of MSI properties, transforms and prerequisites.
- For a job: the Package Support Framework and the export on or off, and the Windows build.
- For a job: the versions of the packaging tool and the agent, and the conversion engine.
- For a worker build or update: how it ended, the step that failed, its error code and the duration of each step.
- For AI agents: how many times they called each MCP tool, and the error codes of the refusals. Only the days since the level was set.

**All also collects:**

- For a job: the name and the version of the application, if it is not internal.
- For a job: the size of the package, and if the job used a recipe.
- The Windows edition of each worker.
- A random ID of this installation. Off removes the ID, and All later makes a new one.

**Never collected:**

- File contents, registry values, user, host and domain names, certificates and publishers, and tenant IDs.
- Paths, installer arguments, MSI property values, worker and image names, job IDs and error text.
- The time of day. A record has the date only.
- The account of an AI agent's client, its arguments and the text of the answers.

**The name of an application.** Only All collects names. Tick **Internal** on the Build screen, or use `--internal` on the command line, for your own application. Then its jobs have no name and no version in the data. A name with a path, a domain name, or the name of this host or one of its users is also left out.

**The outbox.** Each record is a JSON file in `<dataFolder>\improvement\outbox`. The folder keeps the newest 5000 records.

1. Click **Show**. The screen shows the full file, exactly as **Save** writes it.
2. Click **Save**. The file goes to `<dataFolder>\diagnostics\appengine-improvement-<date>-<time>.json`.
3. Read the file before you send it. AppEngine does not send the file.

When you select **Off**, AppEngine removes the records and the outbox folder.

**A policy of your organisation.** An administrator can limit the level on each host with a registry value. AppEngine then uses the lower of the two levels. Settings, `improvement` on the command line and the MCP tool `product_status` show "Set by your organisation". The levels above the policy are not available.

| Key | Value | Data |
|---|---|---|
| `HKEY_LOCAL_MACHINE\SOFTWARE\Policies\AppventiX\AppEngine` | `ImprovementDataLevel` | `0` or `Off`, `1` or `Minimal`, `2` or `All` (REG_DWORD or REG_SZ) |

A value that is not one of these reads as Off. Set the value with Group Policy Preferences or with a script. AppEngine reads it each time it writes a record, so a change applies at once.

**A silent install.** The property `IMPROVEMENTDATA` sets the level without the question:

```
msiexec /i AppventiX-AppEngine-<version>.msi /qn ACCEPTEULA=1 IMPROVEMENTDATA=Minimal
```

The installer writes the answer to `HKEY_LOCAL_MACHINE\SOFTWARE\AppventiX\AppEngine`, value `ImprovementDataLevel`. AppEngine uses it until a level is saved on Settings or with the command line. Without the property, a silent install uses Off, or the answer of the install before.

## Jobs

**Settings > Jobs** contains the defaults of each new job. The Build screen and the Scheduler start with them. You can change them for one job in **Advanced…** on the Build screen.

**The conversion engine** is the engine that converts the installer to a package. A job uses it when nobody selects an engine on the Build screen or on the command line. An MCP job uses the built-in engine when the client gives no engine. An item of the Scheduler with no engine uses it too. Until you save one, it is **Built-in engine (experimental)**. An upgrade keeps a default that you saved. **Built-in engine (experimental)** is AppEngine's own engine. A job on it needs a worker whose image records it. Select an engine under **Default conversion engine** and click **Save engine**.

**The Package Support Framework (PSF)** is the PSF that each MSIX job puts in its package: **Tim Mangan's PSF** or **Microsoft's PSF 1.0.240212.1**. Until you save one, it is Tim Mangan's PSF. With Microsoft's PSF, a package gets the launcher only, with no file redirection. Select it under **PSF for jobs** and click **Save PSF**. The command line, MCP and the Scheduler use the same choice, unless a job selects another PSF: see [Advanced settings](convert.md#advanced-settings). Both PSFs are required media on [Settings > Media](#media). See [Package Support Framework](#package-support-framework).

**AppGo files** contains the limits for the files that an AppGo job brings back beside the `.appgo` file: **All files together** (1 to 1024 GB, default 4) and **Most files** (1 to 10000, default 100). It also contains two choices for the data of the user, both off by default: **User settings** and **User files**. See [User settings and user files](convert.md#user-settings-and-user-files-appgo). Click **Save AppGo settings**. The next job uses them. Raise them for a large application, for example AutoCAD. A job, or a format 2 recipe, can set its own limits, and those of the recipe come before these. A file above a limit is left out with a warning, and the job is still built. See [The output](convert.md#the-output-msix-appgo-or-app-attach).

![Settings, Jobs](images/ic-jobs.png)

## Workers

**Settings > Workers** contains the names that AppEngine gives its workers, and how a worker gets to the internet.

**The managed name prefix** is the prefix that each worker name must have, `PKGMGR-` by default. AppEngine creates, changes and removes only machines with this prefix. Change it only if it is the same as names that you use. The prefix has 1 to 11 characters: letters, digits and hyphens. Click **Save prefix**, then start the application again. Earlier prefixes stay managed.

**The size of a new worker** is the memory, the processors and the disk that each new worker gets: 8 GB, 4 processors and 100 GB at first. Click **Save size**. It does not change a worker that exists. The card warns when such a worker may not fit this host. See [The size of a worker](build-image.md#the-size-of-a-worker).

**Worker internet** turns on the proxy that lets a job's worker reach the internet hosts that the job names. It is off by default. It also contains the port (default 3128), an optional upstream proxy (`host:port`), and the limit per job (default 2048 MB and 30 minutes). Click **Save worker internet**, then run host preparation for the firewall rule. See [Internet for a worker](worker-internet.md).

![Settings, Workers](images/ic-workers.png)

## Export time limit

**Time limit for an export**, on **Settings > Export**, sets how long a job waits for its export when no data moves: 1 to 1440 minutes, default 30. Click **Save export limit**. See [How long an export may take](export.md#how-long-an-export-may-take).

## Configuration

**Settings > Configuration** has the card **Configuration bundle**. It contains the configuration of this host, with its package identities. A package identity is how Windows knows that a new package updates an installed application. **Export configuration…** writes it, and **Import configuration…** reads it. The bundle contains no passwords, no private keys and no certificates.

## Worker limits

The file `agent-channel.json` in the data folder contains four limits on what a worker can do during a job. Most hosts do not need to change them. The service `AppEngineService` runs the jobs, and it reads these limits only when it starts. Edit the file, then restart the service, for example with `Restart-Service AppEngineService` in an elevated PowerShell. Do this when no job runs: a stop of the service stops each job that runs.

| Setting | Default | What it does |
|---|---|---|
| `maxJobUploadMegabytes` | `8192` | The most that one job can upload from its worker. One file can be half of it, so the package limit is 4 GB. Above it, the job fails with `AP-NW-007` |
| `maxJobLogMegabytes` | `64` | The most log text that one job can write |
| `agentHeartbeatSeconds` | `15` | How often the agent reports that it is there |
| `missedHeartbeatsAllowed` | `12` | How many reports can be missing before the worker is lost. The default is three minutes |

Before you raise the upload limit, look at the exclusion set of the image.
