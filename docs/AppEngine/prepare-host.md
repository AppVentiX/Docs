# Prepare the host

Host preparation is `AppEngine.PrepareHost.exe`, beside the application. It checks the host and fixes what it can. It turns on Hyper-V, creates an internal virtual switch, and adds you to Hyper-V Administrators. It creates a certificate authority and the listener certificate. It adds firewall rules for the DNS responder, the agent listener and KMS activation, and for the host proxy while that is on ([Internet for a worker](worker-internet.md)). It also creates the data folders, closes them and the working directory to other accounts, and writes two configuration files. In the window, Apply also gets the media that you select on the **Media** page.

=== "GUI"

    Host preparation starts by itself in two cases:

    - At a first installation, the last page of the installer has the box **Prepare this host now**, ticked. Click **Finish**, and host preparation starts. At an upgrade, the box is not ticked. An unattended installation starts nothing.
    - On a host where host preparation never applied its changes, the application starts it at once when it opens. It goes to **Settings > Host preparation** first. It does not start a second wizard when one is open already.

    To start it yourself:

    1. Start **AppEngine** from the Start menu.
    2. Go to **Settings > Host preparation**, and click **Prepare this host…**.

    If you close the wizard before **Apply the changes**, nothing changes. The application asks you nothing, and checks this host. Its next start opens the wizard again, until you apply.

    The wizard has nine pages, with a bar across the top. The top right corner shows, for example, "Step 1 of 9". **Nothing changes this machine before page 8, Apply.** Page 3, **Media**, only asks: Apply does the work. The coloured button at the bottom right is the next step: **Next** on pages 1 to 7, then **Apply the changes**, then **Next** to page 9, **Result**. On a host that is prepared already, **Next** is there before the run too, but **Apply the changes** is the coloured button.

    The bar marks each page behind you with a tick. **This host** has its own mark:

    | Mark at **This host** | Meaning |
    |---|---|
    | Blue circular arrow | **Apply the changes** repairs what needs action |
    | Orange warning mark | Something needs you |
    | Tick, after **Apply the changes** | Nothing is left |
    | Red cross, after **Apply the changes** | A change failed |
    | Blue circular arrow, after **Apply the changes** | The rest is done after the restart or the sign-in |

    The blue question marks at the right explain the page, the fields and the choices: point to one, or press Tab to it.

    <!-- PICTURE wizard-what-changes.png: take again. The explanation of each change is now behind a question mark -->

    ![Host preparation, page 1: What this will change, with the eight changes that it can make](images/wizard-what-changes.png)

    | # | Page | What it does |
    |---|---|---|
    | 1 | **What this will change** | Lists every change to the host that host preparation can make. On step 3, **Media**, you select what to get. After the changes to this host, Apply downloads it, copies the ISO files and prepares them |
    | 2 | **Working directory** | Shows the folder selected at installation, read-only, and the folders it creates in it. Apply puts the software and the ISO files of step 3 into these folders |
    | 3 | **Media** | What AppEngine gets: a tick for each download, files that you add, and the Windows ISO files of each release. Nothing is downloaded or copied on this page. **Next** waits for one complete release, or for **I add the media later**. After **Apply the changes**, you cannot change this page. See [The Media page](#the-media-page) |
    | 4 | **The hypervisor** | The Hyper-V settings: **Virtual switch** (`PkgRobot-Internal`), **Host address** (`172.31.7.1`), **Host port** (`8443`), **Managed name prefix** and **Worker folder** |
    | 5 | **This host** | All checks, in two tables. Filter on **Needs action**, **Worth knowing** or **Fine**. The page opens on **Needs action** when something needs action. The last column shows what happens to each item. **Re-read this host** reads the host again. **Listener port** fails when another program listens on the port of the listener, `8443` by default |
    | 6 | **Accounts** | The account in a new worker (`pkgbuilder`), and its password |
    | 7 | **The authority** | The private certificate authority that workers use to authenticate. Created if it is not there |
    | 8 | **Apply** | Lists what **Apply the changes** fixes. Under it, the table **Media** lists what Apply does with the media of step 3. After the run, it shows what is done, what did not work, and what still needs action. **Done** and **Did not take** count the media rows too. **WHAT WAS DONE** names each check by its title. A folder that could not be made shows there as a line that did not take. Apart from that, it shows the **NEXT STEPS**, without what the media rows do. Then it does the media rows, and **Stop** stops them |
    | 9 | **Result** | The end of host preparation. One sentence shows if this host can build a worker and run a job. **What is ready** lists what is ready and shows each step that remains. **Open AppEngine** starts the application. When a step of the media remains, the button is **Open Settings > Media** |

    !!! warning "Leave the settings of pages 4 and 6 at their defaults"
        You can type in the fields, but AppEngine uses only the defaults.

        - **Virtual switch** and **Host address**: workers always use the switch `PkgRobot-Internal`, and may connect only to `172.31.7.1`. With other values, host preparation makes a switch or an address that no worker uses.
        - **Host port**: the page does not keep a different value. Workers may connect only to port `8443`.
        - **Managed name prefix**: the page shows `PKG-`, and does not keep a different value. AppEngine uses the prefix under **Settings > Workers**, `PKGMGR-` by default.
        - **Worker folder**: workers always go to `<workingDir>\Workers`.
        - Page 6: workers built from the Workers screen always use the account `pkgbuilder` and a generated password.

    <!-- PICTURE wizard-hypervisor.png: page 4, The hypervisor. Managed name prefix shows PKG-. Capture it again with the bar of nine steps -->

    ![Host preparation, page 4: The hypervisor. Managed name prefix shows PKG-](images/wizard-hypervisor.png)

    ### What happens to each line

    On page 5, the column **WHAT HAPPENS** shows what happens to the item:

    | **WHAT HAPPENS** shows | Meaning |
    |---|---|
    | "Nothing to do." | The check passes |
    | "Fixed when you apply the changes." | **Apply the changes** repairs it. You do nothing |
    | "Restart first. Then apply the changes again." | Nothing now. Apply, restart, and apply again |
    | "You can do this on step 3, Media, or later on Settings > Media." | A next step, not an action now. The item has a blue information mark. Apply does it with the media that you give on page 3. Or you do it later on **Settings > Media** |
    | "You must do this: the wizard cannot do it." | Repair it yourself. Read the item: it shows how. Then click **Re-read this host** |

    At the first run, many items need action. This is normal. When Hyper-V is off, the Hyper-V PowerShell module, **Virtual switch** and **Host address** show **Restart first. Then apply the changes again.** They do not need you.

    On a new host, **Apply the changes** creates the working directory, and then it does the media. So the **Media** item shows **You can do this on step 3, Media, or later on Settings > Media.** A warning about the media or the ADK shows it too. Without a working directory, the item needs you.

    **NEXT STEPS** is apart from the checks, above the tables. It lists what you do after host preparation: supply the Windows media and the MSIX Packaging Tool, and prepare the media. It leaves out what Apply does with the media of page 3. For example, a complete release on page 3 removes the steps of the Windows media. When no step is left, **NEXT STEPS** is not there. A filter button does not hide it. Nothing is wrong while these steps are there, and they do not lock a tab. Media that is there but wrong, for example two ISOs in one folder, is a check that fails.

    **Hardware virtualisation** fails in a virtual machine without nested virtualization. The **Hyper-V role** is then not offered, and no restart is asked for. This check is only for Hyper-V on this host.

    ### The Media page

    Page 3 comes after **Working directory**. It only asks: nothing is downloaded or copied on it. **Apply the changes** on page 8 does the work, after the changes to this host. The page has two parts: **Software that AppEngine does not include** and **Windows releases**. [First use](first-use.md#page-3-media) has each click.

    ![Host preparation, page 3: Media, with the software rows and every release ready](images/wizard-media-page.png)
    <!-- PICTURE wizard-media-page.png: take again if it shows a folder of the tools: each tool has its own folder under Distro\Tools now (product CH-1727) -->

    **Software.** One row for each program that AppEngine does not include. Each row shows **Required** or **Optional**, what Apply does with it, where it comes from, and a **Licence terms** link. A required program that is not on this host shows a red **Action needed** in place of the green **Required**. It stays red until you tick its download or add its files. The line at the bottom of the window shows each program that is left. **Next** does not wait for the programs, but a worker build or a job needs them. A program that is on this host already shows its state and has no tick. The ticks start off.

    | Row | Required | On the page |
    |---|---|---|
    | **MSIX Packaging Tool** | Yes | Tick it, and Apply downloads version 1.2024.405.0 and its licence file from Microsoft into `<workingDir>\Distro\Tools\MsixPackagingTool`. It keeps the package only when Microsoft signed it, and the licence file only when AppEngine knows it. On a host with no internet, click **Add files…** and select the two files that you downloaded on another computer. Apply copies them. **Remove** takes them off the page |
    | **Windows SDK tools** (`makeappx`, `signtool`, `makecat`) | Yes | Tick it, and Apply gets the pinned package from NuGet into `<workingDir>\Distro\Tools\WindowsSdk`. It keeps only files signed by Microsoft. An installed Windows SDK is found too |
    | **Windows ADK Deployment Tools** | Yes, to prepare ISO files | Tick it, and Apply downloads `adksetup.exe` from Microsoft and installs the Deployment Tools. Without the tick, Apply leaves the ADK alone and does not list it as a change |
    | **Microsoft's Package Support Framework (PSF)** | Yes | Tick it, and Apply gets `Microsoft.PackageSupportFramework` 1.0.240212.1 from NuGet into `<workingDir>\Distro\Tools\PSF\Microsoft`. It keeps the files only when the package and each file have the SHA-256 that AppEngine records |
    | **Tim Mangan's Package Support Framework (PSF)** | Yes | Tick it, and Apply gets the pinned release and the Visual C++ runtime into `<workingDir>\Distro\Tools\PSF\TimMangan`. It keeps the files only when each one is signed by its publisher |
    | **AppGo Capture Tool** | No: only for jobs that capture with it | **Add file…**: select the file that AppventiX gave you. Apply copies it only when it passes the check in [The AppGo Capture Tool](#the-appgo-capture-tool). If not, Apply shows why and copies nothing |
    | **Azure Artifact Signing client tools** | No: only for jobs that sign with Azure Artifact Signing | Tick it, and Apply gets `Microsoft.ArtifactSigning.Client` 1.0.128 from NuGet into `<workingDir>\Distro\Tools\ArtifactSigning`. It checks them as **Get the client tools** on **Settings > Signing** does. Without the tick, AppEngine gets them when you first test an Azure profile |

    Each tick is your agreement to that download. AppEngine records who agreed to each download, and when, in `download-agreements.json` in the data folder.

    **A host with no internet.** The rows of the Windows SDK tools, both PSFs and the Azure Artifact Signing client tools have **Copy link** and **Add file…**. Tim Mangan's PSF has **Copy links** and **Add files…**. Click **Copy link**. In the menu, click the line of a file to copy its address, or click **Copy all, with file names and SHA-256**. Download the files on another computer, and copy them to this host. Click **Add file…** and select them. Apply does the checks of a download on the files, with no network. **Remove** takes them off the page. The same buttons are on **Settings > Media**: see [Media](settings.md#media) for the files of each row.

    **The offline media kit.** Below the rows are **Save the offline download script…** and **Import media kit…**. They work as on **Settings > Media**: see [Media](settings.md#media). The Media page checks the kit when you import it, and each row takes its files. Apply does the checks of **Add file…** on them. When a download fails during Apply, its row also offers **Save the offline download script…**.

    **Windows releases.** A release needs two ISO files: the Windows ISO and the Features on Demand ISO of that release. The heading shows a red **Action needed** until one release is complete or you tick **I add the media later**. Then it shows a green **Required**. **Next** waits for the same.

    A release that is ready on this host already counts too, for example when you run host preparation again after an upgrade. Such a release has an ISO file in both of its folders under `<workingDir>\Distro\OS\<release>`. The page shows it with a check: "Ready on this host: Windows 11 25H2. You can continue without ISO files." Apply does not change it. Half a release does not count.

    - **Add ISO files…** takes several files at once, of several releases. The page reads each file at once: it mounts the ISO and reads what it is. Its name does not count.
    - A moving bar shows on the release and at the bottom of the window while a file is read. You can click **Next** when that is done.
    - The page sorts the files into releases, with a badge: **complete**, a red **Action needed** with the name of the missing ISO, **select a release**, **reading** or **wrong**.
    - A Features on Demand ISO does not tell its release. It shows in the group **Features on Demand ISO without a release**: select the release in **For release**. When exactly one release waits for its Features on Demand ISO, the page selects that one. It does this also when it reads the Features on Demand ISO before the Windows ISO.
    - A file that AppEngine cannot use shows in the group **Cannot be used**, and the line shows why. Two Windows ISO files of one release make that release **wrong**.
    - **Remove** takes a file off the list. The file stays on the disk.
    - Tick **I add the media later** to go on without ISO files. The **Result** page shows the step, and **Settings > Media** shows it with a mark.

    **Next** goes on when one release is complete, when one release is ready on this host, or when **I add the media later** is ticked. The bottom bar shows what Apply does, or what **Next** waits for.

    After **Apply the changes**, **Back** to this page shows "Apply has run, so you cannot change this page now. To add media, open Settings > Media in AppEngine. Or run host preparation again." The buttons and ticks are then off. Apply plans its media rows once, when it starts.

    **What Apply does with the media.** After the changes to this host, Apply does the **Media** rows, one after the other. Each row shows a moving bar while it works.

    1. It downloads each program that you ticked, and copies the files that you added. A program that is there already shows **Already on this host.**
    2. It copies the ISO files of each release into `_import\<release>`, with the amount, the percentage and the time. A file that is not there any more is named, and its release waits for **Settings > Media**.
    3. It prepares each complete release, as **Scan and prepare** on **Settings > Media** does. This needs the ADK Deployment Tools. Without them, the row tells you, and the copy stays.

    **Stop** stops the row that runs. What is complete stays. A row that did not run shows **Not started. Settings > Media can do this later.** While the media runs, **Close** and **Restart now** wait.

    **Done** counts each media row that did work: a download, a copy or a preparation. **Did not take** counts each media row that did not work. A row that shows **Already on this host.** counts as neither. **NEXT STEPS** leaves out what the media rows did. A row that did not work keeps its step, and the row shows what to do.

    ### After Apply

    | The Apply page shows | Do this |
    |---|---|
    | "The changes are made, but they need a restart…" | Click **Restart now**. It waits while the media runs, or click **Stop** first. The wizard keeps your media choices in `wizard-media-choices.json` in the data folder. It opens again at your next sign-in, on the Apply page, and shows "The changes from before the restart are done. Apply checks the media that you chose." Click **Apply the changes** again: what is done already is not done again. Set again any value that you changed on the other pages |
    | "Sign out and sign in again before you run a job…" | Sign out of Windows and sign in again. You are now in Hyper-V Administrators, and Windows reads the groups at sign-in |
    | "This account is already in Hyper-V Administrators. It does not take effect until it signs out and back in…" | You applied again before the sign-out. This is not an error. Sign out of Windows and sign in again |
    | "This page did 2 of the media steps below and changed nothing else on this host…" | Apply found no change to make to this host, and did only the media rows. Read the media rows and **NEXT STEPS** |
    | "You must still do some things. Each item below shows what to do." | Read **STILL NEEDS ACTION**. Repair each item, then apply again |
    | "This host is prepared. Close the AppEngine window and open it again…" | Click **Next**: the **Result** page shows what is ready and what remains. Do the items of **NEXT STEPS** in their order, on **Settings > Media**. A build is refused until they are done |
    | "This host is ready. Close the AppEngine window and open it again…" | Close the application and start it again. It reads `agent-channel.json` and `media.json` only when it starts |

    The **Result** page removes `wizard-media-choices.json`. If the wizard cannot use the file after the restart, it opens on the Media page and shows why. Add the media again there, or later on **Settings > Media**.

    **SETTLED BY THE RESTART**, or **SETTLED BY THE SIGN-IN**, lists the checks that wait only for it. **Waits** counts them. They need no action.

    Below the result, the Apply page shows what host preparation did with the service **AppventiX AppEngine**:

    | The Apply page shows | Do this |
    |---|---|
    | "Host preparation restarted the AppventiX AppEngine service…" | Nothing. The service uses the new settings |
    | "…because a restart stops the jobs that run: …" | Let the jobs that it names end. Then restart the service in **Services** |
    | "…because the service did not say whether a job runs…" | When no job runs, restart the service in **Services** |
    | "The AppventiX AppEngine service is stopped…" | Nothing. The service reads the new settings when it starts |
    | "Host preparation removed … earlier listener certificate(s) and the key of each one: …" | Nothing. After a new listener certificate, the earlier one and its key are of no use. Host preparation removes them when the service uses the new one |
    | "Host preparation did not remove … earlier listener certificate(s)…" | The service does not use the new listener certificate yet. Restart the service in **Services** when no job runs. Then run host preparation again and apply |
    | "Host preparation removed the key of the earlier listener certificate …, but the certificate stays in the store." | Another program wrote the store at the same time. The certificate has no key now and cannot be used. Open **Manage computer certificates**, then **Personal** > **Certificates**, and delete it |

    Host preparation restarts the service only when the service answers that no job runs, because a stop of the service stops each job. When the machine has to restart, it leaves the service alone.

    When host preparation issues a new listener certificate, the earlier one stays in the computer's store until the service uses the new one. At the end of each run that applies changes, host preparation asks the service which listener certificate it uses. When that is the new one, or the service is stopped, host preparation removes the earlier certificate and its key. It removes only a certificate that it replaced itself, or one that a channel authority in the store issued.

=== "CLI"

    Run host preparation without a window, from an elevated prompt:

    ```
    AppEngine.PrepareHost.exe --check  [--report <path>]
    AppEngine.PrepareHost.exe --apply  [--report <path>]
    ```

    - `--check` changes nothing. It lists what `--apply` would do, and what its fixes also correct.
    - `--apply` fixes what it can. After a change, it restarts the service **AppventiX AppEngine** when no job runs. Its last line shows what it did with the service, as the GUI tab shows.
    - `--set <name>=<value>` gives a hypervisor setting. `--help` shows the other options.

    Both write `[Next]` for a check that is a next step, and then the list "Next steps, before you build a worker:". The exit code is 1 while a next step is open. `--check` and `--apply` have no Media page, and do not prepare media. `--apply` installs the ADK Deployment Tools when their check fails, as before. It records that download as agreed on the command line.

    `--apply` writes `[Wait]` for a check that waits only for the restart or the sign-in, and then, for example, "This is done after the restart."

    | Exit code | Meaning |
    |---|---|
    | 0 | The host is ready |
    | 1 | Something still stops the host, or a fix was refused |
    | 2 | It could not run: incorrect arguments, or no hypervisor |
    | 3010 | Fixes applied. Restart the host, then run `--apply` again |
    | 3011 | Fixes applied. Sign out of Windows and sign in again |
    | 1602 | The window only: it was closed before **Apply the changes** |

    !!! note "In a script"
        The program is a window program that uses your console. In `cmd`, the prompt comes back before the report shows. To get the exit code, wait for the process: `start /wait` in `cmd`, or `Start-Process -Wait -PassThru` in PowerShell.

    Each `--apply` writes its record to `<workingDir>\Logs\host-preparation-<date>-<time>.json`, with or without `--report`. The record keeps the full error of a fix that failed.

    The `--working-dir <path>` option is ignored on a host installed from the MSI. The registry value of the installer wins. Select the working directory with `WORKINGDIR=` at installation.

Each run writes a record to `<workingDir>\Logs\host-preparation-<date>-<time>.json`.

## Is the host ready?

After host preparation, **Settings > Host preparation** shows one of these:

| **Result** shows | Tabs | Meaning |
|---|---|---|
| "This host is not ready to build: … checks fail. Prepare this host can repair … of them." | Locked | Run host preparation, or run it again |
| "This host is not ready to build: … checks fail, and Prepare this host cannot repair them." | Available | Each line shows what you do |
| "This host is prepared. Do the next steps before you build a worker." | Available | Do **NEXT STEPS** on the page, in order |
| "This host is ready to build." | Available | The host is ready |

On a host without Hyper-V, some rows show "Host preparation turns on the Hyper-V role. Then restart, and run host preparation again."

The locked tabs are **Build** and **Workers**. **Settings > Media** stays open: each of its buttons shows what it waits for. When you use one, the window shows, for example: "Build is not available until this host is prepared. Settings > Host preparation shows what to do." After a repair, click **Check this host**. The button reads the host again and also checks Hyper-V.

The service button in the status bar shows **OK** after host preparation, also before the first worker. **Notifications** (the bell at the right of the top bar) then shows "This host has no worker, so no job can run. Build a worker on the Workers screen." This is normal. If the service button shows **Problem**, see [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

## The account of a worker

AppEngine makes one local account in each worker, `pkgbuilder`, when it builds the worker. It is an administrator of that worker only. AppEngine signs in to the worker with it, and runs the installer and the capture there. The account does not exist on this host or in your domain.

The build makes a random password for each worker. AppEngine keeps it on this host, encrypted, in `%ProgramData%\AppventiX\AppEngine\secrets`. Only `Administrators`, `SYSTEM` and `Hyper-V Administrators` can read that folder. If the password is lost, rebuild the worker.

Normally, you do not need this account. `worker build --account` on the command line gives a worker a different account name.

## The authority

The authority is a private certificate authority. Host preparation makes it when this host has none. It has two uses:

- Each worker gets its own certificate from it when the worker is built. The worker makes its own key, and the key does not leave the worker.
- The listener of this host, which the workers connect to, gets its certificate from it.

The host accepts only a worker with a certificate of this authority. A worker connects only to a host with a certificate of this authority. The authority does not sign packages, and other computers do not have to trust it.

The authority is valid for 20 years, and its certificates for 10 years at most. You do not buy or request something. Its key is in the certificate store of this computer and cannot be exported. An uninstall does not remove it. Without it, the workers that you built cannot connect after a new installation.

On a host that has an authority, the page offers to keep it or to replace it. Keep it. After a replacement, the existing workers cannot connect until you update each one. The page shows how many images that is.

## Host service in Hyper-V Administrators

This check gives a warning when `NT SERVICE\AppEngineService` is not in Hyper-V Administrators. MCP clients cannot build a worker until it is. Apply adds only that account to only that group. The service uses the group after it starts again. Host preparation restarts it when no job runs.

## Folder access

The application runs elevated. It runs the signing tools in `<workingDir>\Distro\Tools\WindowsSdk`, and it reads its settings from the data folder. So host preparation closes both folders to other accounts. Three checks on the **Host preparation** page show the state: **Working directory access**, **Data folder access** and **Password folder**.

**Working directory access** gives full control to `Administrators`, `SYSTEM` and `Hyper-V Administrators`, and **Modify** to `NT VIRTUAL MACHINE\Virtual Machines`. It removes the entries of other accounts in the folder tree. The fix does not change the owner of an item. When an item has an owner that is not an administrator, the result shows each such item, and the check fails until it is gone. Find out what each item is, and delete it. If Windows refuses, run `takeown /a /f <item>` first, then delete it. Media that you copied in before the folder was closed can be such an item: delete it, and add it again with **Add ISO files…** on **Settings > Media**.

The check also finds a file or a folder that was **moved** into the working directory and kept the permissions of its earlier place. **Apply the changes** gives it the permissions of the folder. It does not change the owner.

When the working directory does not exist, AppEngine creates it closed: only `Administrators`, `SYSTEM`, `Hyper-V Administrators` and the virtual machines that Hyper-V runs can change it. A working directory that exists already is not changed when AppEngine starts.

**Data folder access** gives full control to `Administrators`, `SYSTEM` and `Hyper-V Administrators` only. Standard users can then not read the data folder.

**Password folder** checks `secrets` in the data folder. It contains the passwords of the workers. Only `Administrators`, `SYSTEM` and `Hyper-V Administrators` can open it. The check also reads the owner of `secrets` and each file in it. It fails when `secrets` is a link. It also fails when an account that is not an administrator owns `secrets` or a file in it. A file that is open to other accounts also fails. **Apply the changes** removes a link at `secrets`, but not the folder that the link goes to. Then it makes `Administrators` the owner of `secrets` and closes it again. The files in it lose the entries of other accounts and inherit again, but keep their owner. Remove each file that belongs to another account. Then click **Rebuild from media…** for that worker on the **Workers** screen. If you made the file yourself, run `icacls "<file>" /setowner *S-1-5-32-544` instead. The installer also stops when `secrets` fails this check.

`secrets\export` contains the credentials of a share for the export. Only `Administrators` and `SYSTEM` can open it. `Hyper-V Administrators` cannot. The secret of an Azure signing profile, in `secrets\azure-signing`, is closed in the same way.

Host preparation stops and changes nothing if the folder tree contains a link: a junction, a symbolic link or a hard link. Remove the link, or move its target into the tree. Host preparation does not change the folders above the working directory. If another account can change one of them, the check tells you. Correct that folder yourself.

A job does not start while another account can change the tools or the packages. It stops with `AP-SG-010` and shows the account and the folder.

What this means every day:

- An Explorer window that is not elevated cannot open these folders. Use an elevated Explorer or PowerShell, or the application.
- If Explorer offers **Continue**, it adds an entry for your account. The checks accept this for an account that is directly a member of `Administrators`.

### The AppGo Capture Tool

An AppGo job needs the AppGo Capture Tool of AppventiX. AppEngine does not install it.

When the AppventiX Management Console is installed on this host, a job uses the console's own file where it is. Thus an update of the console also updates the tool. AppEngine finds the console through its entry in **Installed apps**. A job uses the console's file only when it passes the check below and only administrators can change it. If not, the job uses the copy in the tools folder, and the job log and the status show why:

    <working directory>\Distro\Tools\AppGo\AppGo Capture Tool.exe

On **Settings > Media** and on the **Media** page of host preparation, the row **AppGo Capture Tool** shows which file jobs use. When jobs use the console's file, it shows **Ready** and the path of that file. When a job cannot use the console's file and the tools folder has no copy, the row shows why.

The row **AppGo Capture Tool** puts a copy in the tools folder:

- On **Settings > Media**, **Copy from console** copies the AppGo Capture Tool of the AppventiX Management Console on
  this host. The button shows while the tools folder has no copy of the console's build, also after an update of the console.
- On **Settings > Media**, or on the **Media** page of host preparation, **Add file…** takes the file that AppventiX gave
  you. Host preparation copies it when you apply.

Each copies the file only when it is signed by AppventiX B.V., or is a build that AppEngine knows. If not, it
shows why and copies nothing. You can also copy the file yourself. Only an administrator can write in the `Distro\Tools\AppGo`
folder. Put no other file there: another file stops the tool.

Each job checks the file in the same way before it uses it. If no file passes the check, the job stops before a worker
starts (`AP-PK-031`). The message gives the reason for each file. The job log shows the file that the job used, with its
SHA-256. **Settings** > **Status**, group **Packaging tools**, shows the file that jobs use. After an upgrade of AppEngine, update each Windows 11 worker on the **Workers** screen.

Next: [Stage media](stage-media.md).
