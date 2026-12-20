# Jobs and packages

## Follow a job

=== "GUI"

    The **Jobs** screen shows each job and its log, from the window, the command line and MCP. Select a job: its detail and its log show under the list, also while it runs.

    ![The detail of a built job: the step bar with all six steps done, and the facts of the job](images/jobs-facts.png)

    - After **Done** in the log, step 6 stays in progress while the job puts its worker back to the baseline. The detail then shows **6 of 6 · Reverting the worker**. The job is done when its state changes to **Built**.
    - **Open the worker's window** shows while an interactive job waits for you. The window opens by itself one time. See [Interactive installs](convert.md#interactive-installs).
    - **Cancel job** (Ctrl+K), on the toolbar of the Jobs screen, stops a running job. It asks first. The service puts the worker back to its baseline first. The job then shows Cancelled. On a job that waits in the queue, **Cancel job** takes it out of the queue. No worker is used.
    - A job that waits for a worker shows **Queued**. Its detail gives its priority, its batch and why it waits. **Raise** and **Lower** under that line change its priority.

        ![The detail of a waiting job: Queued, why it waits with Priority High, and Raise and Lower under that line](images/jobs-waiting.png)

    - A job can also wait for a fault of this host that **Settings** fixes. Today that is the PSF of the job: it is not on this host, or its files cannot be used (`AP-PK-011`). The job stays **Queued** and keeps its place. Its detail shows "Waiting:", the PSF and the code. Download the PSF on **Settings > Media**. The queue checks again every 30 seconds, and the job then starts. You can cancel the job while it waits. A fault of the job itself, such as an argument that is not valid, is still refused when the job is added.
    - **Open package folder** opens File Explorer with the package of a job that built. It is also in the right-click menu. It is off when the package is no longer in the output folder. See [Where a finished package is](convert.md#where-a-finished-package-is).
    - **Copy log** and **Open log file** give you the log. The screen shows the last 2,000 lines, and 200 lines of one entry. **Open log file** shows all lines.
    - **Collect support information**, under **Open log file** in the right-click menu and in **More…**, writes the support information for the selected job at once. The job can be of any age. While the file is written, a strip under the toolbar tells you, and the item is not available. The message gives the path of the file, with **Open folder**. The file has the log of that job and the other content of [Settings > Diagnostics](settings.md#diagnostics), with the same redaction. It has no window pictures. AppEngine sends nothing. If the job left the list, or the file cannot be written, the message shows why.
    - **Report a problem**, on the toolbar and in the right-click menu of a failed job, shows a draft of a public GitHub issue for that job. **Open in GitHub** opens the form with the draft in your browser; you submit it there. AppEngine posts nothing. See [Report a problem](troubleshooting.md#report-a-problem).
    - The detail of a failed job shows the failure under the step bar: the code, a headline, what to try and **Copy diagnostic**. Where a step tells you to read the detail, the failure shows the detail too. A job that the queue refused when it was to start (`AP-IM-035`) shows the code of its cause in the **State** column, for example `AP-LC-010`. When the cause has no code, the column shows **Refused**. With a code, the failure starts with the cause: its code, its title and what to try. The refusal and `AP-IM-035` follow. The step bar shows the step that failed, with the number of each step in its segment.
    - The **Engine** column and the detail show the engine of the job. An AppGo job shows **AppGo Capture Tool**: that tool makes the package, not a conversion engine. A test shows **None**.

=== "CLI"

    `convert` shows the job log while the job runs, then the result. With `--json`, it shows only one JSON object at the end. See [JSON output](command-line.md#json-output).

    The log of each job is in `<workingDir>\jobs\<job id>\job.log`. Ctrl+C asks the service to stop the job.

    `status <job-id>` shows a job: waiting, running, or how it ended. `status <job-id> --wait` waits for its end. `status <batch-id>` shows each job of a batch.

The job log tags each line `host`, `agent` or `pipeline`. The last lines give the `AP-` code and the reason of a failure.

## Notifications

**Notifications** (the bell at the right of the top bar) collects what the application has to tell you. A red bubble on the bell shows the number of new notifications. When a new one comes, the bell moves and a short message shows under it for a few seconds. The bell does not move when **Animation effects** is off in Windows (**Settings > Accessibility > Visual effects**).

Click the bell to open the list. The list shows the newest 50 notifications, the newest first. When you open the list, all its notifications are read, and the bubble goes. Click **Clear** to remove the job events and messages from the list. A notice that is still true, such as no worker or a newer version, stays in the list, as read. **Clear** is off when the list has no event. Press **Esc** or click outside the list to close it.

The list shows these notifications:

- A job that you started with **Build**: one notification that changes with the job, from queued to running to complete or failed. It has three buttons. **Open in Jobs** selects the job on the **Jobs** screen. **Fill the form again** fills the Build screen with the settings of that job, as **New version…** does. **Close** removes the notification. Up to 20 of these notifications stay. After that, the oldest one of an ended job goes first.
- Another job is complete, fails, is cancelled, or stops before its end. Click **Open in Jobs** to see the job.
- The Scheduler held a new version. It waits for your answer on the **Scheduler** screen.
- The licence expires soon or is in its grace period. Click **Licence…** to open **Settings > Licence**.
- The host is prepared and has no worker, so no job can run. It comes when the window starts and when the last worker goes. It goes when a worker is there. Click **Workers** to open the screen.
- A newer release of the Package Support Framework is available (**Media**, **Not now**). See [Settings](settings.md).
- A newer version of AppEngine is available (**Download page…**, **Release notes…**, **Not now**).
- What an action did, for example that a tab is not available until this host is prepared.

A notification that ends, for example after **Not now**, goes out of the list. When the licence refuses new builds, a red notice also shows above each screen until you install a licence. The message line of a screen stays on that screen.

The list is kept only while the application is open. A job that ended before the application started is not in the list: the **Jobs** screen shows it.

## Results on the Jobs screen

| Result | Meaning |
|---|---|
| **Built** | The package is built, signed and smoke-tested |
| **Built, exporting** | The package is built. The copy to the export locations runs now |
| **Built, not exported** | The package is built, and a copy to an export location failed, or the job gave up on it. With more than one location, the reason shows the location. **Export again** opens a window with the list: the locations of the job that do not have the package are ticked. A location that has the package gets it again only after you agree. See [Export packages](export.md) |
| Failed | The job failed. The detail of the job gives the code and what to try |
| Cancelled | Somebody stopped the job |
| Abandoned | The program that ran the job ended before the job did |

The detail of a job also shows what the job did about the automatic updates of the application. See [Turn off automatic updates](convert.md#turn-off-automatic-updates).

## Sign a package again

If a job fails only at signing, you can sign its package again. For example, a hardware token asked for a PIN too late.

1. Select the job on the **Jobs** screen.
2. Click **Retry signing**.

This signs the package that the job built, in seconds, with no worker. A package signed again is **not** smoke-tested, and the screen tells you.

- Retry signing needs the `out\` folder of the job. Housekeeping removes it after the days set on **Settings > Folders**.
- It signs only the package that the job packed. A package that changed since then is refused with `AP-SG-011`. Build the job again.
- If the job was to export, Retry signing also exports the package.

## Sign a package for release

An AI agent can start a job while **Settings > AI agents (MCP)** is **Off**. That job signs with a test certificate that has your publisher. AppEngine does not export its package, and shows `AP-SG-014`, also when the job did not ask for an export. **Export again** is not shown for it. See [The test certificate](mcp.md#the-test-certificate).

Before it signs, AppEngine shows the certificate and its thumbprint, the publisher, the installer and its SHA-256, the SHA-256 of the package, and where it exports the package. It signs only the package with that SHA-256.

=== "GUI"

    1. Select the job on the **Jobs** screen.
    2. Click **Sign for release…**.
    3. Read the lines of the question. Then click **OK**, or **Cancel** to sign nothing.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli sign-for-release <job-id>
    ```

    This shows the lines and signs nothing. To sign, run it again with `--confirm`:

    ```
    AppEngine.Cli sign-for-release <job-id> --confirm
    ```

    Exit code 0 when the package is signed, 1 when it is refused or not confirmed.

    When it refuses, the reason is in `problems` and `detail` is `null`. The text output shows the reason
    one time, under "Needs action:". `resign` does the same.

Only one Sign for release runs for a job at a time, in the application or on the command line. A second one stops and signs nothing.

AppEngine signs the package with the certificate that the agent named, and puts it in the output folder. Then it exports the package if the job was to export. It signs the package that the job checked before the test certificate signed it. The job keeps that package until you sign it for release, and housekeeping does not remove it.

## Select the program of a capture

A job fails with `AP-PK-005` when its capture has no application: the installer made no shortcut. When the capture has programs, the job keeps it, and the detail of `AP-PK-005` names some of them. Then select the program, and a new job starts from that capture. The new job does not run the installer again. It installs the prerequisites of the earlier job on the worker, as before. It packs the capture with the program as the first application, signs it, and the start test starts that program. The earlier job gives the other settings.

=== "GUI"

    1. On the **Jobs** screen, select the job, then click **Select the program…**.
    2. A window shows the programs of the capture, in the tree of their folders. Select the program that the package starts. A folder cannot start.
    3. Click **Start the job**. A line on the Jobs screen shows the new job.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli convert --from-capture <job-id> --application <path>
    ```

    Give the whole path of the program in the package, as the detail of `AP-PK-005` names it, for example `VFS\ProgramFilesX86\Contoso\Tool\tool.exe`. `check` takes `--from-capture` too. Only `--application`, `--no-application`, `--machine` and `--json` go with it.

AppEngine refuses the new job before a worker starts when:

- The earlier job did not fail with `AP-PK-005`.
- The captured package is gone from the folder of the job, or it changed: `AP-PK-019`. **Free up space…** removes captured packages.
- The program is not a program of the capture, by its whole path.

The names of the programs come from the worker. AppEngine reads them on the host, from the package itself, and lists only plain paths in the package, 500 at most.

## Build a new version of an application

When a vendor releases a new installer of an application that you packaged, start from the job that built the earlier package. AppEngine fills in the settings of that job, and you select the new installer.

The job gives these settings: the name and the publisher, the arguments, the MSI properties and the transforms. It also gives the files beside the installer, the prerequisites, the logs, **Must run on**, the machine, the certificate and **Advanced**. The identity Name of the package stays the same, so the new package updates the earlier package. The identity comes from the earlier job, not from the name. If you change the name, the identity does not change, and a note in the box tells you.

=== "GUI"

    1. On the **Jobs** screen, select a job that built a package, then click **New version…**.
    2. The Build screen opens. A note under the installer shows the earlier job and its version.
    3. Select the new installer. AppEngine fills in the settings of the earlier job.
    4. Read the notes in the box. Change what you must, then click **Build**.

    **Clear** in the note keeps what the form contains, and makes it an ordinary build.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli convert <installer> --from-job <job-id> [options]
    ```

    `check` takes `--from-job` too. Each other option that you give changes only that setting. `--machine` replaces the machine of the earlier job. When that machine cannot take the job now, a warning tells you, and the planner selects a worker.

The version:

- AppEngine uses the version of the new installer, if it is higher than the version of the earlier job.
- If not, AppEngine uses the version of the earlier job plus one in the last part, and a note tells you. An EXE gives no version, so this occurs for each EXE.
- AppEngine refuses a version that is not higher than the version of the earlier job.

AppEngine refuses the new version when:

- The earlier job did not build a package.
- The new installer is not the same type (MSI or EXE) as the earlier installer.
- A transform of the earlier job is not at its path now. Put the file back.

!!! warning "With a different Publisher, Windows sees a different application"
    A note tells you when this host does not have the certificate of the earlier job. A package with a different publisher does not update the earlier package.

## Retry without PSF

Each MSIX job puts the Package Support Framework (PSF) in its package. The start test then looks for the PSF fixup in the application that it started. When it finds none, the package is built, and the job shows a warning: "The started application did not load PSF. Try a package without PSF: it can work better." The warning stays on the job after it ends. The job record keeps this one fact. The other warnings of a job are not kept.

**Retry without PSF** starts a new job from that job, with PSF off. The new job has the same installer, name, version, arguments, recipe and worker as the old job. The old job does not change. AppEngine reads the installer again from the place where the job read it, and compares its SHA-256 with the one that the job recorded. It never uses another file.

A job from the Scheduler is different: the queue removes its copy of the installer when the job ends. Then the retry downloads the installer again from the WinGet catalogue, and compares its SHA-256 with the one of the job. The new job is a one-off. It does not belong to the Scheduler item.

=== "GUI"

    Select the job on the **Jobs** screen, and click **Retry without PSF** on the toolbar, or in the right-click menu of the job. The button shows only for a job that has the warning. A line on the Jobs screen shows the new job: "Job … started from job …, with PSF off."

    If the installer is not where the job read it, or is another file now, the line tells you and shows the file. Then select the installer again on the **Build** screen, and clear **Package Support Framework** in **Advanced**.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli retry-without-psf <job-id> [--json]
    ```

    The job goes into the queue, and the command gives the ID of the new job at once. It does not wait. Follow it with `status <new-id> --wait`. `status <job-id>` and `jobs` show the warning for the old job.

AppEngine refuses a retry in these cases: the job did not build a package, it is a test or an image job, it has no recorded settings, or it already ran with PSF off. A job that ran with PSF off never has the warning, so the retry is not offered again for the new job.

For a job from the Scheduler, AppEngine also refuses in these cases. The message shows which one:

- The catalogue now gives another file. Another SHA-256 means another file: an address that changes, or a newer version. Select the installer again on the **Build** screen.
- The download fails, or the host service is not reachable.
- The Scheduler item is not there now.
- The job had files beside its installer. Those files are gone. Build the version again from the Scheduler, or on the **Build** screen.

## A picture of the worker's screen

The agent in the worker takes a picture of the worker's screen. It shows the dialog that an installer waits on. The job folder keeps it as `screen-1.png`, `screen-2.png` and so on, 20 at most.

- **When a job fails**, before the worker is reverted, while the agent still answers.
- **When the installer reaches its time limit** (`AP-IN-019`), just before the agent stops it. This is for the built-in engine. The packaging tool stops the installer itself (`AP-IN-010`), so a job on it gets the picture after the failure only.
- **When the job ends because of its own time limit** (`AP-IN-008`), before the agent is told to stop.
- **On request**, while the job runs.

A picture never changes how a job ends. It takes at most 15 seconds. The job log shows where each picture is, or why there is none. The host checks what the worker sends: at most 3 MB, a PNG, and at most 3840 x 2160 pixels. A worker whose agent is older than 0.3.12 gives no picture: click **Update** for it on the **Workers** screen.

=== "GUI"

    Select the running job on the **Jobs** screen, and click **Picture of the worker's screen**. **Show screen picture** opens File Explorer with the newest picture of the job selected.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli screen <job-id> [--json]
    ```

    The command shows the path of the file, or why there is no picture.

An AI agent uses the MCP tool `job_screen`. Its answer gives the path of the file, not the picture: you open it. The picture shows the desktop of the packaging account. A locked desktop, or the secure desktop of a consent prompt, gives a black picture or none.

## Re-sign a package

You can sign an `.msix` or `.appx` file that AppEngine did not build. For example, a package from a vendor, or a package that an earlier tool made. The Publisher of the package changes to the subject of the certificate.

!!! warning "With a different Publisher, Windows sees a different application"
    Windows does not update an installed copy of the old package with the re-signed package. AppEngine warns when the Publisher changes.

=== "GUI"

    1. On the **Jobs** screen, click **More…**, then **Re-sign a package…**. With no jobs, a **Re-sign a package…** button is also in the empty job list.
    2. Click **Browse…** and select the package. A moving bar shows while AppEngine reads a large package. **Publisher now** shows its Publisher. **Capabilities**, **Extensions**, **Signed before by** and **SHA-256** show what your certificate will vouch for.
    3. Select the certificate in **Certificate**. **Publisher after** shows the Publisher that the package gets.
    4. To change the version, type it in **Version**. Leave it empty to keep the version.
    5. Click **Re-sign**.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli resign <package> [--certificate-thumbprint <thumbprint> | --signing-profile <id>] [--package-version <version>] [--json]
    ```

    The certificate is selected as for `convert`. Exit code 0 when the package is signed, 1 when it is refused.

    The output gives the lines `Capabilities`, `Extensions`, `Signed before by` and `SHA-256`. With `--json`, they are in `packageFacts`.

Before you sign, read what the package asks for:

| Line | What it tells you |
|---|---|
| **Capabilities** | What the package may do, for example `runFullTrust` or `allowElevation` |
| **Extensions** | What the package adds to Windows, for example `windows.service` or `windows.firewallRules` |
| **Signed before by** | `none`, `this host` (a certificate with its key in this computer's store), or `unknown`. The old subject is in quotes |
| **SHA-256** | The hash of the file. AppEngine signs only a file with this hash. If the file changes, select it again |

AppEngine works on a copy of the package. It removes the old signature and catalog, packs the package again, signs it, and reads it back. The name, version, Publisher and signer must agree, or AppEngine does not keep the package.

The signed package goes to the output folder, with a `.notes.txt` file. It names the old and the new Publisher and signer, the capabilities, the extensions and the SHA-256 before. AppEngine never replaces a package in the output folder: a second package gets `_2` in its name. This package is not in a folder of its own: Re-sign a package writes `<Name>_<version>.msix` in `Packages`. It does not export the package, and it does not smoke-test it. Install and start the package one time before you use it.

AppEngine refuses a bundle file (`.msixbundle` or `.appxbundle`): re-sign each package in it. It also refuses a test certificate for AI agents, and a package that needs more free space than the drive of the working directory has. It refuses a package whose name or version the MSIX format does not allow. A name has 3 to 50 letters, digits, dots or hyphens.

## Test a package

A test installs an `.msix` or `.appx` file on a clean worker, starts it and removes it. AppEngine builds nothing and signs nothing. Test a package of a vendor before you give it to users. Or test a package that AppEngine made again after Windows updates on the workers.

=== "GUI"

    1. On the **Jobs** screen, click **More…**, then **Test a package…**. To test the package of a job that built, select the job, then click **More…** and **Test the package again**.
    2. Click **Browse…** and select the package. A moving bar shows while AppEngine reads a large package. The window shows its name and version, its Publisher, the Windows version that it needs, the frameworks that it needs and who signed it.
    3. Under **Targets**, select Windows 10, Windows 11 or Windows Server. Each target is one job. A target that the package cannot run on shows **Not for this target** and the reason. A target with no worker on this host is not available.
    4. Click **Start the test**. The jobs go into the queue as one batch. A job that passed shows **Test passed**.

    <!-- PICTURE test-package.png: take again. The explanation is now behind the question mark at the top right -->

    ![The Test a package window: the package of a 7-Zip job, its Publisher, the Windows version it needs, no frameworks, the signer, and the three targets](images/test-package.png)

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.Cli test <package> [--target windows10,windows11,server] [--priority <p>] [--no-wait] [--json]
    ```

    Without `--target`, the test runs on each target that has a worker on this host. A target that the package cannot run on gets no job: the command writes **Not for this target** and the reason. When the jobs end, it writes one line for each target: the job, and `passed` or the code that it failed with.

What the job does:

- It reverts the worker to its baseline, as every job does.
- It installs the frameworks that the package needs, for example VCLibs or the Windows App Runtime. It takes each one from the Prerequisites library, type **Framework package (MSIX)** (see [A framework package (MSIX)](prerequisites.md#a-framework-package-msix)). When the library has no item for a framework, the test does not start (`AP-PK-024`). The message shows the framework, its lowest version, its architecture, its publisher and its WinGet ID.
- It trusts the certificate that signed the package, on the worker only. The revert at the end of the job removes this trust.
- It installs the package, starts its first application, and removes it. A package with no application is installed and removed.
- It builds no package, so it does not count as an application. It counts as a job that runs at the same time as others. See [Editions](editions.md).

AppEngine refuses a file that is not an `.msix` or `.appx` package (`AP-PK-022`), and a bundle. It refuses a package with no signature, or with a file that changed after it was signed (`AP-PK-023`). A signer that this host does not trust is not refused: the job log warns. When no target that you selected is left, the test does not start (`AP-PK-025`).

On the **Jobs** screen, a test shows **Test:** before its name. Its steps 3, 4 and 5 are **Skipped**, and its engine is **None**.

## Double click on a row

A double click on a row does the main action of the list. Enter on the selected row does the same.

| List | Action |
|---|---|
| Scheduler | Edit |
| Prerequisites, an item of the library | Edit… |
| From WinGet…, the installer list | Use selected |
| Built before | Fill from it |

Other lists have no double-click action. On **Jobs**, a click already shows the job. The command line has no lists.

## The right-click menu of a list

Right-click a row of the **Scheduler**, **Jobs**, **Workers** or **Prerequisites** list, or of the releases of **Settings > Media**. A menu opens with the actions of the buttons for that row. Each item does the same as its button, and asks the same questions. An item is not available when its button is not available. The tooltip of the item then shows why, where the button has a tooltip.

The right click selects the row first, because most buttons act on the selected row. A worker has no selection: the menu acts on the worker that you right-clicked.

Under the actions are **Copy name** and **Copy ID**, where the row has them. On the **Scheduler**, they are **Copy package ID** and **Copy item ID**. A prerequisite also has **Copy SHA-256**. Where a row can be removed, the remove item is the last item.

To open the menu with the keyboard, select the row. Then press the Menu key or Shift+F10. The command line has no lists, so this is for the window only.

| List | Items |
|---|---|
| Scheduler | Check now, Switch on or Switch off (saved at once; off while a typed change waits), Edit, Build again, Take over (an AI agent's item), Accept and Reject (a held version), Copy package ID, Copy item ID, Remove |
| Jobs | Cancel job, New version…, Raise, Lower, Retry signing, Retry without PSF, Report a problem, Select the program, Open the worker's window, Export again, Sign for release, Open log file, Collect support information, Test the package again, Save as recipe…, Copy name, Copy ID, Remove… |
| Workers | Build again, Update, Revert, Start maintenance or End maintenance, Retire, Copy name, Remove… |
| Settings > Media, Windows releases | Scan and prepare…, Open drop folder, Copy name |
| Prerequisites | Update to…, Download, Edit…, New version…, Copy name, Copy ID, Copy SHA-256, Remove… |

A Jobs item shows only where its button shows for that job, as in the job's panel.

## After a crash

If the application, the service or the host stopped during a job, the **Jobs** screen shows a panel at the next start. For each job or worker operation that did not end:

- **Revert worker** puts the worker back to its baseline. It asks first: the state kept for diagnosis is lost, and you cannot undo it. If the revert fails, the panel shows why, and the worker stays kept. It takes no jobs until a revert succeeds.
- **Keep for diagnosis** keeps the worker as it is. A kept worker takes no jobs until you revert it.

Nothing is reverted without your decision, because the worker is the evidence.

When the service stops, it cancels its jobs and puts their workers back. A job that has not ended after three minutes shows Abandoned at the next start of the service.

## When the revert at the end of a job fails

Each job reverts its worker at the end. When that revert fails, the worker still has what the installer did. An **Update** would seal that into the baseline. So AppEngine holds the worker, and the job warns: "… could not be reverted: … It is held, so no job or update gets it. To release it, revert it on the Workers screen."

- Click **Revert** for the worker on the **Workers** screen. The command line has no revert.
- After the next start of the application, the panel of the **Jobs** screen also shows the worker, with **Revert worker**.
- If the revert fails again, use **Rebuild from media…**.

The job does not try again on a worker that it held. When Hyper-V has no machine of that name any more, AppEngine does not hold it.

## Housekeeping

The application removes the files that jobs leave. It does this when it starts, and once a day while it is open. Set the days on **Settings > Folders**, under **Housekeeping**, then click **Save housekeeping**. Each value is 1 to 365 days.

A job that built removes its `captured\`, `work\` and `out\` folders after the job has ended. The job log shows when they are removed.

| Setting | Default | What is removed after the days |
|---|---|---|
| **Build folders of a failed job** | 14 days | `captured\`, `work\` and `out\` of a job that failed, was cancelled or was abandoned. The logs stay |
| **Job logs** | 30 days | All other files in the folder of the job, then the folder. The job stays on the Jobs screen |

A job that built removes its build folders itself. A job that runs or waits is never touched.

While `host.json` cannot be used as written, housekeeping removes nothing. The application log shows why. A number of days that is out of its range is one reason: the host check then shows a warning, and jobs still run. Save the days again to replace the number.

## Free up space

**Free up space…**, on the toolbar of the **Jobs** screen, removes files sooner, of any age. It opens a window, which measures each kind:

<!-- PICTURE jobs-free-up-space.png: take again. The explanation of each kind is now behind a question mark -->

![The Free up space window: build folders, job logs, exported packages and entries in the Jobs list](images/jobs-free-up-space.png)

The blue question mark at the right of each kind shows what goes with it.

- **Build folders of jobs**: the three build folders of each job that still has them.
- **Job logs**: the logs of each job that ended.
- **Exported packages in the output folder**: a package in `<workingDir>\Packages\` that its job exported to each of its locations. AppEngine removes it only when it is the same file that was exported, and the copy is still at each location. For an AppGo package, it compares each file in the `.appgo` file, and each file beside it, with the copy at each location. It does this just before it removes the package. From Azure Blob, it reads the whole package for this.
- **Packages that only some export locations have**: the window shows the locations that do not have the package. After the removal, you cannot export it there again. See [Free up space](export.md#free-up-space).
- **Entries in the Jobs list**: the line of each ended job whose folder is no longer in the jobs folder. **Retry signing**, **Export again** and **New version…** need the entry. Removing entries does not change the count of applications: each application that had a package still counts.

1. Tick what to remove.
2. Read the window. It names the amount, for example "Remove 1.2 GB from this host?", and what it is.
3. Click **Remove**. **Cancel**, Enter or Esc removes nothing.

The message above the status bar then shows how much it removed, and shows each item that it kept. You cannot get back what it removed.

**Remove one job from the list.** Select a job and click **Remove…** (Delete) on the toolbar. Or right-click a job in the list and click **Remove…**. The same window opens for that job only, with its entry ticked. Tick what else goes with the entry: its build folders, its logs, and its exported package in the output folder. Then click **Remove**. A file that you do not tick stays in the jobs folder. **Remove…** is not available for a job that still runs, waits or copies its package.

![The window that Remove… opens for one job: its entry in the Jobs list is ticked](images/jobs-remove-panel.png)

## What the notes of a package contain

Beside each package, the job writes `<package>.notes.txt` and `<package>.PackageInfo.json`. They give:

- the application, vendor and version,
- the file name and SHA-256 of the installer,
- **the arguments of the installer, as given**. If an argument contains a licence key or a password, the notes contain it too,
- each prerequisite, with what a target machine needs,
- the certificate that signed the package.
