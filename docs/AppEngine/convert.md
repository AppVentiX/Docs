# Convert an installer

A job converts one installer into one signed MSIX package. The Build screen and the `convert` command use the same checks and the same job. The service **AppventiX AppEngine** must run.

## Before the job: read the installer

You can see what AppEngine reads from an installer before you start a job.

=== "GUI"

    Click the **Build** tab (Ctrl+1). Drop an MSI or EXE on the page, or click **Select file…** (Ctrl+O).

    The box of the installer, in column 1, shows the file name, the size, the type and the full SHA-256. When AppEngine knows the installer framework with high confidence, the type names it, for example "Windows executable · NSIS". The question mark of the box explains the silent switch of the framework.

    The help of a setting is behind its blue question mark, at the right edge of its column. Point to the mark, click it, or press Tab to it. A line that stays on the screen is about your job now.

    An MSI is also read for a driver and for a scheduled restart. A driver refuses the job before a worker is used.

=== "CLI"

    `inspect` shows what the Build screen shows, and what `convert` uses with no options:

    ```
    AppEngine.Cli inspect D:\installers\7z2408-x64.msi
    ```

    `check` lists what stops a conversion, as the Build screen lists it. It starts nothing:

    ```
    AppEngine.Cli check D:\installers\7z2408-x64.msi --certificate-thumbprint <thumbprint>
    ```

    `check` takes the same options as `convert`. It does not ask for a free worker. With `--machine`, it checks that worker, but not if it is busy.

## An MSIX or APPX package

AppEngine does not convert an `.msix` or `.appx` file. On the Build screen, it tests the package as it is, as the Scheduler tests a vendor package from WinGet. Nothing is built or signed.

