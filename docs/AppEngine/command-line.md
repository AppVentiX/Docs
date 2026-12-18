# Command line

`AppEngine.Cli.exe` converts one installer for each call into a signed MSIX package. It does the same checks and the same job as the **Build** screen. It also builds, updates and removes workers, as the **Workers** screen does.

The program is in the installation folder, by default `C:\Program Files\AppventiX\AppEngine`. The installer does not add the folder to `PATH`. Use the full path, or run it from that folder.

```
AppEngine.Cli <command> [arguments]
```

`AppEngine.Cli --help` shows a short form of this page.

## Before you run it

- **Run it from an elevated prompt.** The program does not ask for elevation itself. If it is not elevated, it tells you and exits with code 3.
- **The service must run.** `convert` gives the job to the service **AppventiX AppEngine**, and follows it to its end. With the service stopped, `convert` exits with code 3.
- **Close the window for worker and image commands.** One program at a time changes workers. These commands exit with code 3 while the window is open. `check`, `inspect`, `certificates` and `machines` can run beside the window. So can `worker maintenance start` and `stop`: they change no machine.
- **Keep the working directory safe.** When the program starts, it examines the working directory as the service does. An account that is not an administrator must not own it or change it, and it must contain no link. If it is not safe, the program writes nothing in it, and its log goes to the data folder. Each command that uses the working directory then exits with code 3 and shows each problem. `certificates`, `machines`, `exclusions`, `repair-rules`, `recipe` and `improvement` use only the data folder, and they still run. See [Troubleshooting](troubleshooting.md#running-a-job).
- **Prepare the host first.** The command line uses the settings of the host: workers, images, certificates and the export locations.

Before it converts, `convert` finds jobs that a stopped program left. It marks them **Abandoned**, and shows a warning for each. It does not touch their workers. Revert them on the **Jobs** screen.

## Commands

**The edition decides which commands run.** The Free edition has the Diagnostics commands, which collect for support: `status`, `jobs`, `support-bundle` and `report-problem`. It also has `cancel`, because the window can cancel a job in every edition. And it has `help`, `version`, `recipe validate`, `media save-script`, `backup` and `restore`, which no edition limits. Basic and Pro have every command, also `log` and `explain`. In Free, another command is refused with `AP-LC-011` and exit code 1, and the message shows the editions that have it. The host service also refuses a job from the command line in Free. See [Editions](editions.md).

| Command | What it does |
|---|---|
| `status [--json]` | Shows the status of AppEngine, as **Settings > Status** shows it. Works when the service is stopped. With a job or batch ID, shows that job or batch |
| `convert <installer> [options]` | Converts an MSI or EXE into a signed MSIX package on a worker. Shows the job log, then the result. It refuses an `.msix` or `.appx` package: use `test`. When this host has a fault that Settings fixes, such as a missing PSF, the job waits in the queue until it is fixed. `convert` tells you before, and waits with the job. See [A job waits for the host](convert.md#a-job-waits-for-the-host) |
| `batch <file> [--no-wait] [--json]` | Adds the installers of a batch file to the queue, all of them or none. Then it waits for each job and shows the result of the batch. See [The queue and batches](#the-queue-and-batches) |
| `retry-without-psf <job-id> [--json]` | Builds a job again with PSF off, as **Retry without PSF** on the Jobs screen does. It works only for a job that built a package and whose start test found no PSF in the started application. The new job has the same installer, settings and worker, and goes into the queue. The command gives its job ID at once: follow it with `status <new-id> --wait`. See [Retry without PSF](jobs.md#retry-without-psf) |
| `status <job-id\|batch-id> [--wait] [--json]` | Shows a job or a batch: waiting, running, or how it ended. With `--wait`, it waits for the end and gives the exit code of `convert` or `batch` |
| `check <installer> [options]` | Lists what stops a conversion, as the Build screen lists it. Starts nothing. It asks what the job asks before it starts. Can somebody who is not an administrator change the signing tools, the packages or the jobs folder (`AP-SG-010`)? Is there an image and a worker for the target? Must the image be updated (`AP-IM-023`)? For an interactive job, does the image have **Finish packaging** (`AP-IM-024`)? Does the image record the engine (`AP-IM-026`)? Does its agent have each feature that the job uses (`AP-IM-030`)? With `--machine`, it asks about the image of that worker. It does not ask for a free worker |
| `inspect <installer> [--certificate-thumbprint <thumbprint> \| --signing-profile <id>] [--json]` | Shows what the Build screen shows about an installer, and what `convert` uses with no options. It names the source of the name, publisher and version. An MSI gives its ProductName, Manufacturer and ProductVersion. An EXE gives the ProductName, CompanyName and ProductVersion of its version resource. It can also give the FileVersion of the EXE, or the name in its signature. The source shows which |
| `certificates [--json]` | Lists the certificates and the Azure Artifact Signing profiles that this host can sign with |
| `machines [--json]` | Lists the workers: name, image, Windows release, target, state and activation. The last column shows `End of support` with a date when Microsoft stopped the updates of that Windows release (`endOfSupport` in JSON) |
| `worker build [<name>] [options]` | Builds a worker and its image, as **Build a worker** does. Without a name, the command suggests one and shows it |
| `worker update <name> [options]` | Updates a worker, as **Update** does |
| `worker remove <name> [--confirm]` | Removes a worker and its disks, or a machine from **Incomplete machines** |
| `worker maintenance start <name>` | Puts a worker in maintenance mode, as **Start maintenance** does: the job planner gives it no new job. See [Maintenance mode of a worker](maintain-images.md#maintenance-mode-of-a-worker) |
| `worker maintenance stop <name>` | Ends the maintenance mode of a worker, as **End maintenance** does |
| `image forget <image-id>` | Forgets an image record that no worker uses |
| `recipe validate <file> [--json]` | Checks a recipe file and changes nothing. It does not need an elevated prompt. See [Recipes](recipes.md) |
| `recipe add <file> [--json]` | Adds a recipe file to the recipes of this host. A name and version that the host has keep their content (`AP-IM-029`) |
| `recipe list [--json]` | Lists the recipes of this host. `--recipe` takes these names |
| `recipe export <job-id> --out <file> [--name <name>] [--version <n>] [--json]` | Writes the settings of a finished job as a recipe file of format version 2 (`.apprecipe`). The file has no signing, no host paths and no machine. It has the AppGo files limits that the job set. It does not write over a file. See [Recipes](recipes.md) |
| `recipe built-in [--json]` | Lists the recipes that come with AppEngine: ID, on or off, the application, and the job that tested the recipe. See [Built-in recipes](recipes.md#built-in-recipes) |
| `recipe turn-off <BR-nnn> [--json]` | Stops the jobs of this host from using a built-in recipe |
| `recipe turn-on <BR-nnn> [--json]` | Lets the jobs of this host use a built-in recipe again |
| `recipe kept [<application>] [--json]` | Lists the recipes that this host kept from jobs that succeeded. Each revision shows its number (after `#`), application, variant, revision, engine, settings and builds. A value whose name looks like a password, key, serial, licence, token or credential is hidden. With an application, lists only the applications whose name contains that text. Changes nothing. See [Recipes](recipes.md#the-recipes-of-earlier-jobs-built-before) |
| `recipe kept --id <n> [--show]` | Prints the recipe file of one kept revision, by the number that `recipe kept` shows. The secret values are hidden, so the file does not build the job as it is. `--show` prints them as the host keeps them. Exit code 0, or 1 when there is no such revision |
| `schedule list [--json]` | Lists the items of the Scheduler: the WinGet package, the version built last, how the last check ended and when the next check is. See [Scheduler](scheduler.md) |
| `schedule add <winget-id> --signing-profile <id> --accept-terms [options]` | Adds a WinGet package to the Scheduler. The service checks it and builds each new version. It takes every option of `convert` too, and keeps the form they fill. See [Scheduler](scheduler.md) for the options |
| `schedule remove <item-id> [--json]` | Removes an item from the Scheduler. Its jobs stay in **Jobs** |
| `schedule check [<item-id>] [--json]` | Asks the service to check one item, or every item, in the next minute. When the last check of an item failed, or its newest version failed before, it also shows that message, with the job, its error code and the reason. `--json` gives them in `lastChecks` |
| `schedule change <item-id> [options]` | Changes an item of the Scheduler: `--enabled`, `--interval-hours`, `--at`, `--recipe`, `--no-recipe`, `--signing-profile`, `--output`, `--disk-format`, `--json`. An option that you do not give keeps its value. See [Change a scheduled item](scheduler.md#change-a-scheduled-item) |
| `schedule accept <item-id> <version> [--json]` | Builds a version that the Scheduler holds |
| `schedule reject <item-id> <version> [--json]` | Does not build a version that the Scheduler holds, and does not try it again |
| `sign-for-release <job-id> [--confirm] [--json]` | Signs the package of a job that an AI agent built with a test certificate, as **Sign for release…** does. Without `--confirm`, it shows what it signs and signs nothing. See [Sign a package for release](jobs.md#sign-a-package-for-release) |
| `resign <package> [options]` | Signs an `.msix` or `.appx` file with a certificate of this host, as **Re-sign a package…** does. Options: `--certificate-thumbprint`, `--signing-profile`, `--package-version`, `--json`. See [Re-sign a package](jobs.md#re-sign-a-package) |
| `test <package> [--target <t>] [--priority <p>] [--no-wait] [--json]` | Installs an `.msix` or `.appx` file on a clean worker of each target, starts it and removes it, as **Test a package…** does. Nothing is built or signed. `--target` takes `windows10`, `windows11` or `server`, separated by commas. With `--json`, `result` is `Passed`, `PartlyPassed`, `Failed`, `Cancelled` or `Queued`. See [Test a package](jobs.md#test-a-package) |
| `exclusions list [--json]` | Lists every layer of the exclusion list: the built-in rules with their IDs and states, the rules of this host, and the sets of each image. See [Exclusions](settings.md#exclusions) |
| `exclusions add <rule> [--note <text>]` | Adds a rule to the list of this host. It gets the next `HO-` ID |
| `exclusions change <HO-nnn> <rule> [--note <text>]` | Changes a rule of this host. The ID stays |
| `exclusions remove <HO-nnn>` | Removes a rule of this host. The ID is not used again |
| `exclusions turn-off <FL-nnn\|BI-nnn> [--confirm]` | Turns off a built-in rule on this host. Without `--confirm`, it shows the warning and changes nothing. `FL-001` and `FL-002` stay on |
| `exclusions turn-on <FL-nnn\|BI-nnn>` | Turns on a built-in rule again |
| `exclusions export <file>` | Writes the rules of this host and the built-in rules that are off to a new file |
| `exclusions import <file> [--confirm] [--json]` | Adds the rules of a file that `exclusions export` or **Export…** made. It skips the rules that the list has already. It turns off the built-in rules that the file turned off. If the file turns off a built-in rule that is on, give `--confirm`. Without it, the command shows the rules, shows the warning and changes nothing. A file with one bad rule adds nothing. |
| `repair-rules list [--json]` | Lists the installer repair rules: the built-in rules with their states, then the rules of this host. See [Installer repair rules](settings.md#installer-repair-rules) |
| `repair-rules add <key> [<key> ...] --reason <text> [--case <text>]` | Adds a repair rule to this host. It gets the next `IH-` ID |
| `repair-rules remove <IH-nnn>` | Removes a repair rule of this host. The ID is not used again |
| `repair-rules turn-off <IR-nnn>` | Turns off a built-in repair rule on this host. The next job keeps the rows that it removes |
| `repair-rules turn-on <IR-nnn>` | Turns on a built-in repair rule again |
| `improvement [--json]` | Shows the improvement data level of this host: Off, Minimal or All, and how many records the outbox has. If a policy of your organisation limits the level, it shows "Set by your organisation" |
| `improvement set <Off\|Minimal\|All> [--json]` | Sets the improvement data level, as **Settings > Improvement data** does. A level above the policy of your organisation is refused with exit code 1. Off removes the records. The level is also written for the question at an upgrade. See [Improvement data](settings.md#improvement-data) |
| `backup <folder> [--json]` | Backs up the job history and the settings of this host to a new folder. It has no passwords and no certificates. See [Back up, restore and move](backup-restore.md) |
| `restore <folder> [--confirm] [--json]` | Checks a backup against this host and shows what a restore would do. With `--confirm`, it restores the backup. Stop the service and close the application first |
| `media save-script <folder> [--json]` | Saves the offline download script `Save-AppEngineMediaKit.ps1` and its list of files `appengine-media.json` into the folder, as **Save the offline download script…** on **Settings > Media** does. It needs no elevated prompt. See [The offline media kit](#the-offline-media-kit). Exit code 0 when both files are saved, 1 when not |
| `media import <kit.zip> [--json]` | Imports a media kit that the script made, as **Import media kit…** on **Settings > Media** does. Run it from an elevated prompt. See [The offline media kit](#the-offline-media-kit). Exit code 0: each program of the kit is on this host. 1: the kit was refused. 2: a program was not added |
| `export show [--json]` | Shows each export location of the list on **Settings > Export**: its name, its address and whether it is a default. It also shows whether credentials of its share are saved. For Azure Blob it shows when the certificate of its connection ends. It shows no user name and no password. `--json` gives `locations`, `exportByDefault` and `removeExportedPackages`. See [Export packages](export.md) |
| `export check [--json]` | Has the service do at each export location what an export does, as **Check location** on **Settings > Export** does. The exit code is 0 when the service can write to each location. No command adds a location or sets credentials: use the window |
| `jobs [--limit <n>] [--json]` | Lists the newest jobs on this host: ID, state, when it was created, application and version, and the failure code. `--limit` is from 1 to 100; the default is 20. A Diagnostics command. Changes nothing |
| `log <job-id> [--json]` | Shows the last 8000 characters of the log of a job. Basic and Pro. Changes nothing |
| `screen <job-id> [--json]` | Takes a picture of the worker's screen of a running job, for example when an installer waits for a click. The agent in the worker takes it; the service checks it and writes `screen-<n>.png` in the job folder. It shows the path of the file, or why there is no picture. A worker whose agent is older than 0.3.12 gives no picture: click **Update** for it. Basic and Pro, as MCP `job_screen`. Exit code 0 when the picture is there, 1 when not |
| `cancel <job-id> [--json]` | Cancels a job, as **Cancel job** on the Jobs screen does. A job that waits leaves the queue, and no worker is used. A job that runs is asked to stop: its worker is reverted to its baseline, and then the job shows Cancelled. Exit code 0: the service did it. 1: the job is not on this host, or has ended. 3: the service is stopped |
| `priority <job-id> <low\|normal\|high> [--json]` | Gives a job that waits a different priority, as **Raise** and **Lower** on the Jobs screen do. Case is ignored. A running job keeps its priority. It can change each job that waits, also one from an AI agent. Exit code 0: the service did it. 1: the job is not on this host, runs, or has ended. 3: the service is stopped |
| `explain <code> [--json]` | Explains an error code, for example `AP-PK-005`: its title, the cause and what to do. It needs an elevated prompt, because AppEngine reads the edition from the data folder. Basic and Pro |
| `support-bundle [--job <job-id>]... [--json]` | Writes one redacted file for AppventiX support, as **Settings > Diagnostics** does. Name 10 jobs at most; without `--job`, it contains the newest failed job. It shows where the file is. AppEngine does not send it. A Diagnostics command |
| `report-problem <job-id> [--json]` | Shows a draft of a public GitHub issue for a failed job, with the link that opens the form on GitHub. The values are redacted as in the support information. It opens nothing and sends nothing: open the link and submit the form yourself. See [Report a problem](troubleshooting.md#report-a-problem). A Diagnostics command |
| `help` | Shows the usage. Also `--help`, `-h` and `-?` |
| `version` | Shows the version, for example `v1.0.0`. Also `--version` |

## Options for convert and check

First, the program fills in what the installer gives, as the Build screen does. The ProductName, Manufacturer and ProductVersion of an MSI become the name, publisher and version, unless an option gives a different value. For an EXE, the ProductName, CompanyName and ProductVersion of its version resource do the same. The program uses the FileVersion in two cases. The ProductVersion is the same digits with fewer dots (8.981 for 8.9.8.1). Or the ProductVersion is missing, or is not a version that a package can have. If that is also not usable, the version stays empty, so give it. An EXE with no CompanyName gives the name of its signer as the publisher. The program does not check the signature for this. An EXE that only wraps the installer, such as Adobe's self-extractor, gives none of them.

| Option | What it does |
|---|---|
| `--from-capture <job-id>` | Continue from the capture of an earlier job that failed with `AP-PK-005`. The new job does not run the installer; it installs the prerequisites of the earlier job. It packs that capture with the program of `--application`, given by its whole path in the package. See [Select the program of a capture](jobs.md#select-the-program-of-a-capture) |
| `--from-job <job-id>` | Build a new version of the application of an earlier job. The job must have built a package. The job gives the settings, and the other options change them. See [Build a new version of an application](jobs.md#build-a-new-version-of-an-application) |
| `--name <text>` | The name of the application. Default: the ProductName of the MSI or of the version resource of the EXE |
| `--publisher <text>` | The publisher name that people see. Default: the Manufacturer of the MSI, or the CompanyName of the EXE. An EXE with no CompanyName gives the name of its signer. The publisher of the package is always the subject of the signing certificate |
| `--package-version <version>` | The package version, up to four numbers. The program fills missing parts with zeros. Default: the ProductVersion of the MSI or of the EXE, or the FileVersion of the EXE (see above) |
| `--output <format>` | What the job makes: `msix` (the default), `appgo` for an AppventiX AppGo package, or `appattach` for an App Attach image. An AppGo package is not signed, so it needs no certificate. The worker starts the package before the job is built (`AP-PK-038`, `AP-VF-002`, `AP-VF-003`). An export writes the files that are in the `.appgo` file. See [The output](convert.md#the-output-msix-appgo-or-app-attach) |
| `--disk-format <format>` | The disk image of an AppGo package or an App Attach image: `vhdx` (the default) or `cim`. A CIM job needs a worker of Windows 11 24H2 (build 26100) or later. Only with `--output appgo` or `--output appattach` |
| `--target <target>` | `Windows11Only` (default), `Windows10And11` or `WindowsServer`. On a host with only a Windows 10 image, a job without `--target` is refused: give `--target Windows10And11` |
| `--machine <name>` | The worker to use. A job for a busy worker waits for it. Without it, a free worker is selected |
| `--engine <engine>` | The conversion engine: `mpt` for Microsoft's MSIX Packaging Tool, or `builtin` for the built-in engine (experimental). Without it, the job uses the default engine of **Settings > Jobs**. A `builtin` job needs a worker whose image records the built-in engine (`AP-IM-026`). A name that AppEngine does not know is refused before a worker is touched (`AP-IM-025`) |
| `--recipe <name[@version]>` | A recipe of this host for the job (see `recipe list`). Without `@version`, the highest version. Microsoft's MSIX Packaging Tool takes only its exclusions. The built-in engine applies all of it. A recipe that is not on this host is refused before a worker is touched (`AP-IM-029`). See [Recipes](recipes.md) |
| `--recipe-file <file>` | A recipe file (`.apprecipe`) to start the job from. The file is added to the recipes of this host. Its values fill the job, and each option on the command line wins. An installer that its `match` does not name is refused (`AP-IM-038`). A transform that is not found once beside the installer or below it is refused (`AP-IM-039`). Not with `--recipe`. See [Recipes](recipes.md) |
| `--ignore-match` | With `--recipe-file`: use the recipe also when its `match` does not name the installer. Each difference is a warning |
| `--accept-recipe` | With `--recipe-file`: accept the internet hosts and the fix-ups of the file. Without it, a file that has them is refused, and the refusal shows each one |
| `--application <path>` | The program that the package starts, as a path that ends in `.exe`, for example `Contoso\Tool\tool.exe`. The job finds it in the package by the end of its path, and adds an application on it. An application that the capture already has on the program stays, and the job puts it first, so the start test starts that program. An MSI with no shortcut to a program needs this or `--no-application` (`AP-AN-015`; the message shows the programs of the MSI). Without it, the job selects the application that the start test starts, and its log shows which and why. See [The program to start](convert.md#the-program-to-start) and [Which program the start test starts](convert.md#which-program-the-start-test-starts) |
| `--no-application` | Builds the package with no application. Nothing in it can start. Only a service or a shell extension in it still works. The job installs and removes the package instead of the start test, and warns |
| `--certificate-thumbprint <thumbprint>` | The signing certificate. Necessary when the host has more than one |
| `--signing-profile <id>` | An Azure Artifact Signing profile that passed **Test**. Not together with `--certificate-thumbprint` |
| `--arguments <text>` | The silent arguments. Necessary for an EXE, for example `"/S"` |
| `--interactive` | You use the installer in a window onto the worker, and click **Finish packaging** on its desktop. See [Interactive installs](convert.md#interactive-installs) |
| `--msi-property <NAME=VALUE>` | An MSI public property. You can give it more than once. `REBOOT=ReallySuppress` is added unless you set `REBOOT` |
| `--no-install-log` | Does not collect the verbose conversion log |
| `--turn-off-updates <choice>` | `on` (the default) or `off`. On turns off the automatic updates of the application in the package. Without the option, the choice of the recipe or the earlier job stays. See [Turn off automatic updates](convert.md#turn-off-automatic-updates) |
| `--winget-dependencies <choice>` | What the job does with the WinGet packages that an installer from WinGet needs: `include` (the default), `before` or `refuse`. See [WinGet packages that the installer needs](scheduler.md#winget-packages-that-the-installer-needs) |
| `--include-folder` | Sends the files and folders beside the installer. At most 4 GB and 20,000 files |
| `--transform <path>` | An MSI transform (`.mst`). You can give it more than once. Applied in the order given |
| `--prerequisite <PRQ-nnn>` | A prerequisite to install before the capture. You can give it more than once |
| `--collect-log <path>` | A log file in the worker to collect. Variables and wildcards work. You can give it more than once |
| `--first-launch` | The job starts the application one time after the installer. This is **First-start capture** in Advanced |
| `--settle-seconds <n>` | How long the application runs on its first start. Use it with `--first-launch`. 1 to 600 (default 20) |
| `--priority <priority>` | How soon a free worker takes the job: `low`, `normal` (default) or `high` |
| `--no-wait` | Gives the job ID when the job is in the queue, and does not wait. Exit code 0. A job that waits for a fault of this host stays in the queue |
| `--exit-codes <list>` | Exit codes that mean success, for example `"0,1"`. 3010 and 1641 are refused |
| `--exclude <path>` | A file, folder or registry key that the capture leaves out. You can give it more than once |
| `--min-free-disk-gb <n>` | Free disk space that the worker needs. 1 to 1024 (default 10) |
| `--timeout-minutes <n>` | How long the packaging tool can take. 5 to 480 (default 40, or 120 with `--interactive`) |
| `--restarts <n>` | How many times the worker can restart during a capture with the built-in engine. 1 to 10 (default 3) |
| `--restart-wait-minutes <n>` | How long a capture with the built-in engine waits for the worker after a restart or a shutdown. 5 to 30 (default 5) |
| `--appgo-files-gb <n>` | With `--output appgo`: the gigabytes of all files beside the `.appgo` file, for this job. 1 to 1024. Without it, the job uses the limit of its recipe (a format 2 recipe can contain one), then Settings (default 4). With `--from-job`, the value of the earlier job stays |
| `--appgo-files-most <n>` | With `--output appgo`: the most files beside the `.appgo` file, for this job. 1 to 10000. Without it, Settings (default 100) |
| `--appgo-user-settings` | For an AppGo job only: bring back the user settings, a zip beside the `.appgo` file. Look at the zip before you import it in the Management Console. See [User settings and user files](convert.md#user-settings-and-user-files-appgo) |
| `--no-appgo-user-settings` | Do not ask for the user settings, also when the recipe or Settings asks for them |
| `--appgo-user-files` | For an AppGo job only: put the files of the user in the package |
| `--no-appgo-user-files` | Do not ask for the user files, also when the recipe or Settings asks for them |
| `--internet-host <name>` | A host name that the worker can reach through the host proxy while the installer runs: `download.example.com`, `*.example.com`, an optional `:port`, or `lan:name` for a host on your network. The proxy must be on. You can give it more than once. See [Internet for a worker](worker-internet.md) |
| `--package-name <name>` | The Name of the package, instead of the name made from `--name` |
| `--change-identity` | Allows a `--package-name` that is different from the last Name of this application |
| `--export` | Exports the finished package to the default locations of the list on **Settings > Export**. Refused when the list is empty or has no default: then name the locations with `--export-to`. It takes no location itself. A path that follows it is read as a second installer, and the refusal tells you to use the list |
| `--no-export` | Does not export, whatever the default on Settings is |
| `--export-to <name>` | Exports to this location of the list, by its name, in place of the defaults. Repeat it, or separate names with commas, for more locations. A name that is not in the list is refused |
| `--export-idle-minutes <n>` | For a job that exports: how many minutes its export may move no data before the job gives up on it. 1 to 1440. The default is on **Settings > Export** (30 minutes). See [How long an export may take](export.md#how-long-an-export-may-take) |
| `--psf` | Puts the Package Support Framework in front of the programs of the package, as **Package Support Framework** in Advanced. This is the default for an MSIX job. It also wins over `"psf": false` in the recipe. `--psf-kind` selects which PSF. Without the PSF of the job on this host, the job waits in the queue until it is there (`AP-PK-011`) |
| `--psf-kind <psf>` | How the job selects its PSF: `automatic` for Tim Mangan's PSF with the fixups that detection finds, `timmangan` for Tim Mangan's PSF with file redirection for each program, or `microsoft` for Microsoft's PSF, with the launcher only or the fixups of `--psf-fixups`. Without it, the job uses the `psfKind` of the recipe, else the PSF that **Settings > Jobs** selects (Tim Mangan's PSF by default). It wins over the recipe, and `--from-job` keeps the PSF of the earlier job. A different name is refused. Not with `--no-psf`. This is **PSF for this job** in Advanced. Each item of `batch` and `schedule add` take it too; `schedule change` does not |
| `--psf-fixups <file>` | A JSON file with what the job sets by hand for PSF: `fixups`, `applications`, or both. A list is the same as `fixups`. It wins over the recipe. Not with `--no-psf`. This is **Set fixups by hand**, and **Arguments, folder and scripts**, in Advanced. See [Set the PSF of an application by hand](convert.md#set-the-psf-of-an-application-by-hand) |
| `--no-psf` | Does not use the Package Support Framework, also when the job of `--from-job` or the recipe used it. Not with `--psf` |
| `--internal` | The application is your own. Its name stays out of the improvement data |
| `--json` | Writes the result as one JSON object, and nothing else |

## Options for worker and image commands

| Option | Command | What it does |
|---|---|---|
| `--from-image <image-id>` | `worker build` | Takes the Windows release, the edition, the account, the Windows activation, the prerequisites and the size from an image record of this host. A record without a size gives 8 GB, 4 processors and 100 GB. For a worker that a restore kept aside, under its own name, it also takes the address. The other options change them. See [Move to a new host](backup-restore.md#move-to-a-new-host) |
| `--memory <GB>` | `worker build` | The memory of the worker in gigabytes, from 6 to 1024. Default: the size on **Settings > Workers**, 8 at first. See [The size of a worker](build-image.md#the-size-of-a-worker) |
| `--processors <n>` | `worker build` | The processors of the worker, from 2 to the number that this host has. Default: the size on **Settings > Workers**, 4 at first |
| `--disk <GB>` | `worker build` | The disk of the worker in gigabytes, from 64 to 65536. It starts small and grows. Default: the size on **Settings > Workers**, 100 at first |
| `--medium <id>` | `worker build` | The Windows release to build from. The ID is the name of the release folder under `_import`, for example `Windows11-25H2`, as the **Build a worker** window lists it. Case does not matter. Necessary when more than one release is staged. When you leave it out with more than one release, or give an unknown ID, the command stops and lists the staged releases |
| `--edition <name>` | `worker build` | The edition. Default: the default edition of the release |
| `--account <name>` | `worker build` | The administrator account in the worker. Default: `pkgbuilder` |
| `--address <IPv4>` | `worker build` | The address on the internal switch. Default: the next free address |
| `--activation <method>` | `worker build`, `worker update` | `kms` or `not-activated` |
| `--kms-server <host[:port]>` | `worker build`, `worker update` | The KMS server. `localhost`, a loopback or a link-local address is refused |
| `--confirm-licence` | with `--activation not-activated` | Confirms a valid Windows licence for the image. Your account and the time are recorded |
| `--prerequisite <PRQ-nnn>` | `worker build` | A prerequisite to install at step 8. You can give it more than once |
| `--confirm` | `worker remove` | Removes the machine and its disks. Without it, nothing is removed |
| `--json` | all six | Writes the result as one JSON object |

**Rebuild from media…**, **Revert** and **Retire** are not on the command line. Use the Workers screen.

## The queue and batches

Each job goes into one queue in the service, and gets its ID at once. A free worker takes the highest priority job that it can build, and the oldest first. A job that no worker can ever build is refused at once.

The queue has limits, so that waiting jobs and their installer copies cannot fill the host:

| Limit | Value |
|---|---|
| Jobs from the window that wait | 500 |
| Jobs from the command line that wait | 500 |
| Jobs from AI agents (MCP) that wait | 100 |
| Jobs that wait in total | 1000 |
| Free space on the drive of the working directory after the copy of the installer | 20 GB |

A job or a batch that is more than a limit is refused, and nothing of it goes into the queue. The refusal gives the number that waits and the limit. Wait until jobs start, or cancel waiting jobs, then try again. A waiting job can fail three times at its start with a fault that the queue does not know. Then the queue refuses it with `AP-IM-035` and the last fault.

A job can also wait for a fault of this host that Settings fixes. Today that is the PSF of the job: not on this host, or its files cannot be used (`AP-PK-011`). `check`, `convert`, `batch` and MCP give a warning before the job goes into the queue: "The job waits in the queue:" and the fault. The job keeps its place, and the **Jobs** screen shows "Waiting:" and the fault. The queue checks again every 30 seconds, so the job starts after the fix. Cancel it on the **Jobs** screen, or with Ctrl+C in `convert`, while it waits. The Scheduler checks no item while this fault lasts. A fault of the job itself, such as an argument that is not valid, is still refused when you add the job. See [A job waits for the host](convert.md#a-job-waits-for-the-host).

When a job for the same installer (the same SHA-256) waits or runs, `convert` and `batch` give a warning with the job IDs. The warning also shows which of those jobs use the same recipe. The new job still goes into the queue.

A batch file is JSON. Each item has the installer, and the `convert` options as you type them. `sha256` makes sure that the file is the one you checked:

```json
{
  "format": "appengine-batch",
  "formatVersion": 1,
  "priority": "Normal",
  "items": [
    { "installer": "D:\\Installers\\putty-64bit-0.83-installer.msi", "sha256": "<64 hexadecimal characters>",
      "options": ["--target", "Windows11Only", "--machine", "PKGMGR-W1125H2"] },
    { "installer": "D:\\Installers\\7z2501-x64.msi", "priority": "High" }
  ]
}
```

- A field that the format does not know gives `AP-IM-036` with the name of the field. So does a field given two times, or a value of the wrong type.
- An item cannot give `--json`, `--no-wait`, `--interactive` or `--from-capture`. At most 500 items.
- An item can give `output` and `diskFormat`, for example `"output": "appattach", "diskFormat": "cim"`. They are `--output` and `--disk-format` in `options`, with the same refusals. Give each in one place only: a field that is also in `options` gives `AP-IM-036`.
- A relative `installer` path is read from the folder of the batch file, not from the current folder. A path such as `\setup.msi` or `C:setup.msi` gives `AP-IM-036`: it depends on the current drive.
- When an item has a problem, nothing goes into the queue. Correct the items and give the batch again.
- When the last job ends, the service writes the report `batches\batch-<id>.json` in the output folder. It gives each item's job, status, package, failure code and detail. `machine` is the worker that ran the job, and `pinnedWorker` is the worker that the item named with `--machine`. It is empty for a job that did not start. Its `result` is `Built`, `PartlyBuilt` or `NotBuilt`.
- Ctrl+C during `batch` cancels each job of the batch that waits or runs.

```
AppEngine.Cli batch D:\installers\batch.json
AppEngine.Cli batch D:\installers\batch.json --no-wait --json
AppEngine.Cli status <batch-id> --wait
```

## The offline media kit

The kit is for a host with no internet access. It contains the files that AppEngine downloads: both PSFs, the Windows SDK tools, the Azure Artifact Signing client tools, and the MSIX Packaging Tool with its licence file. The Windows ISO files and the ADK are not in it.

```
AppEngine.Cli media save-script E:\Kit
```

`media save-script <folder>` saves `Save-AppEngineMediaKit.ps1` and `appengine-media.json` into the folder. It makes the folder when it is not there. The list gives the address and version of each file. Where AppEngine records a SHA-256 for a file, the list gives it too. On a computer with internet access, run the script with Windows PowerShell 5.1 or later:

```
powershell.exe -ExecutionPolicy RemoteSigned -File E:\Kit\Save-AppEngineMediaKit.ps1
```

The script downloads each file with TLS 1.2 and compares each SHA-256 of the list. When a SHA-256 is not correct, it stops, names the file and writes no kit. Else it writes `AppEngine-media-kit.zip` beside it. Copy the zip file to the host.

```
AppEngine.Cli media import E:\Kit\AppEngine-media-kit.zip
```

`media import <kit.zip>` needs a working directory: on a host with none, run host preparation first. It checks the kit with the records of AppEngine, not with the list in the kit. It refuses the whole kit when a file is missing, a SHA-256 is not correct, or the zip file has another file or a folder. Then it adds each program that is not on this host, with the checks of **Add file…**, and gives a line for each.

## Exit codes

| Code | Meaning |
|---|---|
| 0 or 1 | For `status` with no ID: 0 when the service is OK and no line failed, 1 when it is not. A warning alone gives 0 |
| 0 | Built. For `check`: nothing needs action. For `inspect`: the installer was read. For a worker or image command: done |
| 1 | Refused before anything started. The reasons follow, one on each line. For `inspect`: the installer could not be read. Also `worker remove` without `--confirm` |
| 2 | The job or the command ran and failed. The `AP-` code and the detail follow |
| 3 | Cannot run here: not elevated, the service does not run, or the host cannot run jobs yet. A worker or image command also stops here while the window or another command line is open. Each command that uses the working directory also stops here when the working directory is not safe to use |
| 4 | Built, but the package did not reach the Content Store, or not completely. The warning `AP-PK-010` gives the reason |
| 5 | `batch`: some packages were built and some were not. The report of the batch shows which |
| 64 | The command line is not correct: an unknown option, an option given twice, or a missing value |
| 130 | Cancelled with Ctrl+C |

The first Ctrl+C cancels the job, and the worker goes back to its baseline. A second Ctrl+C ends the program at once. The next `convert`, or the window, then marks the job **Abandoned**.

## JSON output

With `--json`, the standard output contains one object and nothing else:

```json
{
  "exitCode": 0,
  "result": "Built",
  "jobId": "20260922-205809-c1c288",
  "package": "D:\\AppEngine\\Packages\\7-Zip-26.03-x64-edition_26.3.0.0\\7-Zip-26.03-x64-edition_26.3.0.0.msix",
  "exported": true,
  "exportPath": "\\\\server\\packages\\7-Zip_26.3.0.0_x64\\7-Zip_26.3.0.0_x64.msix",
  "failureCode": null,
  "detail": "Built 7-Zip-26.03-x64-edition_26.3.0.0.msix in D:\\AppEngine\\Packages. ...",
  "warnings": [ "..." ],
  "problems": [],
  "log": "D:\\AppEngine\\jobs\\20260922-205809-c1c288\\job.log",
  "installerExitCode": 0
}
```

| Field | Meaning |
|---|---|
| `result` | `Built`, `NotExported`, `ExportIncomplete`, `Ready` (a `check` with nothing that needs action), `Refused`, `Failed`, `Cancelled` or `CannotRunHere` |
| `exported` | `null` when the job did not export, `true` when the package reached the Content Store, `false` when it did not |
| `exportPath` | The file in the Content Store, when `exported` is `true`. For an AppGo package, it is the `.appgo` file |
| `package` | The package in the output folder. `null` when the package was removed from the output folder after the export |
| `problems` | What stopped a refused run |
| `warnings` | What you must know about a job that ran |
| `installerExitCode` | The exit code of the installer. `null` when it is not known |

A worker or image command writes the same object, with three more fields: `worker`, `image` and, for `worker build` and `worker update`, `steps`. Its `result` is `Done`, `Refused`, `Failed`, `Cancelled` or `CannotRunHere`.

`inspect --json` writes a different object, with `result` set to `Inspected` or `Unreadable`. It contains what the text output shows, for example the file, the type, the arguments, the install command and the identity.

## Examples

```
AppEngine.Cli certificates

AppEngine.Cli machines

AppEngine.Cli inspect D:\installers\7z2408-x64.msi

AppEngine.Cli check D:\installers\7z2408-x64.msi --certificate-thumbprint 0123456789ABCDEF0123456789ABCDEF01234567

AppEngine.Cli convert D:\installers\7z2408-x64.msi --certificate-thumbprint 0123456789ABCDEF0123456789ABCDEF01234567 --target Windows10And11 --export

AppEngine.Cli convert D:\installers\7z2408-x64.msi --machine PKGMGR-W1125H2 --certificate-thumbprint 0123456789ABCDEF0123456789ABCDEF01234567

AppEngine.Cli convert D:\installers\setup.exe --name "Contoso Editor" --publisher Contoso --package-version 4.2 --arguments "/S" --certificate-thumbprint 0123456789ABCDEF0123456789ABCDEF01234567 --json

AppEngine.Cli worker build PKGMGR-W1125H2 --medium Windows11-25H2 --kms-server kms.example.com

AppEngine.Cli worker update PKGMGR-W1125H2

AppEngine.Cli worker remove PKGMGR-W1125H2 --confirm

AppEngine.Cli image forget img-0123456789ab

AppEngine.Cli sign-for-release 20261103-120000-abcdef

AppEngine.Cli sign-for-release 20261103-120000-abcdef --confirm

AppEngine.Cli resign D:\Packages\Vendor.App_2.1.0.0_x64.msix --package-version 2.1.1.0
```

## What it does not do

- One installer for each call. For a list, use a loop in your script.
- MCP does not start interactive jobs. Only `convert --interactive` and the Build screen do.
- `check` does not ask for a free worker. The job asks that when `convert` runs. A job for a busy worker waits for it.
- The command line listens on nothing. The service opens the worker listener.
- Its log is `cli-<date>.log`, in `<workingDir>\Logs`.
