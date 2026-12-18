# Build a worker image

A worker is a Hyper-V virtual machine that AppEngine builds and manages. An image is the record of that build: the Windows release, the agent and the prerequisites. A job runs on a worker that is built from an image for its target.

A build takes 30 to 60 minutes. Most of that time is the Windows installation.

**A next step stops every build.** While the MSIX Packaging Tool or a prepared Windows release is missing, AppEngine refuses the build before it starts, and shows the step. The **Settings** tab and its **Media** entry show the warning mark, and **Notifications** (the bell at the right of the top bar) has an entry with a **Media** button. Do the step on **Settings > Media**.

=== "GUI"

    On the **Workers** screen, click **Build a worker…** (Ctrl+N). The **Build a worker** window opens.

    | Field | What to enter |
    |---|---|
    | **Windows release** | A staged release. If the list is empty, no release is staged. The window shows the folder |
    | **Edition** | Shows only when the ISO has more than one edition. The default is the default of the media |
    | **Machine name** | Starts with the managed prefix, `PKGMGR-`. The field has a suggested name that no worker or virtual machine on this host has, for example `PKGMGR-7K3Q`. You can change it. Use 15 characters at most |
    | **Address (optional)** | The address of the worker on the internal switch. Leave it empty to get the lowest free address. The box then shows **Automatic: 172.31.7.n** |
    | **Size** | The memory, the processors and the disk of this worker. The boxes start with the size on **Settings > Workers**. See [The size of a worker](#the-size-of-a-worker) |
    | **Prerequisites** | **Select…** selects the prerequisites to install on the image. See [Prerequisites](prerequisites.md) |
    | **Windows activation** | **KMS server**, or **Not activated**. See [Windows activation](#windows-activation) |

    The blue question marks at the right of the window explain the build and the fields: point to one, or press Tab to it.

    When you open the Workers screen, it reads the staged media for the **Build a worker** window again. Meanwhile the window shows **Reading the staged media…**, and **Build image** waits.

    Click **Build image**, at the bottom of the window. If something needs action, the window shows each problem at the left of the button before anything starts.

    A next step shows above the form, with **Open Settings > Media**. **Build image** then waits, and the line beside it shows "Build image waits for the step above." With no worker yet, the **Workers** screen shows the same step. When nothing remains, it offers **Build a worker…**.

    ![Build a worker: a next step stops the build](images/build-next-step.png)

    During the build, a bar of thirteen segments shows the steps. Each segment shows the number of its step. Segment 4, **Install Windows updates**, shows **Skipped**: only an update of a worker uses it. Hold the pointer on a segment to see its name. Under the bar, "Step N of 13: …" shows the current step, and each completed step shows its time. **Stop**, at the bottom of the window, cancels the build. You can close the window: the build goes on. While it runs, the button **Build a worker…** on the Workers screen shows the machine and the step, for example **Building PKGMGR-VMW001, step 6 of 13**. Click the button to open the window of the build again.

    One build runs at a time. When the build ends, the button shows **Build a worker…** again. The next click opens the window on the form, with the values of the last build. A suggested machine name that is now in use gets a new suggestion. The steps and the result of the last build are not shown again.

=== "CLI"

    Run from an elevated prompt, with the application window closed:

    ```
    AppEngine.Cli worker build PKGMGR-001 --medium Windows11-25H2 --kms-server kms.example.com
    ```

    The name is optional. Without it, the command takes the managed prefix and four random characters, and shows the name that it chose. With `--json`, the `worker` field gives it.

    | Option | What it does |
    |---|---|
    | `--medium <id>` | The Windows release to build from. The ID is the name of the release folder under `_import`, for example `Windows11-25H2`, as the **Build a worker** window lists it. Case does not matter. Necessary when more than one release is staged. When you leave it out with more than one release, or give an unknown ID, the command stops and lists the staged releases |
    | `--edition <name>` | The edition to install. Default: the default edition of the release |
    | `--account <name>` | The administrator account in the worker. Default: `pkgbuilder` |
    | `--address <IPv4>` | The address on the internal switch. Default: the next free address |
    | `--activation <method>` | `kms` or `not-activated`. Default: the activation of the newest image on this host |
    | `--kms-server <host[:port]>` | The KMS server. This also sets `--activation kms`. `localhost`, a loopback or a link-local address is refused |
    | `--confirm-licence` | With `--activation not-activated`: confirms that your organization has a valid Windows licence for the image |
    | `--prerequisite <PRQ-nnn>` | A prerequisite to install at step 8. You can give it more than once |
    | `--json` | Writes the result as one JSON object |

    While a next step remains, the command stops before the build with "Do this step before you build a worker: …" and exit code 1.

    The command shows one line for each step when the step starts and ends. Ctrl+C stops the current step and leaves the machine part-way. A second Ctrl+C ends the program at once.

    The steps go to the command line log, `<workingDir>\Logs\cli-<date>.log`.

## The machine name

- It must start with the managed prefix. The prefix stops AppEngine from changing a virtual machine that it did not make.
- It has at most 15 characters: letters, digits and hyphens. The name is also the Windows computer name of the worker.
- A name that is already in use is refused.

## The address

The address must be on the subnet of the internal switch. The address of the host is `172.31.7.1`. It must not be the address of the host or of another worker. The worker keeps its address: an update keeps it, and a rebuild gives it back. Two workers on one address cause failed jobs when both run.

## Windows activation

| Choice | What happens |
|---|---|
| **KMS server** | Give the name or address of your KMS server, with `:port` when it is not 1688. A worker has no DNS, so the server is necessary. Do not give `localhost`, a loopback or link-local address, an address of this host, or an address on the internal switch. The relay does not connect to them. So this host cannot be the KMS server of its workers. This host can still activate itself against a KMS server on your network: AppEngine does not change the activation of this host. Windows activates at step 10 through a relay on this host. The relay accepts connections only from the address of that worker. The worker stays on the internal switch. The host needs the **KMS relay reachable** firewall rule, which host preparation makes |
| **Not activated** | Windows stays in notification mode. You confirm that your organization has a valid Windows licence for the image. AppEngine records who confirmed it, and when |

The choice starts from the newest image. After the build, the Update window of the worker shows it. You can change the KMS server there, before an **Update**.

## The size of a worker

Each worker has its own memory, processors and disk:

| Value | Default | What it can be |
|---|---|---|
| Memory | 8 GB | 6 GB to 1024 GB. The memory is static: a worker that runs takes all of it |
| Processors | 4 | 2 to the number of logical processors of this host. A host with fewer than 4 has its own number as the default |
| Disk | 100 GB | 64 GB to 65536 GB. The disk starts small, and grows as the worker uses it |

- **For each new worker:** set the size on **Settings > Workers**, card **Size of a new worker**, and click **Save size**. The window, the command line and AI agents use it for the next worker.
- **For one worker:** change it in **Build a worker**, or with `--memory`, `--processors` and `--disk` of [`worker build`](command-line.md).
- **For a worker that exists:** use [**Rebuild from media…**](maintain-images.md#rebuild-from-media). Do not change the memory or the processors in Hyper-V Manager.

AppEngine refuses a value outside these limits. It only warns, and still builds, in two cases:

- **The memory does not fit.** AppEngine adds the memory of all workers that are not retired, and 8 GB for Windows on the host. If the host has less, not all workers can run at the same time. If this worker alone does not fit, it may not start.
- **The drive could run full.** The drive of the workers has less free space than the full disk and the memory of this worker.

## The steps of a build

The steps of a build have the numbers 1 to 13. Step 4, **Install Windows updates**, is only for an update of a worker: a build skips it.

| # | Step | What it does |
|---|---|---|
| 1 | Check this host | Runs the host checks. Stops if something blocks |
| 2 | Build the answer file | Selects the address, makes and keeps the worker password, and makes `<name>-unattend.iso` |
| 3 | Create the machine | The memory, processors and disk that you chose, media attached. By default: 8 GB static memory, 4 processors and a 100 GB dynamic disk |
| 4 | Install Windows updates | Skipped in a build. An update of a worker uses it, see [Internet for a worker](worker-internet.md) |
| 5 | Install Windows | Unattended, with no network. Limit: 60 minutes |
| 6 | Install the packaging tool | The tool, its licence, and the capture driver from the Features on Demand media |
| 7 | Install the agent | The worker makes its own key, and the host signs the request. No private key moves |
| 8 | Install the prerequisites | Installs the prerequisites of the image, in order |
| 9 | Harden the image | Turns off what makes noise in a capture. Refuses if Tamper Protection is on |
| 10 | Reboot and settle | Activates Windows, restarts, and waits five minutes |
| 11 | Calibrate the exclusion set | Four empty captures. What they record becomes the exclusion set of the image |
| 12 | Seal the image | Answers the first-run dialog of the tool, shuts down, and makes the checkpoint `baseline` |
| 13 | Write the image record | Registers the image and the worker |

A build always ends with the worker turned off. The full log is `<workingDir>\Logs\prep-<worker>-<run id>.log`.

## Check the result

=== "GUI"

    A build that worked shows the steps of a build as completed, each with its time. The new worker has a card on the Workers screen, with the state **Ready**. See [Image states](#image-states).

    A build that failed shows the `AP-` code and the reason at the step that failed. They are under the step list in the **Build a worker** window. Find the step and the code in [Troubleshooting](troubleshooting.md#building-a-worker-image).

=== "CLI"

    `worker build` exits with code 0, and with `--json` the `result` is `Done`. Then run `AppEngine.Cli machines`. The new worker is in the list, with its image and target.

    A failed build exits with code 2. The `AP-` code and the reason follow. See [Exit codes](command-line.md#exit-codes).

## When a build fails

A build that fails or stops after step 3 **does not remove the machine that it made**. Click **Incomplete machines…** on the Workers screen. The window lists each virtual machine with the managed prefix that no image includes.

=== "GUI"

    1. In the **Incomplete machines** window, tick "I understand this permanently deletes the machine and its disks".
    2. Click **Remove** in the row of the machine.

=== "CLI"

    ```
    AppEngine.Cli worker remove PKGMGR-001
    AppEngine.Cli worker remove PKGMGR-001 --confirm
    ```

    Without `--confirm`, the command shows what it found, and removes nothing.

When the machine is gone, AppEngine also deletes the password that the build stored for it.

AppEngine first makes sure that it can remove the machine. It then turns the machine off and removes it. To build again with the same name, remove the machine first.

## Image states

Each image has a card on the **Workers** screen, with the name of its worker. **Cards** and **Rows**, under **Incomplete machines…**, show the workers as cards or as one row each. A chip on the card shows the state of the worker, for example **Ready**, **Updating**, **Maintenance** or **Retired**. **Updated** on the card shows how many days ago the image was calibrated. The next line gives the Windows patch level of the image: the Windows build, and the newest installed Windows update with the day of installation. This line is information only: an old patch level does not stop a job. **Details** beside it lists all the installed Windows updates by KB article, newest first. An image that an earlier version recorded shows that its updates are not recorded: the next **Update** records them. The `machines` command and the MCP tool `list_machines` show the build and the newest update too.

While a job, a build, an Update, a revert, **Retire** or **Remove…** runs on a worker, its card shows that work. It shows the steps as blocks and a line that names the step, for example "Step 4 of 6: Capturing". It also shows the time that the work has run, for example `12 min`. The blocks of a job have the accent colour. The blocks of a build or an Update are grey, with their step numbers. Only the steps that the run does have a block. A revert, **Retire** and **Remove…** have no numbered steps. The step can be up to 30 seconds behind. While a job runs, the application and the version of the job are a link: it opens the job on the **Jobs** screen.

When nothing runs on a worker, one line gives its last job: the application, the version, the result and the time. The result is **Built**, **Tested**, **Cancelled**, **Abandoned** or the error code. A job of an earlier day shows its date.

A card with a red frame is a held worker: a job keeps it. The line at the top shows why. **Revert** asks first, then reverts the worker and releases it, as on the **Jobs** screen. **Show the job** opens the job. **Update** is not offered.

Under the name of Windows, a card shows **End of support** with a date when Microsoft stopped the updates of that release. **Settings > Media** and **Build a worker** show it too. The date is for the Enterprise and Education editions, and Windows 10 can have paid updates. For Windows Server, it is the end of the extended support. The label is information only: you can still build and use such a worker.

<!-- PICTURE worker-card-end-of-support.png: a worker card on the Workers screen that shows End of support and its date -->

A warning line shows on the card when the image was calibrated 90 days ago or more, or when no active worker is built from it.

An image that is behind shows one of these levels. The Update window of the worker shows which, and lists each reason with its remedy. The card shows each reason as a warning line in that colour.

| Level | Meaning |
|---|---|
| **Update required** (red) | The image is behind AppEngine or the settings of this host. AppEngine does not start a job on it. See [When an image is behind](maintain-images.md#when-an-image-is-behind) |
| **Update recommended** (orange) | The image is behind, and jobs still run. An update is worth doing. An image calibrated 180 days ago or more shows this level |

The **Activation** fact in the Update window shows the state of Windows when the image was sealed. A warning shows when a KMS activation ends within 30 days. **Update** renews it. See [Keep images current](maintain-images.md).

Next: [Signing](signing.md).