=== "GUI"

    Select the file with **Select file…**, or select an `msix` or `appx` installer with **From WinGet…**. A box under the file names the package, its version and architecture, its Publisher and its signer. The fields of a conversion are not shown.

    - **Output** is MSIX only. **AppGo** and **App Attach** are not available. AppEngine does not make them from a package.
    - **Install mode** is Silent only. **Interactive** is not available. The reason is under each choice.
    - **Build** starts one test job for the target in **Must run on**. The job installs the package on a clean worker, starts it and removes it, as **Test a package** does (see [Test a package](jobs.md#test-a-package)). When the package cannot run on the target, or no worker image can test it there, **Build** is not available and the screen shows why. Select another target.

    A package from WinGet gets the checks of the Scheduler first. Its signer must be its Publisher (`AP-PK-026`), and this host must trust the signer (`AP-PK-027`). A revoked certificate refuses it (`AP-PK-029`). The runtimes that the catalogue names must be in the Prerequisites library (`AP-PK-028`). When the test passes and the export is on, the package goes to the export folder with `SourceInfo.txt`. **Export** in column 2 turns the export on or off for this test; **Settings > Export** has the default and the locations. A file that you select gets the checks of **Test a package** and exports nothing.

    **Schedule…** adds a WinGet package to the Scheduler: see [A ready-made MSIX or APPX package](scheduler.md#a-ready-made-msix-or-appx-package).

    A bundle (`.msixbundle` or `.appxbundle`) is not tested yet. Select the `.msix` or `.appx` file for one architecture.

=== "CLI"

    `convert` and `check` refuse a package, and name the commands that test one. Use `test` (see [Test a package](jobs.md#test-a-package)):

    ```
    AppEngine.Cli test D:\packages\contoso.msix --target windows11
    ```

    An AI agent uses `test_package`.

## Set up the job

=== "GUI"

    The Build screen has three columns, and each column scrolls. The bar with **Build** stays at the bottom of column 3. Until you select a file, columns 2 and 3 are grey.

    ![The Build screen with an MSI selected: the installer and its identity in column 1, the target and engine in column 2, and the program, prerequisites and Build in column 3](images/build-screen.png)
    <!-- PICTURE build-screen.png: take again. The help is now behind question marks at the right -->

    Column 1 shows the file, its size and type, the full SHA-256, and a check box for the installer's folder:

    | Setting | What it does |
    |---|---|
    | **Installer folder** | "Include the other files and folders". Off by default: then only the installer goes to the worker. AppEngine ticks it for you when the `Media` table of the MSI names a cabinet beside the MSI. A line under the box shows which cabinet. When you remove the tick, AppEngine does not tick it again for this installer. A mark before the question mark tells you more: point to it, or press Tab to it. A warning mark tells you that the job fails. The MSI then needs a cabinet that is not included or not beside the MSI. An information mark tells you that other files are beside the installer and the job does not include them. The same text shows in the list above **Build**, with a button: **Include files** ticks the box. The marks do not turn **Build** off |

    The identity of the package is in column 1 too. You can change each value:

    - **Publisher**, **Name** and **Version** come from the installer. **FROM MSI** or **FROM EXE** marks a box that contains the value of the file. A value that you type wins. An MSI gives its ProductName, Manufacturer and ProductVersion. An EXE gives the product name, the company name and the product version of its version resource. An EXE that only wraps the installer gives none of them: then type them.
    - The version of an EXE is its file version in two cases. The first: the product version is the same digits with fewer dots, for example 8.981 for 8.9.8.1. The second: the product version is missing, or a package cannot have it. AppEngine does not use a file version of 0.0.0.0 or 1.0.0.0, or one with a different first number. If neither version is usable, the box stays empty. Type the version.
    - An EXE with no company name gives the name of its signer as the **Publisher**. AppEngine does not check the signature for this. The name is only a suggestion. A signer that signs for others, such as SignPath Foundation, gives nothing.
    - With an installer from WinGet, the version and the publisher of the catalogue take the place of the file version and the signer. The Name can contain the version of the installer. Then a short warning under **Name** shows that the package identity is made from the name and never changes. You decide; AppEngine changes nothing.
    - **Version** becomes four numbers, each 0 to 65535. Missing parts become zeros.
    - **Identity** shows under **Version**. It is remembered. The same application gets the same identity next time, so a new package is an update.
    - Some applications need a special setting. The [built-in recipe](recipes.md#built-in-recipes) of the application then sets it, and a message tells you when you select the installer. Paint.NET starts only with the package identity `dotPDNLLC.paint.net`: the recipe sets this name, and you see it in **Advanced**, **Package identity**.
    - **Manifest publisher**, under **Identity**, comes from the signing certificate, not from the **Publisher** field.
    - **Install command**, under the identity, shows the full command as the worker runs it.

    ![The Build screen with the 7-Zip EXE selected: publisher, name and version come from the EXE, and the arguments are /S](images/build-screen-exe.png)
    <!-- PICTURE build-screen-exe.png: take again. The help is now behind question marks at the right -->

    Columns 2 and 3 have the settings. You can use them after you select a file. Each setting has its label at its left:

    | Setting | What it does |
    |---|---|
    | **Install mode** | **Silent** runs the installer with its arguments. **Interactive** opens a window onto the worker, and you use the installer. See [Interactive installs](#interactive-installs) |
    | **Arguments** | Under **Install mode**. See the install parameters below |
    | **Must run on** | The target: "Windows 10 and 11", "Windows 11 only" or "Windows Server". "Windows 11 only" is the default. On a host with only a Windows 10 image, select "Windows 10 and 11". A target that no image of this host serves is grey, and you cannot select it. Its tooltip shows which worker adds it. An image counts when it exists, also when its worker is busy or off. When only one target has an image, a new form selects it. A target that a recipe, a Scheduler item, a new version or an earlier job brings stays selected, and **Build** refuses it. With no image on this host, no target is grey. "Captures on …" beside **Build** names the image that the target needs |
    | **Machine** | **Automatic** lets AppEngine select a free worker when the job starts. It looks at the images for the target in order: the healthiest first, then the most recently calibrated. It takes the first free worker of an image that can build the job. Or select one worker. **Recommended** marks the worker that Automatic would select for the selected **Engine** and **Install mode**. The mark moves when you change one of them. **busy** marks a worker that runs a job. A job for a busy worker waits in the queue for that worker. A worker that the job cannot use is in the list too, without the mark. For example, its agent is too old for the job. With the **CIM** disk format, the list leaves out a worker of a build below 26100. The planner would refuse it (`AP-PK-030`) |
    | **Signing** | The certificate or Azure profile. A self-signed certificate shows **SELF-SIGNED** |
    | **Engine** | The conversion engine of the job. Change it in **Advanced…**, under **Priority**. The default is in [Settings](settings.md#jobs). The built-in engine is experimental. It is the default until you save another one. An upgrade keeps a default that you saved. **Built-in (experimental)** is AppEngine's own engine. It records what the installer changes, also across restarts of the worker, and writes the package on the host. It needs a worker whose image records the engine; other workers refuse the job (`AP-IM-026`). **Update** the worker to add it. A new version of an application uses the engine of the earlier job |
    | **Recipe** | **None** by default, or a recipe of this host. The line under the list shows its SHA-256. When the library is empty but this host has recipes of earlier jobs, the box shows that they are under **Built before**. A new version of an application shows the recipe of the earlier job; **None** removes it. See [Recipes](recipes.md) |
    | **Built before** | A line above the form, when a job on this host built the same file, the same application or an application with the same name. **Fill from it** puts the settings of that job into the form; **Choose...** selects another kept recipe. The certificate and the output stay. See [Built before](recipes.md#the-recipes-of-earlier-jobs-built-before) |
    | **Program to start** | In column 3. One of three. **Automatic**, the default: the job makes an application from each shortcut that the installer makes. The start test starts the application with the name of the product, or else the application of the desktop shortcut: see [Which program the start test starts](#which-program-the-start-test-starts). **This program**: the job adds an application on the program that you select in the list or type, for example `Contoso\Tool\tool.exe`, and the start test starts it. **No application**: the package gets no application. See [The program to start](#the-program-to-start) |
    | **No application** | The package gets no application, so nothing in it can start. Only a service or a shell extension in it still works. The job installs the package on the worker and removes it again, instead of the start test, and warns |
    | **Prerequisites** | In column 3. Tick the prerequisites for this job only. They are in a drop-down; its face shows how many you selected. Open it with Enter, Space or Alt+Down, tick with Space, close it with Esc. **Library…** opens the **Prerequisites** tab |
    | **Internal application** | In column 3, under **Prerequisites**. Off by default. Tick it for your own application. The improvement data then has no name and no version for its jobs, and records that the application is internal. Nothing else changes. See [Settings](settings.md#improvement-data) |

    **Arguments** is under **Install mode**. **More** and **Logs** are at the bottom of column 2. **More** has **MSI properties…**, **Add transform…** and **Advanced…** in one row, and each opens a window. Lines under them show what the job has, for example "MSI properties: 1 of 2 on."

    ![Column 2: More with MSI properties…, Add transform… and Advanced… in one row, and Logs](images/build-parameters.png)
    <!-- PICTURE build-parameters.png: take again. The help is now behind question marks at the right -->

    | Parameter | What it does |
    |---|---|
    | **Arguments** | Filled in for a known framework, for example `/qn` for an MSI. The installers of 7-Zip and WinRAR are recognised and get `/S`. Until you edit them, the box has a border in the warning colour. A note under it asks you to check them for your installer |
    | **Add transform…** | MSI only. Opens the **Transforms** window. Tick the `.mst` files to apply, or click **Browse…** to select others. Then click **Use these**. When transforms are beside the MSI and none is ticked, an information mark shows at the right of the **Transforms** line, and a line above **Build** tells you. Its button **Apply transform** ticks the one transform. With more than one, **Select transforms** opens the **Transforms** window |
    | **MSI properties…** | MSI only. Opens a window, where `REBOOT=ReallySuppress` is ticked. The window has the full list of public properties of the installer, with a filter. Click **Use these**. A value with a tab is put in quotes. A value with a line break cannot go on the install command: the screen shows "Remove the line break from the value of `<NAME>`." |
    | **Logs** | **Collect logs** is on by default: the job collects the installer log and the conversion log. Add other log paths, one on each line. The question marks explain what the job collects |
    | **Updates** | **Turn off automatic updates where known** is on by default. See [Turn off automatic updates](#turn-off-automatic-updates). An AppGo package does not have it |

=== "CLI"

    ```
    AppEngine.Cli convert <installer> [options]
    ```

    | Option | Build screen | What it does |
    |---|---|---|
    | `--target <target>` | **Must run on** | `Windows11Only` (default), `Windows10And11` or `WindowsServer`. On a host with only a Windows 10 image, a job without `--target` is refused: "No image can build for Windows 11 only". Give `--target Windows10And11` |
    | `--machine <name>` | **Machine** | The worker to use, by name. See `machines`. A job for a busy worker waits for it |
    | `--certificate-thumbprint <thumbprint>` | **Signing** | Necessary when the host has more than one certificate |
    | `--signing-profile <id>` | **Signing** | An Azure profile that passed **Test**, instead of a certificate |
    | `--engine <engine>` | **Engine** | `mpt` for Microsoft's MSIX Packaging Tool, or `builtin` for the built-in engine (experimental). Without it, the default of **Settings > Jobs**. A name that AppEngine does not know is refused before a worker is touched (`AP-IM-025`) |
    | `--application <path>` | **Program to start** | The program that the package starts, as a path that ends in `.exe`. `inspect` lists the programs of an MSI |
    | `--no-application` | **No application** | Builds the package with no application. The job installs and removes it instead of the start test |
    | `--internal` | **Internal** | Keeps the name of your own application out of the improvement data |
    | `--include-folder` | **Installer folder**: "Include the other files and folders" | Sends the other files and folders in the installer's folder |
    | `--interactive` | **Install mode** | You use the installer in a window onto the worker. See [Interactive installs](#interactive-installs) |
    | `--arguments <text>` | **Arguments** | Necessary for an EXE, for example `"/S"` |
    | `--msi-property <NAME=VALUE>` | **MSI properties…** | MSI only. You can give it more than once. A value with a tab is put in quotes. A value with a line break is refused: `check` shows "Remove the line break from the value of `<NAME>`." |
    | `--transform <path>` | **Add transform…** | MSI only. Applied in the order given |
    | `--prerequisite <PRQ-nnn>` | **Prerequisites** | You can give it more than once |
    | `--turn-off-updates <choice>` | **Turn off automatic updates where known** | `on` by default, unless the recipe or the earlier job has `off`. See [Turn off automatic updates](#turn-off-automatic-updates) |
    | `--no-install-log` | **Logs** | Does not collect the verbose conversion log |
    | `--collect-log <path>` | **Logs** | A log file in the worker to collect. You can give it more than once |
    | `--name <text>` | **Name** | Default: the ProductName of the MSI or of the version resource of the EXE |
    | `--publisher <text>` | **Publisher** | Default: the Manufacturer of the MSI, or the CompanyName of the EXE. An EXE with no CompanyName gives the name of its signer |
    | `--package-version <version>` | **Version** | Default: the ProductVersion of the MSI or of the EXE, or the FileVersion of the EXE |

    `inspect` gives the source of each value: the ProductVersion, FileVersion or CompanyName of the EXE, or its signature.

    [Advanced settings](#advanced-settings) lists the options for the values of the **Advanced** window. [Command line](command-line.md) has all options.

## The output: MSIX, AppGo or App Attach

A job makes one package. **Output** is the first row of column 2:

- **MSIX**: a signed MSIX package. The job starts it on a clean worker before it ends. This is the default.
- **AppGo**: an AppventiX AppGo package, one `.appgo` file. The AppGo Capture Tool of AppventiX records the
  installation. The host names the file `<PackageName>_<Version>.appgo` from the job's package name and four-part
  version, for example `7-Zip-26.03-x64-edition_26.3.0.0.appgo`. It does not use the name that the tool gave. An AppGo package is for Windows 11 only. The job does not sign the package. It starts the package on a clean worker
  before the job ends: see [The start test of an AppGo package](#the-start-test-of-an-appgo-package).
- **App Attach**: an App Attach image of the signed MSIX package, as a VHDX or CIM file, with an AppventiX
  `.appattach` file. The job builds, signs and tests the MSIX package as usual. Then the host writes the image from
  it. No Microsoft tool is used. The worker then starts the package from the image. The `.appattach` file takes at
  most 100 applications and 32 MiB of icons in all. A package over a limit fails the job (`AP-PK-035`).

For AppGo and App Attach, select the **Disk format**:

- **VHDX** (the default).
- **CIM**. A CIM job needs a worker of Windows 11 24H2 (build 26100) or later. AppEngine gives the job the worker
  with the lowest such build. When no worker has that build, the job is refused (`AP-PK-030`).

An AppGo job is silent. It cannot be interactive, continue from an earlier capture, or test a package. A recipe fills
the values of the job, and its exclusions go to the AppGo Capture Tool. Its other packaging rules are for MSIX and are
not used. The job installs its prerequisites
before the capture.

An App Attach job is an MSIX job first: it needs a signing certificate, and every MSIX setting applies. A VHDX image
runs on the targets of the MSIX package. A CIM image runs on Windows 11 only. An App Attach job cannot be signed with a
test certificate of an AI agent, and cannot test a package (`AP-PK-030`). Retry signing and Sign for release are not
offered for an App Attach job: build it again.

After the smoke test of the MSIX package, the worker goes back to its baseline once more. It mounts the image, stages
and registers the package from it, and starts its application. This takes about a minute more than an MSIX job. When
the worker cannot stage the package from the image, the job stops with `AP-PK-036`. When the application does not
start, it stops with `AP-PK-037`.

=== "GUI"

    Click **AppGo** in the **Output** row. **Disk format** shows under it. The MSIX settings are not used for AppGo:
    **Engine** and **Signing** go away, and **Publisher**, the identity and **Program to start** are grey.
    **Must run on** must be **Windows 11 only**.

    For App Attach, click **App Attach** in the **Output** row. **Disk format** shows under it. The MSIX settings stay,
    with **Signing**. For CIM, set **Must run on** to **Windows 11 only**.

=== "CLI"

    Give `--output appgo`, and `--disk-format cim` for CIM. Without `--target`, the target is `windows11only`.
    An AppGo job needs no certificate.

        AppEngine.Cli convert D:\Installers\7z2603-x64.msi --output appgo --disk-format cim

    `check` takes the same options. `schedule add` takes `--output appgo` and `--disk-format`, and then needs no
    `--signing-profile`. MCP `convert`, `check_job` and `schedule_package` take `output` and `diskFormat`.

    For App Attach, give `--output appattach`, and `--disk-format cim` for CIM. Without `--target`, a CIM job gets
    `windows11only`. Name the certificate as for an MSIX job.

        AppEngine.Cli convert D:\Installers\7z2603-x64.msi --output appattach --disk-format vhdx --certificate-thumbprint <thumbprint>

    `check`, `schedule add` and MCP `convert`, `check_job` and `schedule_package` take the same values.

### The start test of an AppGo package

After the capture, the worker goes back to its baseline. The job installs the package there, starts it, checks that it
still runs, and removes it. It starts the program that the job named, else the main program of the package, else the
first shortcut. A package with only a service is tested by that service. A package with no program is installed and
removed, with a warning.

- The test uses a test file that the AppGo Capture Tool writes in the same capture. The job deletes it on the worker and
  on the host. It is never in the output folder, the export or the support bundle.
- A test that fails fails the job: `AP-PK-038` when the package does not install, `AP-VF-002` or `AP-VF-003` when it
  does not start or does not stay open. The `.appgo` file is then not in the output folder and is not exported. It
  stays in the job folder, and the job names it.
- With VHDX, the host checks that the test file has the bytes of the `.appgo` file in it. It does not check the program
  in front of them. With CIM, the job warns: "The application was tested, not the CIM image."
- A build of the AppGo Capture Tool that writes no test file gives a package with the warning "Not tested", and the
  reason. Test that package with AppventiX before you give it to users.
- A worker with an agent that is too old is refused (`AP-IM-030`). Update it on the **Workers** screen.
- For a short time, the drive of the working directory needs about twice the size of the `.appgo` file. With less, the
  job stops and shows the drive.

## The program to start

A package starts a program through an application in its manifest. AppEngine makes an application from each shortcut that the installer makes. An installer with no shortcut gives a package with no application, and the job fails with `AP-PK-005`.

For an MSI, AppEngine reads the shortcuts before the job, with the ticked transforms. A shortcut to a document or a folder does not count. A shortcut to the program of a service does not count either: a service program that Start shows is not an application. When the MSI installs a program and no shortcut starts one, the job is refused with `AP-AN-015` before a worker starts. The message shows the programs that the MSI installs: the first ten, then "and N more". Each path is a path that `--application` takes. Then select the program, or select **No application**. An MSI that installs a service is not refused: the package has the service. When a custom action of the MSI runs one of its own programs, `AP-AN-015` is only a note, and the job goes on: that program can make the shortcut. If the package then has no application, the job fails with `AP-PK-005`, and the detail shows the programs.

For an EXE installer, AppEngine cannot read the shortcuts first. Give the program only when you know that the installer makes no shortcut.

The job finds the program in the package by the end of its path. So the program is found also when the installation folder is different. When two files agree with the path, give more of it. The application stays on the Start list, with the name of the package. When the capture already has an application on the same program, the job keeps it. In both cases the job puts the application first, and the start test starts that program. When the capture hid the application in Start, the job shows it.

=== "GUI"

    Under **Program to start**, select one of three:

    - **Automatic** (the default). The job makes an application from each shortcut that the installer makes.
    - **This program.** Select the program in the list under it, or type its path. A click in the field, Alt+Down or F4 opens the list. When the list is empty, a line in it tells you to type the path. For an EXE installer, type the path. When you select or type a program, **This program** turns on. With no program, the screen shows "Select or type the program to start." and **Build** is not available.
    - **No application.** The package gets no application, so nothing in it can start. Only a service or a shell extension in it still works. Instead of the start test, the job installs the package on the worker and removes it. The screen shows this text only when **No application** is on.

    When an MSI shows `AP-AN-015`, select **This program** and a program, or **No application**. AppEngine does not select a program for you. A new version of an application takes the choice of the earlier job.

=== "CLI"

    ```
    AppEngine.Cli inspect setup.msi
    AppEngine.Cli convert setup.msi --application "Contoso\Tool\tool.exe"
    AppEngine.Cli convert setup.msi --no-application
    ```

    `inspect` shows **Shortcuts** and **Programs** for an MSI. `--application` and `--no-application` cannot go together.

### Which program the start test starts

The start test starts one application. The job selects it one time, with these rules in this order. The first rule that finds an application wins:

1. The program that the job names: **Program to start** on the **Build** screen, `--application` on the command line, or the `application` field of a recipe. The job shows an application that the capture hid, so the start test can start it.
2. An application with a shortcut that has the name of the product. The product name is the name of the job: the ProductName of the MSI, or the name that you give. The job compares words. It ignores upper and lower case, version numbers, words such as `64-bit` or `x64`, and punctuation. For PuTTY 0.85, the shortcut `PuTTY` has the product name `PuTTY release 0.85 (64-bit)`, and `PuTTYgen` does not. When more than one shortcut matches, the one with the most words wins.
3. The application of the desktop shortcut.
4. The first other application. The application with the fewest folders in the path of its program comes first. At the same depth, the order of the paths decides. Helpers come last: an uninstaller, a help file, a readme or a web link.

Rules 2 to 4 use only applications that Start shows and that are not the program of a service. The job puts the selected application first in the package.

The job log has one line before the start test: "The start test starts …". It names the application, its program, the rule that selected it, and how to select another. When the application does not start (`AP-VF-002`, `AP-VF-003`), the job fails, and the failure names the application too. The start test does not try another application: that would pass a package whose main application does not start. To start a different program, give it in **Program to start**, with `--application`, or in the recipe, and build again.

Some installers for all users install only another installer, for example the MSI of GitHub Desktop. The job then stops before the start test with `AP-PK-044`, and the message tells you which installer to use. When AppEngine is not sure, the job continues. The job log has a line about it, and `AP-VF-003` shows the same line.

## Turn off automatic updates

An application in an MSIX package cannot update itself: its folder is read-only, and a new version comes as a new package. So the job turns off the application's own updater in the package, for the applications that AppEngine knows. The choice **Turn off automatic updates where known** is on for each new job. A recipe, a Scheduler item and a new version of a job keep it.

These are the applications with a built-in recipe, listed in [Disabling updates in your package](disabling-updates.md), and the applications whose recipe has its own switch. Other applications stay as they are. The job uses the first one that it finds:

1. The switch in the recipe of the job. It is `afterInstall.updates`. See [After the installer](recipes.md#after-the-installer).
2. A [built-in recipe](recipes.md#built-in-recipes) that matches the name, the publisher and the version of the installer.

When your recipe has no switch and the job uses the built-in rule, the job log tells you. To change that, add your own switch to the recipe, or set `turnOffUpdates` to `false` in it.

The capture sets registry values and adds files after the installer, and it leaves updaters out. A built-in recipe never replaces a file that the installer made. The job keeps that file, and shows that it cannot confirm that the updates are off. Then AppEngine reads the finished package to see whether each part is there.

=== "GUI"

    The detail of the job on the **Jobs** screen shows what the job did. When it found updaters, **Leave out in a new version** opens the **Build** screen with that job. The updaters are in the additional exclusions of the **Advanced** window, where you can remove one.

    When your recipe has no switch, a line under the recipe on the **Build** screen shows that the built-in rule is used.

=== "CLI"

    `convert` shows what the job did when it ends. With `--json`, it is in `updates`. To leave out an updater, give the rule that the result shows:

    ```
    AppEngine.Cli convert <installer> --exclude "SERVICE\ContosoUpdate"
    ```

| The result shows | Meaning |
|---|---|
| Turned off with the built-in recipe | The package has every part of the switch. The result gives the date and the application version that AppventiX tested it with |
| Turned off with the switch in your recipe | The package has every part of your switch. AppventiX has not tested it, so check the application |
| The application has no update function | Nothing to turn off, for example in 7-Zip |
| The job cannot confirm that they are all off | This is only information, and the job passes: a packaged application cannot update itself anyway. The result shows each part that is not in the package. The usual causes are a worker with an older agent ([update the worker](maintain-images.md)) and an application in a different folder |
| AppEngine has no switch for this application | The job turns nothing off, and the job log shows the application. This is only information. You can ask AppventiX to add the application: open an issue on <https://github.com/AppventiX/AppEngine-Releases/issues/new> and give its name, vendor and version. The result lists the items in the package that look like updaters: services, scheduled tasks and programs. AppEngine judges them by their names only, so check each one |

## Advanced settings

These settings apply to one job. When you select another installer, or remove the installer, they go back to the defaults. The certificate, the target, the machine and the install mode stay.

| Setting | What it does |
|---|---|
| Priority | How soon a free worker takes the job. See [Start the job](#start-the-job) |
| Engine | The conversion engine of the job. See [Set up the job](#set-up-the-job) |
| Network mode | What the worker reaches while the job runs. Only host-only is available |
| First-start capture | The job starts the application one time after the installer. The package then also contains what the application writes at the first start |
| First-start settle time | How long the application runs at that first start before the job closes it. Used only with First-start capture |
| Valid installer exit codes | The exit codes that mean success. 3010 and 1641 are refused here: the job handles a restart request itself |
| Additional exclusions | Files, folders or registry keys that the capture leaves out, in addition to the other exclusions. A rule is as on [Settings > Exclusions](settings.md#exclusions): a full path, `%USERPROFILE%\...`, `HKLM\...`, `HKCU\...` or `SERVICE\name` |
| Internet hosts | The hosts that the worker reaches through the host proxy while it installs. See [Internet for a worker](worker-internet.md) |
| Minimum free disk space | The free space that the worker needs before the capture |
| Packaging tool timeout | How long the packaging tool can take |
| Restarts | How many times the worker can restart during a capture with the built-in engine. The installer, you or a shutdown can cause a restart. One restart more stops the job with `AP-IN-020` |
| Wait after a restart | How long a capture with the built-in engine waits for the worker after a restart or a shutdown. If the worker is off, start it in this time. A restart that installs updates can take longer |
| AppGo files | The limits on the files beside an `.appgo` file. See [Where a finished package is](#where-a-finished-package-is) |
| Data of the user | For AppGo only. See [User settings and user files](#user-settings-and-user-files-appgo) |
| Package identity | The Name of the package. To Windows, a different Name is a different application |
| Export the package | Copies the package to export locations of the list. See [Export packages](export.md) |
| Give up on the export after | How many minutes the export may move no data before the job gives up on it. See [How long an export may take](export.md#how-long-an-export-may-take) |
| Package Support Framework | Puts PSF in front of the programs of the package. On by default for an MSIX job. See [Package Support Framework](settings.md#package-support-framework). Without the PSF of the job on this host, the job waits in the queue until it is there (`AP-PK-011`). An AppGo job does not use PSF |
| PSF for this job | Which PSF the job puts in its package, and how its fixups are chosen. Automatic: Tim Mangan's PSF, with the fixups that detection finds. Tim Mangan's PSF: file redirection for each program. Microsoft's PSF: the launcher only, until you set fixups by hand. Without a choice, the job uses the `psfKind` of its recipe, else the PSF that **Settings > Jobs** selects. A job of **New version** keeps the PSF of the earlier job |
| PSF by hand | The fixups of the job, and the arguments, working folder and scripts of an application. See [Set the PSF of an application by hand](#set-the-psf-of-an-application-by-hand) |

=== "GUI"

    On the **Build** screen, click **Advanced…**, under **More** in column 2. The **Advanced** window opens, with these cards from top to bottom.

    | Card and field | What you set | Default |
    |---|---|---|
    | **PRIORITY AND ENGINE**: **Priority** | **Low**, **Normal** or **High** | **Normal** |
    | **PRIORITY AND ENGINE**: **Engine** | **Packaging tool** or **Built-in (experimental)** | [Settings > Jobs](settings.md#jobs) |
    | **CAPTURE**: **Network mode** | Read only | **Host only** |
    | **CAPTURE**: **First-start capture** | Tick **Start the application one time after the installer** | Not ticked |
    | **CAPTURE**: **First-start settle time** | 1 to 600 seconds | 20 |
    | **CAPTURE**: **Valid installer exit codes** | Numbers with commas or spaces between them. At least one | `0` |
    | **CAPTURE**: **Additional exclusions** | One rule on each line | None |
    | **INTERNET**: **Internet hosts** | One host on each line | None, host only |
    | **LIMITS**: **Minimum free disk space** | 1 to 1024 GB | 10 |
    | **LIMITS**: **Packaging tool timeout** | 5 to 480 minutes | 40. For an interactive install, 120 |
    | **LIMITS**: **Restarts** | 1 to 10 | 3 |
    | **LIMITS**: **Wait after a restart** | 5 to 30 minutes | 5 |
    | **APPGO FILES**: **All files together** | 1 to 1024 GB | [Settings > Jobs](settings.md#jobs), else 4 |
    | **APPGO FILES**: **Most files** | 1 to 10000 files | [Settings > Jobs](settings.md#jobs), else 100 |
    | **APPGO FILES**: **Data of the user** | Tick **User settings: a zip for the Management Console, beside the .appgo file** or **User files: put them in the package** | [Settings > Jobs](settings.md#jobs), else not ticked |
    | **PACKAGE**: **Package identity** | 3 to 50 characters: letters, digits, `.` and `-`. It does not start or end with `.`, and is not a device name such as `CON` | Empty: made from the application name |
    | **PACKAGE**: **Export the package** | Tick or clear. With more than one location, tick the locations in the list under it | Ticked when [Settings > Export](export.md) has a default location |
    | **PACKAGE**: **Give up on the export after** | 1 to 1440 minutes without progress | **Settings > Export**, else 30 |
    | **PACKAGE**: **PSF for this job** | **Automatic**, **Tim Mangan's PSF**, **Microsoft's PSF** or **Off**. It is next to **Package Support Framework**. It is not available for an AppGo job | The PSF that [Settings > Jobs](settings.md#jobs) selects, or the `psfKind` of the recipe, else **Automatic** |
    | **PACKAGE**: **Set fixups by hand** | Tick, then click **Add a fixup** | Not ticked |
    | **PACKAGE**: **Arguments, folder and scripts** | Click **Add an application** | None |

    - A question mark at the right of a setting explains it. Point to it, click it, or go to it with Tab.
    - The **APPGO FILES** card shows only when **Output** is **AppGo**. Then **PSF for this job** is not available, and a line shows why.
    - **Export the package** is not available while the list of export locations is empty. **Give up on the export after** is not available when the job does not export.
    - Below the first card, a mark at each value names its source, for example **PRODUCT DEFAULT**, **FROM SETTINGS** or **OVERRIDDEN FOR THIS JOB**.
    - A **Package identity** that differs from the last build of the application gives a warning in column 1 of the Build screen. **Build** stays available. Users with the old package do not get the new package as an update.
    - **OK** keeps the changes for this job. It is not available while a value is wrong. **Cancel** (Esc) keeps none. **Reset to defaults** clears your changes, and sets **Normal** and the default engine.

=== "CLI"

    Give these options to `convert` or `check`.

    | Setting | Option | Allowed values | Default |
    |---|---|---|---|
    | Priority | `--priority <priority>` | `low`, `normal`, `high` | `normal` |
    | Engine | `--engine <engine>` | `mpt` (the packaging tool), `builtin` | **Settings > Jobs** |
    | First-start capture | `--first-launch` | The option turns it on | Off |
    | First-start settle time | `--settle-seconds <n>` | 1 to 600 | 20 |
    | Valid installer exit codes | `--exit-codes <list>` | Numbers with commas or spaces between them | `0` |
    | Additional exclusions | `--exclude <path>` (repeatable) | One rule each | None |
    | Internet hosts | `--internet-host <name>` (repeatable) | One host each | None |
    | Minimum free disk space | `--min-free-disk-gb <n>` | 1 to 1024 | 10 |
    | Packaging tool timeout | `--timeout-minutes <n>` | 5 to 480 | 40, with `--interactive` 120 |
    | Restarts | `--restarts <n>` | 1 to 10 | 3 |
    | Wait after a restart | `--restart-wait-minutes <n>` | 5 to 30 | 5 |
    | AppGo files | `--appgo-files-gb <n>`, `--appgo-files-most <n>` | 1 to 1024, and 1 to 10000 | **Settings > Jobs**, else 4 and 100 |
    | Data of the user | `--appgo-user-settings`, `--appgo-user-files`, and the `--no-` forms | On or off | **Settings > Jobs**, else off |
    | Package identity | `--package-name <name>` | 3 to 50 characters: letters, digits, `.` and `-` | Made from the application name |
    | Export the package | `--export`, `--no-export`, `--export-to <name>` | Names of the list of export locations | The default locations |
    | Give up on the export after | `--export-idle-minutes <n>` | 1 to 1440 | **Settings > Export**, else 30 |
    | Package Support Framework | `--psf`, `--no-psf` | On or off | On, unless the recipe turns it off |
    | PSF for this job | `--psf-kind <psf>` | `automatic`, `timmangan` or `microsoft` | The `psfKind` of the recipe, else **Settings > Jobs** |
    | PSF by hand | `--psf-fixups <file>` | A JSON file | None |

    Network mode has no option.

    `--psf-kind` wins over the `psfKind` of the recipe. It does not turn PSF on, and it is refused with `--no-psf`. `check`, `batch` and `schedule add` take it too. A job of `--from-job` keeps the PSF of the earlier job.

    A `--package-name` that differs from the last Name of this application is refused. Add `--change-identity` to build it. Users with the old package do not get the new package as an update.

### Set the PSF of an application by hand

The Package Support Framework (PSF) can change how a program starts and what it can write. Detection chooses the fixups of a job. Set them by hand when the application needs something else. The choices are those of the **PSF Fixups** page of the MSIX Packaging Tool.

**Fixups** replace the fixups that detection finds. With no fixup in the list, the package gets the launcher only. A fixup loads in each process with the name of the program.

| Fixup | What it does | Tim Mangan's PSF | Microsoft's PSF |
|---|---|---|---|
| `MFRFixup` | Redirects writes into the package to a copy for each user | Yes | No |
| `FileRedirectionFixup` | Redirects the files of your rules: a location, a folder and file patterns | Yes | Yes |
| `RegLegacyFixups` | Changes how the program opens, deletes or finds registry keys | Yes | Yes, without `JavaBlocker` and `HKLM2HKCU` |
| `EnvVarFixup` | Gives the program an environment variable | Yes | Yes |
| `DynamicLibraryFixup` | Tells the program where a DLL of the package is | Yes | Yes |
| `TraceFixup` | Records the calls of the program, to find a problem | Yes | Yes |

The file patterns are regular expressions. The first rule that matches a file is used, so put exclusions first. Microsoft's `FileRedirectionFixup` on all files stopped some programs on Windows 11 25H2. Use a folder or a narrower pattern.

**Arguments, folder and scripts** belong to one application. They work with each PSF, also on **Automatic**, and they do not change the fixups.

- The **arguments** and the **working folder** replace those of the shortcut. Leave a field empty to keep them. With Microsoft's PSF, each has 255 characters at most.
- The **start script** runs before the program, and the **end script** after it. A script is a PowerShell file (`.ps1`) of 1 MB at most, in the folder of the installer. The job puts it in the package.
- PowerShell starts a script with the execution policy `RemoteSigned`. A policy of your domain still wins.
- Only one script of a package can run one time only.
- The program waits for the start script, unless you clear that choice. An error in the script does not stop the program. With `stopOnScriptError`, the program does not start when PowerShell does not start, or when the time limit of the script ends.
- A script that is not there, or an application or a program that the package does not have, stops the job with [`AP-PK-043`](error-codes.md).

You can set fixups, arguments and scripts before the first job of an application. Name the application in one of these ways:

- **An application from the list.** The list has the applications of the last package of this application. A package that failed its start test is correct too.
- **A program that you type**, such as `Contoso.exe`, or its path in the package, such as `VFS\ProgramFilesX64\Contoso\Contoso.exe`. The job looks for it in the package. If no application starts it, the job stops with [`AP-PK-043`](error-codes.md), and the message shows the programs of the package. The list then has them too. If more than one application starts it, each of them gets the settings.
- **All applications.** A fixup then loads in each process of the package. A fixup of one application replaces the same fixup of all applications. Arguments, folder and scripts go to each application that has no settings of its own.

=== "GUI"

    1. Select the installer on the **Build** screen, and click **Advanced…**.
    2. In **PSF for this job**, select a PSF.
    3. For a fixup, tick **Set fixups by hand**, and click **Add a fixup**. Select the **Application**, **All applications**, or **Type a program…** and fill in **Program**. Then select the **Fixup**, and fill in its fields. **Start from detected** fills the list with the fixups that detection found in the last job. It is available after a job of this application with detection.
    4. For arguments, a working folder or a script, click **Add an application** under **Arguments, folder and scripts**. Select the **Application** in the same way, and fill in the fields. The script lists have the `.ps1` files in the folder of the installer, and in the folders below it, two levels at most.
    5. Click **OK**. While a row is not complete, **OK** is not available, and a line shows what the row needs.

=== "CLI"

    Give a JSON file to `convert` with `--psf-fixups <file>`. It can have `fixups`, `applications`, or both. A list in place of the object is the same as `fixups`.

    ```json
    {
      "fixups": [
        { "fixup": "fileredirection", "process": "App", "config": { "redirectedPaths": {
            "packageRelative": [ { "base": "VFS\\ProgramFilesX64\\Contoso\\Logs", "patterns": [ ".*\\.log" ] } ] } } }
      ],
      "applications": [
        { "application": "APP", "executable": "VFS\\ProgramFilesX64\\Contoso\\App.exe", "arguments": "/quiet",
          "startScript": { "scriptPath": "start.ps1", "runOnce": false, "timeout": 60 } }
      ]
    }
    ```

    - `fixup` is `mfr`, `fileredirection`, `reglegacy`, `envvar`, `dynamiclibrary` or `trace`. `process` is a regular expression on the process name without `.exe`, and `.*` is every process. In place of `process`, `"program": "Contoso.exe"` names a program of the package. `config` is the configuration that the PSF documents.
    - `application` is the Id of the application in the manifest, or `*` for all applications. `executable` finds it when a new version gives it another Id. Without `application`, `executable` names a program of the package. The other keys are those of PSF: `arguments`, `workingDirectory`, `inPackageContext` (Microsoft's PSF), `startScript`, `endScript` and `stopOnScriptError`.
    - A script has `scriptPath`, `scriptArguments`, `runInVirtualEnvironment` (Tim Mangan's PSF), `runOnce`, `showWindow`, `timeout` in seconds, and for a start script `waitForScriptToFinish`. Without `runOnce`, it runs one time only.
    - A recipe has the same lists as `psfFixups` and `psfApplications` in `build.advanced`.

## Start the job

=== "GUI"

    To change the priority, click **Advanced…** in column 2. Select **Priority** at the top: **Low**, **Normal** (the default) or **High**, and click **OK**. Then click **Build** at the bottom of column 3.

    ![Advanced: Priority with Low, Normal and High, and Engine under it](images/build-priority.png)

    - If **Build** is not available, the bar at the bottom of column 3 shows each reason on its own line. Each has a red warning mark. Under the reasons, at the left of **Build**, "Captures on …" names the image that the target needs.
    - If the **Build** tab is grey, the host needs preparation first.
    - Lines with an orange warning mark are notes that block nothing. For example, an MSI that declares a service (`AP-AN-011`), or that schedules a restart (`AP-AN-010`).

    The job goes into the queue of the service, and starts when a worker is free. The **Jobs** screen opens with the job selected, and the Build screen is clear again ("Select an installer."). To build the next package, click the **Build** tab or press **Ctrl+1**. The signing certificate, the target, the machine, the engine and the mode stay. **Schedule** clears the screen in the same way.

    When the queue refuses the job, the form stays, and the line under the bar shows why.

    Some faults of this host are fixed on **Settings**, such as a missing PSF. Then a note above **Build** shows "The job waits in the queue:", with the PSF and `AP-PK-011`. **Build** stays available. The job keeps its place in the queue, and starts when you fix the fault: see [A job waits for the host](#a-job-waits-for-the-host).

    To stop a job, select it on **Jobs** and click **Cancel job**. For the state of the job, see [After Build: Notifications](jobs.md#notifications).

=== "CLI"

    Run from an elevated prompt:

    ```
    AppEngine.Cli convert D:\installers\7z2408-x64.msi --certificate-thumbprint <thumbprint> --target Windows10And11 --export
    ```

    For an EXE, give the name, publisher, version and silent arguments:

    ```
    AppEngine.Cli convert D:\installers\setup.exe --name "Contoso Editor" --publisher Contoso --package-version 4.2 --arguments "/S" --certificate-thumbprint <thumbprint> --json
    ```

    The job goes into the queue of the service, and starts when a worker is free. `--priority low|normal|high` sets how soon a free worker takes it. The command shows the job log while it runs, then the result. The exit code tells a script the result: 0 is built, 1 is refused, 2 is failed. See [Exit codes](command-line.md#exit-codes).

    With `--no-wait`, the command gives the job ID when the job is in the queue, and does not wait. `status <job-id>` shows the job later, and `status <job-id> --wait` waits for its end. A job that waits for a fault of this host stays in the queue: see [A job waits for the host](#a-job-waits-for-the-host).

    The first Ctrl+C cancels the job, and the service puts the worker back. A second Ctrl+C ends the program at once.

The **Jobs** screen shows each job and its log, from the window, the command line and MCP.

### A job waits for the host

A fault of the host itself keeps a job in the queue. A fault of the job is refused at once. Today one host fault keeps a job in the queue: the PSF of the job is not on this host, or its files cannot be used (`AP-PK-011`). The PSF of the job is the one of **PSF for this job** or `--psf-kind`, else the one of the recipe, else the one that **Settings > Jobs** selects. No other missing tool keeps a job in the queue. `AP-SG-010` is still a refusal.

- The **Build** screen, `check`, `convert`, `batch` (once for each item) and MCP show that the job will wait, before it goes into the queue: "The job waits in the queue:" and the fault.
- The job shows **Queued** and "Waiting:" and the fault. It keeps its place. The queue checks again every 30 seconds.
- Download the PSF on **Settings > Media**. With no internet, use **Copy link** and **Add file…** on its row: see [Media](settings.md#media). The job then starts.
- Cancel the job while it waits, or give `--no-psf` to a new job. In `convert`, Ctrl+C cancels the waiting job.
- The [Scheduler](scheduler.md#when-this-host-has-a-fault) checks no item meanwhile.
- When the files change after the job started, the job fails with `AP-PK-011`. Nothing was put into the package.

## The installer and its files

- **Arguments.** A known framework gets its usual switches. Some installers need more. An EXE with no arguments is refused, because it would wait on a dialog until the job times out.
- **msiexec switches.** For an MSI, a switch that msiexec does not accept is refused before the job, for example `/noreboot`. The message gives the msiexec switch when there is one, for example `/norestart`. A value with a `"` in an MSI property is written with the quote doubled, as msiexec reads it. A transform name with `;`, or that starts with `@`, `|` or `:`, is refused.
- **The folder beside the installer.** Only the installer goes to the worker, unless you include the folder. Include it for an MSI with external `.cab` files, or a `setup.exe` with a data folder. The limits are 4 GB and 20,000 files. A drive root or a folder with a link is refused.
- **Restarts.** `REBOOT=ReallySuppress` stops an MSI from restarting the worker. Untick it only for an installer that needs it.
- **Logs.** For an MSI, Inno Setup, WiX Burn, InstallShield or Advanced Installer setup, the job also collects the log of the installer as `install.log`. For InstallShield, the job puts `/l*v` in the `/v"..."` part of the arguments. With no `/v"..."` part, it adds no switch. A log larger than 32 MB is not collected. A job collects at most 64 files and 256 MB.

Leave the installer and its folder unchanged while the job runs. The job checks each file again when it sends it, and stops with `AP-IN-015` or `AP-IN-016` if a file changed.

## What the job does

1. It takes a free worker for the target, and puts it back to `baseline`.
2. It sends the installer to the worker, and starts the agent.
3. It runs the pre-flight checks, then the capture with the MSIX Packaging Tool or the built-in engine.
4. It collects the logs from the worker, also when the capture fails.
5. On the host, it unpacks, checks, corrects and signs the package.
6. Smoke test: it puts the worker back to `baseline`, installs the signed package and starts the application.
7. It puts the worker back to `baseline`. It always does this: after success, failure, timeout or cancel.

A job tries again once, by itself, only after a lost connection, an agent that stopped, or a worker that stopped.

The smoke test starts one application. The job selects it before the test, with the rules in [Which program the start test starts](#which-program-the-start-test-starts). The smoke test passes when a program of the package starts and still runs a minute later. When every application of the package is a service, the smoke test starts the service instead.

The worker starts the application through the activation interface of Windows. When Windows has not registered the application yet, the start test tries at most three times, five seconds apart. One start gets 90 seconds. When it does not return in that time, `AP-VF-002` tells you. When Windows refuses to start the application, the message gives the error code. When the start test fails, AppEngine also collects what the worker showed, before it puts the worker back to its baseline. See [The support information](troubleshooting.md#the-support-information).

### An installer that brings its own MSIX package

Some installers register an MSIX package of their own in the worker, for example VS Code. The built-in engine cannot put one package in another, and it leaves it out. The job names the package (`AP-PK-014`). Then the job reads that package:

- **A full MSIX package of the same product.** The identity name or the display name is the same as the name of your package, in upper or lower case. The vendor already supplies the application as MSIX. The job stops with `AP-PK-041`. Use the MSIX package of the vendor, or build from an installer that has no MSIX package.
- **A sparse package with the same identity name as your package.** A sparse package gives an identity only. Windows would see two packages with one name. The job gives your package the name `<name>.Packaged`, or `<name>.Packaged2` when that name is taken, and a warning tells you. The name is cut to 50 characters. Only the identity in the manifest changes. The file name, the job and the update line of the application keep the name of the job.
- **A framework, a resource package, or a package that the job cannot read.** The job keeps the note of `AP-PK-014`.

## Interactive installs

Use this for an installer that has no silent mode. The job does not run the installer. You use it, in a window onto the worker.

The image must have the shortcut **Finish packaging** on the desktop of the worker. If an image does not have it, the job stops before it touches a worker with `AP-IM-024`. Click **Update** for the worker on the **Workers** screen. See [Maintain images](maintain-images.md).

=== "GUI"

    1. In column 2, select **Interactive** for **Install mode**. The arguments and the MSI properties are not used.
    2. Click **Build**. When the job starts, the application shows the **Jobs** screen with the job selected. The window onto the worker opens only while the job is selected there. The job reverts the worker, copies the installer to it, and starts the capture.
    3. The Jobs screen shows "The worker waits for you", and the window onto the worker opens (**Virtual Machine Connection**). The folder with the installer is open in it. If you close the window, click **Open the worker's window** in the detail of the job.

=== "CLI"

    ```
    AppEngine.Cli convert D:\installers\setup.exe --name "Contoso Editor" --publisher Contoso --package-version 4.2 --interactive
    ```

    The command line opens the window onto the worker when the job waits, also with `--json`. `--arguments` and `--first-launch` are refused with `--interactive`.

The window shows the desktop of the worker. You do not sign in. The folder with the installer is `C:\Installer`. It has the installer, the files beside it and the transforms. The shortcut **Installer** on the desktop opens it again. Then, in the worker:

1. Run the installer, and use it as you would on a computer.
2. Start the application one time, so the package also has what it writes when it starts first.
3. On the desktop, double-click **Finish packaging**. It asks one time. Click **Finish packaging**, or **Not yet** to go on.

Everything that you do from the time that the folder opens until you click **Finish packaging** goes into the package.

After **Finish packaging**, a window covers the desktop of the worker: "Packaging in progress". Do not use the worker then: a change that you make can go into the package. When the job starts to make the package, the window onto the worker closes. The application or the command line that opened it closes it; a window that you opened in another way stays open. The job then makes, signs and smoke-tests the package as for a silent install.

The shortcut **Finish packaging** has the icon of AppEngine, and the worker has a blue wallpaper with the icon. An image that you prepared or updated before version 0.3.4 has neither: click **Update** for the worker.

| Limit | What to do |
|---|---|
| A restart, with the packaging tool | The MSIX Packaging Tool cannot continue a capture after a restart. If the installer asks for one, select the option to restart later. Its `RunOnce` work runs in the capture. A restart of Windows fails the job with `AP-IN-009` |
| A restart, with the built-in engine | Use the built-in engine for an installer that must restart: see [A restart in an interactive install](#a-restart-in-an-interactive-install) |
| When the window opens | The window opens when the worker is ready. The job log shows that the worker prepares the capture. The capture first records the worker as it is. This takes some minutes. Then the window and the folder with the installer open. Do not install before this: the package would not contain it |
| The folder `C:\Installer` | The job makes the folder and the shortcut **Installer**. The package does not contain them. If `C:\Installer` is on the worker already with files in it, the job stops with `AP-IN-015` before it sends the installer. Revert the worker or build it again. A silent job keeps the installer in its own job folder |
| A lost worker | A job that loses the worker is not tried again. A silent job is tried one more time after a connection loss. An interactive job is not, because the revert removes what you installed. Start the job again |
| Time | The job waits 120 minutes for **Finish packaging**, unless you set another time for the packaging tool in **Advanced** (`--timeout-minutes`). The time includes the restarts. Then it stops with `AP-IN-017` |
| Cancel | **Cancel job** works while the job waits. It asks first. The worker goes back to its baseline |
| Network | The worker reaches only the host. An installer that must activate online cannot do that |
| A licence key | In the window onto the worker, use **Clipboard > Type clipboard text** |
| AI agents | The MCP `convert` tool has no install mode. An agent cannot start an interactive job |

### A restart in an interactive install

With the built-in engine, the capture continues after a restart of the worker.

=== "GUI"

    In column 2, select **Interactive** for **Install mode**. In **Advanced…**, select **Built-in (experimental)** for **Engine**, and click **OK**. Then click **Build**.

=== "CLI"

    ```
    AppEngine.Cli convert D:\installers\setup.exe --name "Contoso Editor" --publisher Contoso --package-version 4.2 --interactive --engine builtin
    ```

In the worker:

1. Run the installer. When it asks for a restart, let it restart. You can also click **Restart first** in the **Finish packaging** dialog, or restart Windows yourself.
2. The worker signs in again by itself. The window onto the worker stays open, and the log of the job shows that the capture continues. The folder with the installer does not open again.
3. The worker completes the `RunOnce` work of the installer. Do what you must do after the restart, and start the application one time.
4. Double-click **Finish packaging** again, and click **Finish packaging**.

The package contains what you did before and after the restart.

- The capture can have 3 restarts. Set 1 to 10 in **Advanced**, under **Restarts** (`--restarts`). One restart more stops the job with `AP-IN-020`.
- After a restart, **Finish packaging** shows that no job waits until the capture is ready again. Then use it as before.
- If you shut down the worker, start it again in the window onto the worker. The job waits 5 minutes for this. Set 5 to 30 minutes in **Advanced**, under **Wait after a restart** (`--restart-wait-minutes`). The capture then continues as after a restart, and it counts as one. A worker that stays off longer, or that had a stop error, stops the job.

## Installers that ask for a restart

!!! tip "The built-in engine supports a restart"
    It restarts the worker, and the capture continues after the restart. Only the MSIX Packaging Tool cannot continue after a restart.

| | Built-in engine (the default) | MSIX Packaging Tool |
|---|---|---|
| The installer asks for a restart (exit code 3010 or 1641) | **Supported.** The worker restarts and the capture continues | The worker does not restart. The `RunOnce` work runs in the capture |
| Files that the installer replaces at the next start | **Supported.** In a silent install, the worker restarts and the capture continues. In an interactive install, click **Restart first** in the **Finish packaging** dialog | Refused (`AP-IN-013`) |
| `RunOnceEx` work of the installer | Not refused. When an entry stays in the package, the job warns (`AP-PK-009`) | Refused (`AP-IN-013`) |
| A restart in an interactive install | **Supported**, also when you or the installer restarts Windows | Not supported (`AP-IN-009`). Select the option to restart later |
| A silent installer that restarts Windows by itself | Not supported (`AP-IN-009`). Use an interactive install | Not supported (`AP-IN-009`) |

**With the packaging tool**, the worker does not restart during a capture. When an installer exits with 3010 or 1641, AppEngine runs the `RunOnce` work of the installer in the capture. The package then contains the result. The job succeeds with a warning that names the commands.

With the packaging tool, two things refuse the package with `AP-IN-013`:

- files that the installer replaces or deletes at the next start,
- `RunOnceEx` work.

**The built-in engine** does not refuse the files. In a silent install, it restarts the worker and the capture continues after the restart. In an interactive install, you click **Restart first** in the **Finish packaging** dialog. The job log shows the files. With each engine, the delete of a temporary file at the next start is not such work, because the package does not contain that file.

A `RunOnce` entry can still be in the package, for example when the `RunOnce` work adds more `RunOnce` work. With the built-in engine, the work of an installer that asks for no restart also stays. AppEngine reads the registry of the finished package for `RunOnce` and `RunOnceEx` entries. Windows never runs a `RunOnce` entry of a package. The job then succeeds with the warning `AP-PK-009`, which names the entries, at most ten. The warning is on the Build screen and in the result of `convert`. It is also in the job log on the Jobs screen and in the MCP tool `job_log`. Find what each entry does. If the application needs that work, the package is not complete.

An installer that restarts Windows by itself fails the job with `AP-IN-009`. Use an interactive job on the built-in engine for it: see [A restart in an interactive install](#a-restart-in-an-interactive-install).

## More than one job at a time

- One job runs on one worker. Two workers can run two jobs at the same time.
- With **Automatic**, the second job gets another free worker for its target. This can be a worker of another image for the same target.
- Each job goes into one queue in the service, and gets its ID at once. Before that, the window or the command line copies the installer to `<workingDir>\jobs\_handover\`, because the service cannot see your mapped drives.
- A job waits when no worker for it is free. A free worker takes the highest priority job that it can build, and the oldest first. A running job is never stopped for a job with a higher priority.
- A job that no worker can ever build is refused at once, with the reason.
- The queue has limits: 500 waiting jobs from the window, 500 from the command line, 100 from AI agents, and 1000 in total. The copy of the installer must leave 20 GB free on the drive of the working directory. See [The queue and batches](command-line.md#the-queue-and-batches).
- The limits of the edition are checked when a job is added and again when it starts to build. See [Editions](editions.md).
- When the service stops while a job runs, the job ends with `AP-NW-010`. The service starts it again one time, as a new job. Waiting jobs stay in the queue.
- The command line (`batch`) and MCP (`convert_batch`) add several installers at one time. See [The queue and batches](command-line.md#the-queue-and-batches).
- You can close the window. The job continues in the service.

### Other jobs for the same installer

=== "GUI"

    When a job for the same installer waits or runs, the Build screen tells you below the installer, with the job IDs. It also shows which of them use the same recipe. The job can still go into the queue: it builds the same installer again.

=== "CLI"

    When a job for the same installer waits or runs, `convert` and `batch` give a warning with the job IDs. The warning also shows which of them use the same recipe. The job still goes into the queue.

## Where the results go

| What | Where |
|---|---|
| The package | `<workingDir>\Packages\<PackageName>_<Version>\<PackageName>_<Version>.msix`. See [Where a finished package is](#where-a-finished-package-is) |
| Notes of the package | `<PackageName>_<Version>.notes.txt` and `<PackageName>_<Version>.PackageInfo.json`, in the folder of the package |
| The job log | `<workingDir>\jobs\<job id>\job.log`, and on the **Jobs** screen |
| Collected logs | `<workingDir>\jobs\<job id>\Collected files\` |
| What the built-in engine found | `<workingDir>\jobs\<job id>\engine\`. See below |

### Where a finished package is

Each package is in a folder of its own under `<workingDir>\Packages`:

```text
Packages\<PackageName>_<Version>\<PackageName>_<Version>.msix
                                 <PackageName>_<Version>.notes.txt
                                 <PackageName>_<Version>.PackageInfo.json
```

An AppGo package (`.appgo`) and the files that come with it are in the same kind of folder. An App Attach job writes its folder `<Name>_<Version>_<arch>\` as before.

A second package of the same name and version does not replace a package that a job still needs. It goes to `<PackageName>_<Version>_2\<PackageName>_<Version>_2.msix`, or the next free number.

A package that an earlier version of AppEngine built stays in `Packages\` itself. **Export again** and **Free up space** still find it. **Free up space** removes the folder of a package when the folder is empty.

=== "GUI"

    On **Jobs**, select a job that built a package. Click **Open package folder** in the detail pane, or right-click the job and click **Open package folder**. File Explorer opens with the package selected.

    The button is off when the package is no longer in the output folder: for example, after **Free up space**, or after an export that removes the local copy.

    <!-- PICTURE jobs-open-package-folder.png: the Jobs screen with a built job selected, and Open package folder in the detail pane -->

=== "CLI"

    `convert --json` gives the full path of the package in `package`. `status <job id>` and the MCP tool `job_status` show it too.

    ```text
    "package": "D:\\AppEngine\\Packages\\7-Zip_26.3.0.0\\7-Zip_26.3.0.0.msix"
    ```

An AppGo job puts its `<Name>_<Version>.appgo` file, and the files that come with it, in a folder of its own in the output folder, as a package does. The host gives the file this name
from the package name and version of the job, not from the name that the AppGo Capture Tool gave. The output folder
keeps the `.appgo` file. See [The export of an AppGo package](#the-export-of-an-appgo-package).

A job whose package name or version cannot name a file is refused before the worker starts (`AP-PK-030`). A file from the
worker that is empty or not a zip file fails the job (`AP-PK-013`).

The job also brings back each file that the AppGo Capture Tool writes beside the `.appgo` file. Files in a folder
below it do not come back. Each file keeps its name and its bytes, and the host does not open it. The files go beside
the package in the output folder and in the export folder. When the output folder has a file with that name, the new
file gets `_2`, as the package does. When the package is removed after the export, or with **Free up space**, its files
are removed too. The AppGo Capture Tool 6.0.4 writes the `.appgo` file and the test file there. The test file is never
brought back.

At most 100 files and 4 GB for all files together come back. The host refuses a file above a limit, and the job is still
built, with a warning. For a large application, for example AutoCAD, raise the limits in
[Settings > Jobs](settings.md#jobs), under **AppGo files**. These limits are not for the `.appgo` file itself:
see [Worker limits](settings.md#worker-limits).

You can also set the limits for one job. A value that you leave as shown uses Settings. **New version...** and
`convert --from-job` keep the values of the earlier job. A recipe of format version 2 can contain them. A job with no value of its own uses the values of the recipe, before Settings. The job log then shows "from the recipe" (see [Recipes](recipes.md#a-recipe-to-share-format-version-2)). The job log shows the limits and
where they come from.

=== "GUI"

    1. On the **Build** screen, set **Output** to **AppGo**.
    2. Click **Advanced…**. The window has an **APPGO FILES** card.
    3. Set **All files together** (1 to 1024 GB) and **Most files** (1 to 10000). Each value shows where it comes
       from: **FROM SETTINGS**, **PRODUCT DEFAULT** or **OVERRIDDEN FOR THIS JOB**.
    4. Click **OK**. The values are for this job only.

=== "CLI"

    ```powershell
    AppEngine.Cli convert <installer> --output appgo --appgo-files-gb 40 --appgo-files-most 500
    ```

    | Option | What it does |
    |---|---|
    | `--appgo-files-gb <n>` | The gigabytes of all files beside the `.appgo` file, for this job. 1 to 1024 |
    | `--appgo-files-most <n>` | The most files beside the `.appgo` file, for this job. 1 to 10000 |

    The command refuses these options with another output. AI agents use `appGoFilesGigabytes` and
    `appGoFilesMost` of the MCP tools `convert` and `check_job`.

A Scheduler item keeps the values of its form, so its jobs use them: see [Scheduler](scheduler.md).

An App Attach job puts a folder `<Name>_<Version>_<arch>\` in the output folder, as AppventiX lays it out:

- the image: `<Name>_<Version>.vhdx`, or `<Name>_<Version>.cim` with its `region_` and `objectid_` files;
- `<Name>_<Version>.appattach`, the AppventiX file with the names and icons of the package;
- `Backup\<Name>_<Version>_<arch>.msix`, the signed MSIX package.

When a folder of that name is already there, the new folder gets `_2`. The export copies the whole folder to the
Content Store. It checks every file against the job first, and copies the `.appattach` file last. If the copy stops, the files
at the Content Store stay as they were. The folder stays
in the output folder after the export, also after **Export again**. **Settings > Export**, "remove exported packages", does
not remove it, and **Free up space** does not offer it. Remove it by hand when you no longer need it.

When an App Attach job fails after its folder was placed (start test, revert or cancel), the folder is renamed
`<folder>.<job ID>.failed`, so it does not look finished. AppEngine keeps it for the log.

### The export of an AppGo package

The output folder keeps the `.appgo` file. An export copies the `.appgo` file, as it is, to one folder of the Content
Store. The files that the AppGo Capture Tool wrote beside the `.appgo` file go with it, if there are any.

The export adds no certificate. The Management Console 6.0.8 and later reads the `.appgo` file itself. The export is the
same for a job, **Export again** and a Scheduler item. It is also the same for a folder, a share and Azure Blob.

The folder is `<package name>_<version>`. If the package in the output folder has a number in its name, such as `_2`,
the folder has it too.

- **Checks.** AppEngine compares the `.appgo` file with the one that the job built. It does not open the
  file. If the check does not pass, the job is **Built, not exported**.
- The job and **Free up space** name the `.appgo` file as the exported package. In the JSON answer of `convert`,
  `exportPath` is that file.

### What the installer wrote for the user

The job log shows what the installer wrote for the user.

- **MSIX and App Attach.** The log shows what the package has of the user: the number of files and registry values, the
  largest folders, and the keys with the most values. Some of it can be from Windows. You do nothing. The test of a
  vendor package has no such lines.
- **AppGo.** The log has the list of the AppGo Capture Tool: the folders and the registry keys that the installer wrote
  for the packaging account. This list is not complete. LocalLow, Documents, the desktop, the root of the profile,
  `HKCU\Software\Classes` and the `Run` key are not in it. The package does not have this data. Most applications make
  it again when a user starts them.

### User settings and user files (AppGo)

Two choices add the data of the user to an AppGo job. Both are off by default. The order is the job, then its recipe,
then Settings.

| Choice | What it gives |
|---|---|
| **User settings** | A zip beside the `.appgo` file, `<package name>_<version>_usersettings.zip`. Import it in the Management Console |
| **User files** | The files of the user, in the package, in a read-only folder of the machine |

=== "GUI"

    1. For every AppGo job, go to **Settings > Jobs > AppGo files**.
    2. Tick **User settings: a zip for the Management Console, beside the .appgo file**, **User files: put them in the package**, or both.
    3. Click **Save AppGo settings**. The next job uses the choice.

    For one job, click **Advanced…** on the **Build** screen, and tick them in the **APPGO FILES** card.

=== "CLI"

    ```
    AppEngine.Cli convert D:\Installers\7z2603-x64.msi --output appgo --appgo-user-settings --appgo-user-files
    ```

    `--no-appgo-user-settings` and `--no-appgo-user-files` turn the choices off for the job, whatever the recipe or
    Settings sets. A recipe of format version 2 can contain them: see [Recipes](recipes.md#a-recipe-to-share-format-version-2).

The limits:

- **Look at the zip before you import it.** It can contain tokens or passwords of the installation. AppEngine does not
  change it. An export of the zip goes where the package goes. So each person who can read the Content Store can read it.
- The zip has only `AppData\Local`, `AppData\Roaming` and `HKCU\Software\<application>`. LocalLow, Documents, the
  desktop, the root of the profile, `HKCU\Software\Classes` and the `Run` key are not in it.
- Its values keep the paths of the packaging account, for example `C:\Users\pkgbuilder`.
- User files reach a user only through a Manage Files user setting. The zip has that setting when you tick both choices.
  Without it, the files do nothing for a user.
- When the installer wrote nothing for the user, there is no zip. The job log tells you.
- The zip is a file beside the package. The limits for these files, the export and **Free up space** include it.
- If you build the package again without this choice, an earlier zip in the Content Store stays there. Remove it
  yourself.
- A job that an AI agent starts never asks for this data. Settings and a recipe do not change that.
- An older agent in the worker cannot give this data. The job is then refused (`AP-IM-030`). Click **Update** for the
  worker on the **Workers** screen.

### What the built-in engine found

A job on the built-in engine writes these files in `<workingDir>\jobs\<job id>\engine\`. The text comes from the worker.

| File | What it contains |
|---|---|
| `difference.txt` | The files and registry values that the capture found |
| `noise-removed.txt` | What the noise rules and the calibration removed, with the rule. In this file and in `difference.txt`, a tab or a line break in a name shows as `\t`, `\r` or `\n` |
| `attribution.txt` | The processes that wrote each change (ETW) |
| `writer-evidence.json` | What the package writer made, left out or changed, and why |
| `failed-step.txt` | The step that stopped the job. It is there only when the job made no package |

The MCP tool `engine_evidence` gives a summary of these files.

By default, the engine removes each entry that the installer did not write, when the trace is complete. To keep these entries in the package, set `"etwRemoval": false` in `host.json` in `%ProgramData%\AppventiX\AppEngine`. Then start the next job. The entries are then listed only, as "ETW would remove". Do this if a package misses a change that Windows made for the installer.

Next: [Jobs and packages](jobs.md).
