# Scheduler

The Scheduler watches applications in the WinGet community catalogue. When a new version is in the catalogue, the service downloads the installer, checks it, and adds a job to the queue. You do not start these jobs.

An item of the Scheduler is one WinGet package, with the installer to use, and the whole form of the **Build** screen. A direct build and a scheduled item are the same build. A build goes to the queue at once. An item goes later, and again for each new version. Each job builds the form as it was saved. A new version keeps the name and the package identity. Its version is the version of the installer, always above the version built before. A catalogue version that does not fit a package version gets a counter: see [A version that does not fit](#a-version-that-does-not-fit).

A scheduled job counts toward the applications of the edition, as every other job, and so does a vendor MSIX or APPX that the Scheduler tests and exports. The Scheduler is in Basic and Pro. The Free edition has no Scheduler: see [The Scheduler in Free](#the-scheduler-in-free) and [Editions](editions.md).

## Find a package and build it once

=== "GUI"

    On the **Build** tab, click **From WinGet…**. Type a part of the name or the ID, and click **Search**. Select the package. The list shows its installers, and one is marked **Recommended**. The vendor's own MSIX package is recommended first: the **Build** tab tests it as it is. A portable program is never recommended, because it installs nothing, and a zip file of one cannot be selected. For a zip file with an MSI or EXE in it, the service takes that installer out of the zip, and the **Build** tab gets the installer. A grey row without a note has an installer above it with the same architecture, type, scope and locale: the download takes that installer. **Deployment tool** marks an installer that installs only a tool, and the tool installs the application later for each user. AppEngine recommends it only when no other installer fits. An installer without a SHA-256 in the catalogue cannot be selected.

    Click **Use selected**. The service downloads the installer and checks it. The window shows how much it downloaded; **Cancel** stops the download. The **Build** screen then fills from the installer, as for a file that you select. A box shows the signer of the installer, or shows that it is not signed or that its signature is not valid. For an EXE-type installer, **Arguments** gets the silent switches of the catalogue. The **Silent switches** column shows the default of the type, marked "(default)", when the catalogue names none for a Nullsoft, Inno Setup or Burn installer. Arguments that you typed stay.

=== "CLI"

    The command line has no search. Find the package ID with `winget search`, or on the **Build** tab.

### WinGet packages that the installer needs

Some manifests name other WinGet packages that the installer needs. For example, RStudio needs R 3.3.0 or later. The box then names them, and **Packages the installer needs** has three choices:

- **Include in the package** (the default). The job installs each package on the worker before the application, in the same capture. Then one package contains both.
- **Install before the capture**. The job installs each package before the capture, as a prerequisite. The package does not contain it, so each target needs it. The job result tells you.
- **Refuse the version**. The job does not start, and shows the packages.

The job takes the newest version in the range and an x64 installer, else x86. It takes the silent switches of the catalogue, else the default of the type. It checks the SHA-256 of each download. It installs one level only. The job stops for a package with no silent install, with packages of its own, or with no version in the range. The reason names it. The runtimes of the Prerequisites library, such as Visual C++ and .NET, are not taken from WinGet.

The job log shows each package, its version, the address and the SHA-256. The job folder has the same in `dependencies.json`, which the support information includes. A Scheduler item and a recipe keep the choice. On the command line, it is `--winget-dependencies`.

## Add a package to the Scheduler

=== "GUI"

    After **From WinGet…**, fill in the form as for a build. The item keeps all of it. This includes the certificate, the recipe, the arguments and the MSI properties. It also includes the transforms, the files beside the installer and **Advanced…**. Then click **Schedule…** next to **Build**. The window shows the package, the installer, the recipe and the certificate of the **Build** screen, and the target of the jobs. Read the warnings. Check **Name**: the application name of the jobs. You can change it. Set the interval. To add a time of day, select the hour and the minute in the time box (24-hour clock, local time, minutes in steps of 5) and click **Add**. You can add up to two times. Click the **x** of a time to remove it. Read **Signer**: the signer of the installer that you downloaded, **Not signed**, or a signature that does not verify. The note under it shows which later versions wait for a person. The blue question marks at the right explain the settings: point to one, click it, or press Tab to it. Then select **I accept the licence and terms of the vendor**, which also accepts the signer. Click **Save**.

    Check **Output**. It starts as the **Output** of the **Build** screen: **MSIX**, **AppGo** or **App Attach**. For AppGo and App Attach, select the **Disk format**: **VHDX** or **CIM**. The window refuses what the **Build** screen refuses: AppGo, and App Attach with CIM, are for Windows 11 only (the window shows it under **Target**). An item for an `msix` or `appx` installer type has no **Output**: see [A ready-made MSIX or APPX package](#a-ready-made-msix-or-appx-package). An AppGo item needs no certificate.

    The item keeps a copy of the files beside the installer and of the transforms, when the form takes them. The same limits apply as for a build. The copies stay in the data folder of this host until you remove the item. A recipe fills the form one time, on the **Build** screen. A job does not fill it again.

=== "CLI"

    ```powershell
    AppEngine.Cli schedule add 7zip.7zip --installer-type msi --signing-profile <id> --accept-terms
    ```

    | Option | What it does |
    |---|---|
    | `--signing-profile <id>` | The certificate each job signs with, from `certificates`. Needed, except for an `msix` or `appx` item and an AppGo item |
    | `--accept-terms` | You accept the licence and terms of the vendor for the software that the Scheduler downloads and installs. You also accept the signer of the first version, or that it is not signed. A later version waits for a person when its signer changes or its signature does not verify. Needed: without it, the command refuses and tells you to add it |
    | `--recipe <name[@version]>` | A recipe of this host. A format 2 recipe fills the form one time, when the item is added. The other options win over it |
    | `--architecture <a>` | `x64`, `x86`, `arm64` or `neutral`. Without it, the item takes `x64`, or `x86` when the newest version has no `x64` installer, and `schedule add` tells you. The item then keeps `x86`, so later versions build `x86` too. An architecture that you name is never changed |
    | `--scope <s>` | `machine` or `user` |
    | `--installer-type <t>` | For example `msi` or `exe`. `msi` also takes an installer that the catalogue calls `wix` |
    | `--locale <l>` | For example `en-US` |
    | `--interval-hours <n>` | The hours between two checks, 1 to 744. The default is 24 |
    | `--at <HH:mm>[,<HH:mm>]` | One or two times of day, in the local time of the host |
    | `--output <format>`, `--disk-format <format>` | The output (MSIX, AppGo or App Attach) and its disk format. An AppGo item needs no `--signing-profile` |
    | `--name <text>` | The application name. Without it and without a recipe, the name comes from the package ID |

    `schedule add` also takes every option of `convert`, except `--from-job`, `--from-capture`, `--priority` and `--no-wait`. Examples are `--arguments`, `--msi-property`, `--transform`, `--include-folder`, `--target`, `--prerequisite` and `--appgo-files-gb`. The service downloads the newest installer, and `schedule add` fills the form from it with the options, as `convert` does. When the file gives no version or publisher, the version or publisher of the catalogue is used. The form also takes the silent switches of the catalogue for the installer, as **From WinGet…** does, and the default of the type when the catalogue names none. An argument that you give stays. A form that `convert` refuses is refused, and nothing is added.

### What the Scheduler checks when you add an item

The window, the command line and MCP use the same checks and give the same messages. The service asks the catalogue for the newest version. It refuses the item in these cases:

- No installer matches the item. The message then names the architectures and installer types that the version has, so you can give the right `--architecture` and `--installer-type`. An installer that the catalogue lists without a SHA-256 is refused too.
- The installer is an `exe`, and the catalogue names no silent switches for it. A `nullsoft`, `inno` or `burn` installer with none uses the default of its type.
- The catalogue does not answer. Nothing is added. Try again later.

### A version that does not fit

Some catalogue versions do not fit a package version: a part above 65535, more than four parts, or text such as `2.1.0-beta`. A version that fits is used as it is. For another, the package version is the first three numbers of the catalogue version and a counter of the item as the fourth part. The text is removed, and a fifth part is dropped.

- The first build of `4.0.2.263060742` is `4.0.2.1`. The next new build with the same first three numbers is `4.0.2.2`.
- Version `4.0.3` starts at `4.0.3.1`.
- The number is always above the version built before, so a package update installs over the earlier package.
- The job log gives the catalogue version, the package version and why.
- A catalogue version with no number in its first parts is refused, with the reason.

The Scheduler keeps the counter in the state of the item. The counter version replaces the version of the installer file only when the catalogue version does not fit.

### Arguments and name of the jobs

The first job of an EXE installer uses the silent switches of the catalogue as its arguments. When the catalogue names none, the job uses the default of the type: `/S` for `nullsoft`, `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /SP-` for `inno`, `/quiet /norestart` for `burn`. The first job shows whether the default works. A recipe with arguments overrides both, and `--arguments` overrides all of them. An MSI keeps the arguments of AppEngine. Each job uses the arguments of the form.

The name comes from the package ID: `&` becomes `And`, and a character that a name cannot have becomes `_`. A recipe's name comes first. Each later version keeps the name of the job before it.

To use another character than `_`, open **Settings** > **Configuration**, card **Names of scheduled applications**. Type one letter, digit, full stop, hyphen, underscore or space, or leave the box empty to remove such characters. Click **Save replacement**. The next item that you add uses it.

## A ready-made MSIX or APPX package

Some vendors publish their application in WinGet as an MSIX or APPX package. The Scheduler does not convert such a package and does not sign it again. It tests the package of the vendor as it is, on a clean worker for each target.

=== "GUI"

    On the **Build** tab, take the package with **From WinGet…**, then click **Schedule…**. It is available when the read of the package is complete. No certificate is needed. Set the name, the interval and the times of day, accept the terms, and click **Save**. The window offers no **Output**.

=== "CLI"

    ```powershell
    AppEngine.Cli schedule add Mozilla.Firefox.MSIX --installer-type msix --accept-terms
    ```

    With `--installer-type msix` or `appx`, you do not give `--signing-profile`.

The Scheduler checks each new version before it tests it:

- The package is one `.msix` or `.appx` file. A bundle (`.msixbundle` or `.appxbundle`) is refused.
- The subject of the signing certificate is equal to the Publisher in the AppxManifest of the package (`AP-PK-026`).
- This computer trusts the signature (`AP-PK-027`).
- The host service then gets the revocation status of the certificates in that chain, but not of the root. A revoked certificate is refused (`AP-PK-029`). If the host cannot get the status in 15 seconds for each address, the test continues and the item's message gives a warning.
    - With no **Upstream proxy**, Windows gets the status itself, directly, from the CRL or OCSP addresses of each certificate.
    - With an **Upstream proxy**, the host service gets the CRL of each certificate through the proxy, and Windows checks the CRL. This check gets nothing directly. The proxy must allow the CRL addresses of the vendor's certificates, for example `crl3.digicert.com`. Most of these addresses use plain HTTP. A redirect is not followed. This check does not use OCSP: a certificate that has only an OCSP address gets the warning. The service log shows each CRL address and whether the CRL came through the proxy.
    - Windows' own check of the signature (`AP-PK-027`) still asks the OCSP addresses of the certificates directly. AppEngine does not control this request. On a host that gets to the internet only through the proxy, this request gets no answer, and the CRLs give the status. If the request gets an answer, Windows keeps it, and the revocation check can use it.
- Each package that WinGet names as a dependency must be in the library (`AP-PK-028`). It is a Framework MSIX item in [Prerequisites](prerequisites.md), or a runtime that AppEngine installs from the library, such as a .NET runtime. The message shows the library entry with its vendor, as the **Prerequisites** list shows it. For `Microsoft.DotNet.DesktopRuntime.8`, download "Microsoft .NET Desktop Runtime 8.0 (x64)". See [A runtime that a WinGet package needs](prerequisites.md#a-runtime-that-a-winget-package-needs). AppEngine does not install other dependencies, such as PowerToys or a ZIP file, for a test.

A version that fails the signature checks is not tested, and the Scheduler does not try it again. A version with a missing dependency is tried again at the next check, so you can add the framework or download the runtime first. A new signer holds the version, as for an installer.

The tests of one version run as one batch, with one job for each target. The version passes when all its jobs pass. See [Test a package](jobs.md#test-a-package).

When a test passes and **Settings > Export** is on, the package goes to the export folder. It goes into the folder `<Name>_<Version>_<Architecture>`, as an exported conversion does. The file `SourceInfo.txt` is beside it. It shows where the package came from: the source (WinGet), the package ID, the version, the installer URL and the SHA-256 of the file. It also names the publisher, the test job and the target. The package keeps the vendor's signature. AppEngine did not build it and did not sign it. A test that failed exports nothing. A test of a WinGet package that you start from the **Build** screen exports in the same way (see [An MSIX or APPX package](convert.md#an-msix-or-appx-package)). A test that you start from the **Test a package** window, the command line or MCP exports nothing.

A later pass of the same version, and the test on another target, put the same file there again and replace it and `SourceInfo.txt`. AppEngine never replaces another package. If the folder contains a package with the same name and version and other bytes, and `SourceInfo.txt` does not name its SHA-256, AppEngine exports nothing. The job still passed, and it has a warning with `AP-PK-010` that shows which file it kept. Remove or rename that file, then test again. A conversion that you export into that folder later removes `SourceInfo.txt`.

## The result of a check

After a check, **Last check** shows **Job added**, or **Up to date** when there is no newer version. A longer message shows on one line: click **Details…** to read all of it in a window. When the message tells about a job, click **Open job** to see that job on the **Jobs** screen. For a version that failed, the message shows the job, its error code and the reason. **Check now** checks the item at the next pass.

![Scheduler: the panel of an item with a version that failed: Last check with the job, the error code and the reason, and Details and Open job](images/scheduler-last-check.png)

## When this host has a fault

While this host has a fault that **Settings** fixes, the Scheduler checks no item and adds no job. Today that fault is a missing PSF: the PSF that Settings selects is not on this host or cannot be used (`AP-PK-011`). The line of each item that is due shows "Waiting:", the PSF and the code, and "Download it on Settings > Media. Then the Scheduler checks its items again." The item keeps its next check.

When you fix the fault, the next pass of the Scheduler checks the items again, within one minute. A job of an item that is already in the queue waits there, as other jobs do. See [A job waits for the host](convert.md#a-job-waits-for-the-host).

## Change a scheduled item

You can change an item after you add it. The package, the source and the installer stay as they are. To change them, remove the item and add it again. A change goes through the checks of an add, with the same words. The next job of the item uses a changed certificate, recipe or output, also for a new version. A changed recipe goes into the form of the item and does not fill the form again.

An item that an AI agent added or changed last keeps the mark **AI agent**. You can change its schedule and its output. To change its recipe or its certificate, take over the item first.

=== "GUI"

    1. On the **Scheduler** screen, select the item and click **Edit**. The **Edit scheduled item** window opens over the **Scheduler** screen. The **Build** screen does not change. The block at the top shows what identifies the item, and you cannot change it there. It has the package, the source, the version built last, the publisher and the package name. It also has the engine, and who added and changed the item. You can change the application name until the first version is built.
    2. Change what you need:
        - **Schedule**: **Enabled** (clear it to stop the checks of the item), **Interval (hours)** (1 to 744) and **Times of day** (none, one or two times: select a time and click **Add**, or click the **x** of a time to remove it). A time that the command line set with any minute shows in the list too.
        - **Target and output**: **Output** and **Disk format**, **Must run on** and **Machine**. An AppGo item signs nothing, so its certificate goes.
        - **Install**: **Install mode**, the arguments, **MSI properties…**, **Add transform…** and the files beside the installer. The installer file is not read again. The **MSI properties** list offers the properties of the MSI that the item or its last job read. The files beside the installer and the transforms are the copies of the item. **Select folder…** replaces these files with the files and folders of another folder.
        - **Application**: the program to start, the prerequisites and the internal mark.
        - **Package**: the certificate, the recipe, **Advanced…** and the log files. In **Advanced**, the engine is read only, and there is no priority. The package name there is read only after a version is built.
    3. Click **Save**. **Save** keeps the form, the copies and the schedule. The text beside **Save** shows why it is not available. A host that is not ready does not stop a save: each job checks the host. **Cancel** and Esc save nothing, and ask first when you changed something.

    If you change only the schedule, the settings stay as they are, also when they need attention. The window shows what is wrong. The window does not ask you to accept the terms again. You accepted them when you added the item. If somebody changes the item while the window is open, **Save** refuses. Close the window and click **Edit** again.

    For an item that has no form, the window shows the settings of its last built job, and tells you. With no built job, the host service downloads the newest installer, and the window fills the settings from it. **Stop the download** stops it. If the download fails, the window shows why, and you can still change the schedule. The item builds nothing until **Save** keeps the settings. A vendor's MSIX or APPX item has no form. **Edit** opens the **Edit scheduled item** window.

=== "CLI"

    ```powershell
    AppEngine.Cli schedule change <item-id> [options]
    ```

    | Option | What it does |
    |---|---|
    | `--enabled on\|off` | `off` stops the checks of the item. `on` starts them again |
    | `--interval-hours <n>` | The hours between two checks, 1 to 744 |
    | `--at <HH:mm>[,<HH:mm>]` | One or two times of day. `--at ""` removes the times |
    | `--recipe <name[@version]>` | Another recipe of this host |
    | `--no-recipe` | Removes the recipe of the item. Not with `--recipe` |
    | `--signing-profile <id>` | Another certificate: an ID from `certificates` |
    | `--output msix\|appgo\|appattach` | Another output |
    | `--disk-format vhdx\|cim` | The disk format of an AppGo or App Attach item. When `--output` changes without it, VHDX |
    | `--json` | Writes the item after the change as JSON |

    An option that you do not give keeps the value of the item. Exit code 0 when the item is changed or nothing changed, 1 when the change was refused.

    A changed certificate, recipe or output goes into the form of the item. A changed recipe does not fill the form again. To change another value of the form, use **Edit** in the application.

    AI agents use the MCP tool `change_scheduled_item`. It takes `output` and `diskFormat` too, on an item of an AI agent only.

## Build a version again

The Scheduler does not try again a version whose job failed or was cancelled. **Build again** builds it. It has no command-line form. `schedule list` shows the job that failed, its error code and the reason, and `log <job-id>` shows the log of the job.

=== "GUI"

    1. On the **Scheduler** screen, select the item.
    2. Click **Build again**. The tip of the button names the version.

    **Build again** takes the newer of the version built last and the version whose job failed or was cancelled. The job follows the rules of a new version: the Scheduler can hold it, and an AI agent's item follows agent signing. A version that was built before gets a higher package version.

    **Build again** is not available when the item has no version yet, when a version is held, or while a job of the item waits or runs. The tip of the button shows why. If the catalogue does not list the version any more, the last check of the item tells you.

In the window, a right-click on a row of the Scheduler list opens a menu with **Edit**, **Build again** and the other actions of the buttons. See [The right-click menu of a list](jobs.md#the-right-click-menu-of-a-list).

## When a version is held

The Scheduler holds a new version, and does not build it, in these cases:

- The signature of its installer is not valid.
- Its signer is not the signer of the version before.
- The catalogue names a different publisher.
- An AI agent made or changed the item, and agent signing is set to **Ask**. Then a person must accept it.

An item that an AI agent made or changed shows **AI agent**. Its jobs follow agent signing. When you change its interval or times, it stays an item of the agent. To make it your item, click **Take over**. The application asks first. An AI agent then cannot change the item, and MCP asks the person before it removes the item.

A version whose job failed is not tried again. A newer version is.

When a person accepts a version, its signer and publisher are the ones that the next version is compared with. When only an AI agent accepted it, the job is a job of an agent, and the comparison does not change. So the next version of the new signer is held again. While agent signing is set to **Ask**, the acceptance of an agent builds nothing. The version stays held with its cause.

The list updates in one minute or less after a job ends or after you remove an item.

=== "GUI"

    The **Scheduler** tab shows one row for each item. The row shows the **Package**, its **Source** (WinGet), **Enabled** and the version built last. It also shows the last check and the next check, in local time.

    **Output** shows what the jobs of the item make: MSIX, AppGo or App Attach, with the disk format. A ready-made MSIX or APPX shows **Vendor package**. **Certificate** shows the certificate that the next job signs with. This is the certificate of the item. If the item has no certificate, it is the certificate of the job that was built last. An AppGo item shows **Not signed**, and a vendor package shows **Vendor signature**. If this host does not have the certificate, the column shows its thumbprint and "(not on this host)".

    On the **Scheduler** tab (Ctrl+2), the item shows a warning. Select it. Click **Accept** to build the version, or **Reject**. A rejected version is not tried again. **Check now** checks the selected item; **Check all** checks every item.

=== "CLI"

    ```powershell
    AppEngine.Cli schedule list
    AppEngine.Cli schedule accept <item-id> <version>
    AppEngine.Cli schedule reject <item-id> <version>
    AppEngine.Cli schedule check
    ```

## The Scheduler in Free

The Free edition has no Scheduler (`AP-LC-019`). A paid licence keeps the Scheduler for 30 days after its end date. When you remove the licence, or 30 days after a paid licence ends, the service switches every item off. In Free, the job of an item does not start. The items stay off when a licence comes back: switch on the items that you need.

=== "GUI"

    The **Scheduler** screen shows the items, and a line shows why the Scheduler is off. **Check all**, **Check now**, **Edit**, **Build again**, **Accept** and **Enabled** are not available. On the **Build** screen, **Schedule…** is not available, and its tip shows why. You can remove an item, and you can reject a held version.

=== "CLI"

    The Free edition has no `schedule` command (`AP-LC-011`). Remove an item on the **Scheduler** screen of the application window.

## Internet for the host

The service connects to the WinGet catalogue directly. If this host reaches the internet only through a proxy, write it in **Upstream proxy** (see [Internet for a worker](worker-internet.md)). The Scheduler uses it too. The proxy can be on the local network. With a proxy, the proxy decides which addresses the service reaches.
