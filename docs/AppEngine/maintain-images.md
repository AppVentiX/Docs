# Keep images current

Each image has a card on the **Workers** screen. **Update**, **Revert**, **Start maintenance** (or **End maintenance**), **Retire** and **Remove…** are buttons on the card. **Update** opens the Update window, with the facts of the image and the options of the update. **Rebuild from media…** is in the Update window. For an image with no machine, **Forget** is in the Update window in place of **Update**.

| Action | Window | Command line |
|---|---|---|
| Update | **Update** | `worker update` |
| Revert | **Revert** | Not available |
| Maintenance mode | **Start maintenance**, **End maintenance** | `worker maintenance start`, `worker maintenance stop` |
| Retire | **Retire** | Not available |
| Rebuild from media | **Rebuild from media…** | Not available |
| Build the worker of an image with no machine again | **Build again** | `worker build --from-image` |
| Remove the machine | **Remove…** | `worker remove` |
| Forget the image record | **Forget** | `image forget` |

The command line acts on workers by name. Run it from an elevated prompt, with the application window closed. To list the workers:

```
AppEngine.Cli machines
```

In the window, a right-click on a worker opens a menu with **Build again**, **Update**, **Revert**, **Start maintenance**, **Retire** and **Remove…**. See [The right-click menu of a list](jobs.md#the-right-click-menu-of-a-list).

## Update

An update runs steps 7 to 13 again on the existing machine, and writes the image record again. It does not install Windows or the packaging tool again. When the host proxy is on, step 4 comes before them: it installs the Windows updates of the worker, and then updates Microsoft Edge and the WebView2 Runtime. See [Windows updates in an Update](worker-internet.md#windows-updates-in-an-update).

- Update after you install a newer version of AppEngine. The worker then gets the new agent.
- For a KMS image, an update activates Windows again. This renews the activation.
- An update keeps the address of the worker on the internal switch.
- An update installs prerequisites that you added to the image. It cannot remove a prerequisite.

=== "GUI"

    1. On the **Workers** screen, click **Update** on the card of the worker. The Update window opens.
    2. Optional: change the KMS server or the prerequisites in the window.
    3. Click **Update** in the window. The window shows the steps, and **Stop** stops the update.

    ![The Workers screen: a card for each worker, with Update, Revert, Start maintenance, Retire and Remove…, and Build a worker… above the cards](images/workers-screen.png)

    ![The Update window: the image, the options of the update, and Rebuild from media, Cancel and Update](images/worker-update-window.png)

=== "CLI"

    ```
    AppEngine.Cli worker update PKGMGR-001
    AppEngine.Cli worker update PKGMGR-001 --kms-server kms2.example.com
    ```

    `--kms-server` changes the KMS server of a KMS image. `--activation` gives a method to an image that recorded none. The steps that an update does not run show as `skipped`.

!!! warning "An update seals the machine as it is"
    An update makes the current disk the new baseline. Do not experiment in a worker before you update it. If you did, use **Rebuild from media…** instead.

## When an image is behind

AppEngine compares each image with this version of AppEngine and with the settings of this host. An image that is behind shows a warning line for each reason on its card, and a mark shows on the **Workers** tab. Click **Update** on the card: the Update window lists each reason with its remedy.

| Mark | What it means for jobs |
|---|---|
| **Update required** (red) | AppEngine does not start a job on the image. When another image for the target is current, the job goes to that image. Otherwise the job stops with `AP-IM-023` |
| **Update recommended** (orange) | Jobs still run. An update gives the image something better |

| Reason | Mark | Remedy |
|---|---|---|
| The agent in the image does not have a feature of this version of AppEngine. The reason shows each feature: "Update this worker to use: …" | Orange | **Update** |
| A worker of the image connects to a different address or port than the listener of this host | Red | **Update** |
| The channel authority that signed the certificate of the worker is no longer trusted | Red | **Update** |
| An earlier channel authority, which is still trusted, signed the certificate of the worker. The agent in the worker does not trust the current authority | Red | **Update** |
| The packaging account of the worker is not the account of the image | Red | **Rebuild from media…** |
| The exclusion set does not leave out the cache of Windows Installer | Orange | **Update** |
| The image was calibrated 180 days ago or more | Orange | **Update** |

Each feature that needs the agent names the agent version that brought it. These features need the agent in the worker:

- the built-in engine, restarts in a built-in capture, and the trace of the installer
- interactive installs, and restarts in an interactive built-in capture
- the MakeAppx error in a failed job, and the check that PSF fixups loaded

An image with an older agent shows **Update recommended**, and its reason lists the features that it does not have. When a job uses one of these features, AppEngine does not give the job to that image. It gives the job to another image for the target whose agent has the feature. If no image has it, the job stops with `AP-IM-030` before it touches a worker. When the images for the target are passed over for different reasons, the message gives each code, for example `AP-IM-023` and `AP-IM-030`. A job pinned to a worker of that image stops too. The Build screen, `check` and the MCP tool `check_job` show this before you start the job.

The built-in engine, its restarts and the trace apply to a job on the built-in engine. Interactive installs apply to an interactive job, and their restarts to an interactive job on the built-in engine. The MakeAppx error and the PSF check never stop a job: without them, the job runs as before.

## Revert

**Revert** reverts the worker to its `baseline` checkpoint, and releases a hold on it. If Hyper-V has no machine of that name, it tells you. Then use **Remove…** to forget the worker.

## Maintenance mode of a worker

**Start maintenance** puts a worker in maintenance mode. The job planner gives it no new job until you end the maintenance. Maintenance mode changes nothing on the machine, and you can undo it.

- A job that runs on the worker continues to its end. The chip shows **Busy** until then, and **Maintenance** after.
- In Free, and for 30 days after a paid licence ends, one worker is out of maintenance mode. **End maintenance** on a second worker is refused (`AP-LC-016`), and the **Workers** screen shows why. See [Editions](editions.md#workers-at-the-same-time).
- **Update**, **Revert**, **Retire**, **Rebuild from media…** and **Remove…** stay available.
- A job for the target goes to another free worker. When no other worker is free, the job waits in the queue. It starts when you end the maintenance.
- The worker stays in maintenance mode when AppEngine or the host starts again, and after an update or a revert. A rebuild or a removal ends it.
- An AI agent sees a worker in maintenance mode in `list_machines`. No MCP tool can start or end it.

=== "GUI"

    1. On the **Workers** screen, click **Start maintenance** on the card of the worker. The chip shows **Maintenance**, and a line on the card shows that the worker gets no new job.
    2. To give the worker jobs again, click **End maintenance** on the card.

=== "CLI"

    ```
    AppEngine.Cli worker maintenance start PKGMGR-001
    AppEngine.Cli worker maintenance stop PKGMGR-001
    ```

    `machines` shows such a worker as `maintenance`. `worker maintenance start` on a retired worker is refused.

## Retire

**Retire** reverts the worker and marks it retired. A retired worker gets no jobs. The machine stays until you remove it. You cannot undo Retire. When you need the worker again, build a new one.

## Rebuild from media

**Rebuild from media…** deletes the machine and its disks. It then runs the steps of a build again, from the same media and edition. The new machine gets the size of the old one, not the size on **Settings > Workers**.

- AppEngine checks the host, the media and the edition before it deletes anything.
- A rebuild that would install a different edition is refused.
- The old image record goes only when the new worker is recorded.

Click **Update** on the card of the worker, then **Rebuild from media…** in the Update window. A window shows the machine, what goes, and the [size](build-image.md#the-size-of-a-worker) of the new machine. Change the size there if you want another one. Click **Rebuild** to go on. You cannot undo a rebuild. If a rebuild fails part-way, the image record keeps the media, the edition and the size. Its card then shows **No machine**.

To build the worker again with the same settings:

=== "GUI"

    Click **Build again** on the card. **Build a worker** opens with the name, the size, the Windows release, the edition, the account, the activation and the prerequisites of the image. The worker gets the next free address. When the build succeeds, AppEngine forgets the old image record.

=== "CLI"

    ```
    AppEngine.Cli worker build PKGMGR-001 --from-image img-0123456789ab
    ```

    The old image record stays. Remove it with `image forget`.

## Remove the machine

Removing deletes the machine and its disks, and forgets the worker. If no other worker is built from the image, the image record goes too. You cannot undo a removal.

Removing also deletes the files that Hyper-V wrote in the worker's folder, for example a `Memory.dmp` after an error in the worker. Then it deletes the folder. When the folder contains a file that Hyper-V did not write, AppEngine does not delete that file. The folder stays, and the result and the log name the folder and the files. Examine the files, then delete the folder. **Incomplete machines** does the same.

=== "GUI"

    1. On the **Workers** screen, click **Remove…** on the card of the worker.
    2. Read the question. It names the machine, shows what goes, and shows if jobs for the target can still run.
    3. Click **OK** to go on. **Cancel**, Enter or Esc changes nothing.

    **Incomplete machines…** on the **Workers** screen opens a window with the machines that no image includes. A row marked **password only** there is a stored packaging-account password with no worker and no machine. **Remove** in its row deletes only that password. AppEngine keeps it when a worker has the name, a build uses the name, or a virtual machine has the name. It also keeps it when Hyper-V does not answer.

=== "CLI"

    ```
    AppEngine.Cli worker remove PKGMGR-001
    AppEngine.Cli worker remove PKGMGR-001 --confirm
    ```

    Without `--confirm`, the command shows the same text as the question in the window, and removes nothing. It exits with code 1.

    For a **password only** row, `worker remove <name> --confirm` then deletes only that password. It refuses when a worker or a virtual machine has the name, or when Hyper-V does not answer.

If Hyper-V has no machine of that name, AppEngine deletes nothing and only forgets the worker. If the delete fails, the worker is marked retired, so it gets no jobs.

## Forget an image record

Forget removes an image record that no worker uses. It touches no machine.

=== "GUI"

    Click **Update** on the card of the image. For an image with no registered machine, the Update window shows **Forget** in place of **Update**. Click **Forget**.

=== "CLI"

    ```
    AppEngine.Cli image forget img-0123456789ab
    ```

    The command is refused while a worker is built from the image. Remove the worker instead.

## Replace the channel authority

The channel authority is the private certificate authority of this host. It issues the certificate of the listener and one certificate for each worker. Its private key cannot be exported, so you cannot back it up or move it. When the authority is lost, you make a new one and give each worker a new certificate.

### A new host, or a host that you install again

The workers do not move to a different host. Their passwords are encrypted for this computer only.

1. Install AppEngine and run host preparation. Page 7 creates a new authority. Host preparation also issues the certificate of the listener and writes `agent-channel.json`.
2. Stage the media again. See [Stage media](stage-media.md).
3. Restore a backup of the old host. The restore keeps each worker aside with its build settings. See [Back up, restore and move](backup-restore.md#move-to-a-new-host).
4. Build each worker again: click **Build again** on its card on the Workers screen. Without a backup, build each worker as new. See [Build a worker image](build-image.md).

### The same host: the authority is lost or must be replaced

Do this when host preparation shows "This host has no channel authority", or when somebody could have a copy of the key. Run no job until the last step is done. A worker that is not updated cannot connect to the new listener.

1. If the old authority is still there and you replace it, remove it. Open `certlm.msc`, **Personal > Certificates**. Delete the certificate with the friendly name **AppEngine channel authority**.
2. Run host preparation, and apply the changes. It creates a new authority and puts it first in `trustedAuthorityThumbprints`. "Listener certificate" fails, because the old authority issued the certificate of the listener. Host preparation issues a new one and writes its thumbprint in `agent-channel.json`. "Certificates of the service" still fails, because the file names the old authority. At the end, host preparation restarts the service when no job runs. Then it removes the old certificate of the listener and its key. If a job stopped the restart, it removes them at the next apply after the service's restart.
3. Open `<dataFolder>\agent-channel.json`. Remove each old thumbprint from `trustedAuthorityThumbprints`. Keep the first one.
4. Run host preparation again. All checks pass. Restart the service **AppventiX AppEngine**.
5. Click **Update** for each worker on the Workers screen. Step 7 of the update gives the worker a certificate from the new authority. If an update fails, use **Rebuild from media…**. Step 7 also removes the old authority from the Root store of the worker, when `agent-channel.json` no longer trusts it. The line of step 7 gives the number of certificates that it removed, and the thumbprint and subject of each.

**With the window of host preparation.** On page 7, select **Create another authority, and use it from now on.** Then apply the changes. That does step 2 without step 1: the window creates a second authority and deletes nothing. The old certificate stays in the store of the computer, and step 3 removes its trust. Continue with step 3.

After step 2, each worker that is not updated shows **Update required**, and AppEngine starts no job on it (`AP-IM-023`).

An update copies each trusted authority into the worker. It skips one that this host does not have, and its step 7 names it. Step 7 stops before it changes the worker when the first thumbprint in `trustedAuthorityThumbprints` is not the newest authority of this host. Then run host preparation.

## Good to know

- **No action takes a worker from a running job.** These actions refuse a worker that something else holds, and name the holder.
- **While an action runs, the buttons of the other cards are off.** An Update or a Rebuild shows its steps in the Update window, and **Stop** there stops it. When an action ends, the result stays on the card.
- **When you start an action on a worker, the Update button on its card shows Progress while it runs.** It opens the window that shows the steps of the action. The card shows: "An action runs on this worker. Click Progress to see its steps." A step shows its time as `hh:mm:ss`, for example `00:02:30`. For an action that did not start in this window, **Progress** is not offered: the card shows its progress.
- **While a job runs on a worker, its card shows the progress of the job.** The card shows the application and the version of the job, as a link to the job. Six blocks show the steps of the job, as on the **Jobs** screen. A click on a block does nothing on the card. A line shows the step as the **Jobs** screen does, for example "Step 4 of 6: Capturing". When the worker waits for its operator, the card tells you: click **Finish packaging** on the desktop of the worker. For an interactive job, the card shows that the job is interactive. **Update** shows **Progress**: it opens the job on the **Jobs** screen, with the job selected. When the state above the list or the filter text hides the job, the screen shows **All** and clears the filter text. The card reads the job's log every 30 seconds, so the step can be up to 30 seconds behind the **Jobs** screen. **Revert**, **Retire** and **Remove…** are off until the job ends. **Pause** stays on: the job continues to its end.
- **A card shows how many jobs wait for its worker, for example "Next: 2 queued".** A job that is pinned to a worker counts for that worker only. Another job counts for each worker that can take it, so one job can count on more than one card. A card with work that runs does not show the line.
- **A card shows "Update recommended: agent x, host y" when the agent in its image is older than AppEngine uses.** The line also shows what an **Update** gives. AppEngine does not judge the Windows updates.
- **A card warns when the drive of the worker disks is low on space.** For example "8 GB free on the worker volume; a job needs 10 GB." This is the drive of the `Workers` folder in the working directory. The minimum is 10 GB unless the image sets another. Free some space on that drive.
- **While something runs on a worker, a line under its name shows the load of the worker.** For example `CPU 42 % · 5.1 / 8 GB · 41 GB free`. It gives the use of all processors, the memory in use of the total, and the free space on C:. The agent in the worker measures these values every 5 seconds. Click the line to open **Load of** *worker*. It shows a graph of each value over the last 5 minutes. It also shows the 5 processes that used the most processor time. The worker reports these values itself, so they are for display only. A worker that does not run has no line. A worker with an older agent has no line, and its image shows **Update recommended** until you update it.
- **Closing the window asks first** during a scan, a build, an update, a rebuild, a revert, a retire or a removal. A job continues when the window closes.
- **The managed prefix can change.** Earlier prefixes stay managed, so you can still see and remove the old workers.
- The Workers screen acts on the first worker of each image. A second worker of the same image is refused on the command line.
