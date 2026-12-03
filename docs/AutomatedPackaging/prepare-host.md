# Prepare the host

Host preparation is `AutomatedPackaging.PrepareHost.exe`, beside the application. It checks the host and fixes what it can. It turns on Hyper-V, creates an internal virtual switch, and adds you to Hyper-V Administrators. It creates a certificate authority and the listener certificate. It adds firewall rules for the DNS responder, the agent listener and KMS activation, and for the host proxy while that is on ([Internet for a worker](worker-internet.md)). It also creates the data folders, closes them and the working directory to other accounts, installs the ADK Deployment Tools, and writes two configuration files.

=== "GUI"

    Host preparation starts by itself in two cases:

    - At a first installation, the last page of the installer has the box **Prepare this host now**, ticked. Click **Finish**, and host preparation starts. At an upgrade, the box is not ticked. An unattended installation starts nothing.
    - On a host where host preparation never applied its changes, the application starts it at once when it opens. It goes to **Settings > This host** first. It does not start a second wizard when one is open already.

    To start it yourself:

    1. Start **Automated Packaging** from the Start menu.
    2. Go to **Settings > This host**, and click **Prepare this host…**.

    If you close the wizard before **Apply the changes**, nothing changes. The application asks you nothing, and checks this host. Its next start opens the wizard again, until you apply.

    The wizard has eight pages, with a bar across the top. The top right corner shows, for example, "Step 1 of 8". **Nothing changes this machine before page 7, Apply.** The coloured button at the bottom right is the next step: **Next** on pages 1 to 6, then **Apply the changes**. After the run, it is **Next** when the host is prepared and needs no restart. On a host that is prepared already, **Next** is there before the run too, but **Apply the changes** is the coloured button.

    The bar marks each page behind you with a tick. **This host** has its own mark:

    | Mark at **This host** | Meaning |
    |---|---|
    | Blue circular arrow | **Apply the changes** puts right what is in the way |
    | Orange warning mark | Something needs you |
    | Tick, after **Apply the changes** | Nothing is left |
    | Red cross, after **Apply the changes** | A change failed |
    | Blue circular arrow, after **Apply the changes** | The restart or the sign-in settles the rest |

    <!-- PICTURE wizard-what-changes.png: page 1, What this will change, with the bar of eight steps and the sentence about step 8, Media -->

    ![Host preparation, page 1: What this will change, with the eight changes that it can make](images/wizard-what-changes.png)

    | # | Page | What it does |
    |---|---|---|
    | 1 | **What this will change** | Lists every change to the host that host preparation can make. After Apply, step 8 gets the software and the ISO files. Step 8 downloads nothing until you click **Download** |
    | 2 | **Working directory** | Shows the folder selected at installation, read-only, and the folders it creates in it |
    | 3 | **The hypervisor** | The Hyper-V settings: **Virtual switch** (`PkgRobot-Internal`), **Host address** (`172.31.7.1`), **Host port** (`8443`), **Managed name prefix** and **Worker folder** |
    | 4 | **This host** | All checks, in two tables. Filter on **In the way**, **Worth knowing** or **Fine**. The page opens on **In the way** when something is in the way. The last column says what happens to each item. **Re-read this host** reads the host again. **Listener port** fails when another program listens on the port of the listener, `8443` by default |
    | 5 | **Accounts** | The account in a new worker (`pkgbuilder`), and its password |
    | 6 | **The authority** | The private certificate authority that workers use to authenticate. Created if it is not there |
    | 7 | **Apply** | Lists what **Apply the changes** fixes. After the run, it shows what is done, what did not work, and what is still in the way. **WHAT WAS DONE** names each check by its title. A folder that could not be made shows there as a line that did not take. Apart from that, it shows the **NEXT STEPS** |
    | 8 | **Media** | First the software that the product does not include. Then the Windows ISO files: it copies them into their folders and prepares them. At the end, one sentence tells if this host can build a worker and run a job. Only on a prepared host that needs no restart. You can skip it |

    !!! warning "Leave the settings of pages 3 and 5 at their defaults"
        You can type in the fields, but the product uses only the defaults.

        - **Virtual switch** and **Host address**: workers always use the switch `PkgRobot-Internal`, and may connect only to `172.31.7.1`. With other values, host preparation makes a switch or an address that no worker uses.
        - **Host port**: the page does not keep a different value. Workers may connect only to port `8443`.
        - **Managed name prefix**: the page shows `PKG-`, and does not keep a different value. The product uses the prefix under **Settings > Advanced**, `PKGMGR-` by default.
        - **Worker folder**: workers always go to `<workingDir>\Workers`.
        - Page 5: workers built from the Workers screen always use the account `pkgbuilder` and a generated password.

    <!-- PICTURE wizard-hypervisor.png: page 3, The hypervisor, with the bar of eight steps. Managed name prefix shows PKG- -->

    ![Host preparation, page 3: The hypervisor. Managed name prefix shows PKG-](images/wizard-hypervisor.png)

    ### What happens to each line

    On page 4, the column **WHAT HAPPENS** says what happens to the item:

    | **WHAT HAPPENS** says | Meaning |
    |---|---|
    | "Nothing to do." | The check passes |
    | "Fixed when you apply the changes." | **Apply the changes** repairs it. You do nothing |
    | "The restart settles this. Then apply the changes again." | Nothing now. Apply, restart, and apply again |
    | "Step 8, Media, helps you with this." | A next step, not in the way. The item has a blue information mark. After Apply, page 8 helps you with it |
    | "Needs you: the wizard cannot do this." | Repair it yourself. Read the item: it says how. Then click **Re-read this host** |

    At the first run, many items are in the way. This is normal. When Hyper-V is off, the Hyper-V PowerShell module, **Virtual switch** and **Host address** show **The restart settles this. Then apply the changes again.** They do not need you.

    On a new host, **Apply the changes** creates the working directory, and then page 8 gets the media. So the **Media** item says **Step 8, Media, helps you with this.** A warning about the media or the ADK says it too. Without a working directory, page 8 cannot help, and the item needs you.

    **NEXT STEPS** is apart from the checks, above the tables. It lists what you do after Apply: supply the Windows media and the MSIX Packaging Tool, and prepare the media. A filter button does not hide it. Nothing is wrong while these steps are there, and they do not lock a tab. Media that is there but wrong, for example two ISOs in one folder, is a check that fails.

    **Hardware virtualisation** fails in a virtual machine without nested virtualization. The **Hyper-V role** is then not offered, and no restart is asked for. This check is only for Hyper-V on this host.

    ### The Media page

    Page 8 comes after **Apply the changes**, with **Next**. It has three parts: **Software**, **Windows ISO files**, and at the end one sentence about this host. The bottom bar of the page shows that sentence too. [First use](first-use.md#page-8-media) has each click, and [Stage media](stage-media.md#what-the-media-page-shows) has the states.

    **Software.** One row for each program that the product does not include. Each row shows if the program is on this host, as a job judges it, and **Required** or **Optional**. Nothing is downloaded until you click **Download**. A download shows that it runs, and then one line: what came, or why it did not complete. A row whose program is there has no button.

    | Row | Required | The button |
    |---|---|---|
    | **Windows SDK tools** (`makeappx`, `signtool`) | Yes | **Download** gets the pinned package from Microsoft into `<workingDir>\Tools`, and keeps only files signed by Microsoft. An installed Windows SDK is found too |
    | **Windows ADK Deployment Tools** | Yes, to prepare ISO files | **Download** puts `adksetup.exe` in `<workingDir>\Tools`. **Apply the changes** installs it. When the row says **Installed:**, the ADK is there |
    | **Package Support Framework (PSF)** | No: only for jobs that add PSF fixups | **Download** gets the pinned release and the Visual C++ runtime into `<workingDir>\Tools\psf` |
    | **AppGo Capture Tool** | No: only for jobs that capture with it | **Copy from console** copies the AppGo Capture Tool of the AppVentiX Management Console on this host. **Add file…** copies the file that AppVentiX gave you. See [The AppGo Capture Tool](#the-appgo-capture-tool). Jobs use the console's own file when it passes the same check, else this copy. |
    | **MSIX Packaging Tool** (its own card, below the rows) | Yes | **Download** gets version 1.2024.405.0 and its licence file from Microsoft into `<workingDir>\Distro\Tools`. **Add files…** copies files that you downloaded on another computer |

    The MSIX Packaging Tool card keeps the package only when Microsoft signed it. It keeps the licence file only when it is the file that the product knows. It gets only a file that is not there. If one of the two fails, it keeps neither, and the card says why in one line. When both files are there, the card has no **Download**.

    **Windows ISO files.** This part does the same as **Settings > Media**, card **Windows releases**. It also copies your files into the folders, and shows what is in them.

    - **Add ISO files…** at a release copies the ISOs that you select into its folder, and selects the release. The product copies as an administrator, so your own account needs no permission to the folder.
    - The product asks for the space first, and keeps 512 MB free. Before it replaces a file with the same name, it asks. If it is the same file, it says so and copies nothing.
    - **Open folder** is for a copy by hand. It makes the folder of the release when it is not there, opens it and selects the release. Copy the files, do not move them.
    - Only one preparation or copy runs at a time, in the application or in host preparation.
    - **Scan and prepare** prepares each selected release that is complete, one after the other. It needs the ADK Deployment Tools, which **Apply the changes** installs.
    - **Cancel** stops the preparation. The ISO that was not complete is removed, and an ISO that was complete stays. The button then says **Try again**.

    **This host.** At the end, one sentence tells if this host can build a worker and run a job. That needs the Windows SDK tools, the MSIX Packaging Tool with its licence file, and one prepared Windows release. If something is missing, the page lists it. An optional program that is not there is named, but does not stop the host.

    - **Skip, I do this later** leaves the steps and shows what is ready. When all is ready, the button says **Finish**. It is not available while a preparation runs.
    - What you skip stays in **NEXT STEPS**, here and on **Settings > This host**.
    - When you close the window during a preparation, it asks "Stop the preparation and close?"

    The page does not build a worker. A release whose support ended shows **End of support** with a date. You can still build and use such a worker.

    <!-- PICTURE wizard-media-page.png: page 8, Media, with the Software rows, Add ISO files… at each release, the card of the packaging tool with Download, and the sentence about this host -->

    <!-- PICTURE wizard-media-end-of-support.png: page 8 with a release that shows End of support and its date -->

    ### After Apply

    | The Apply page says | Do this |
    |---|---|
    | "This machine has to restart before they take effect…" | Click **Restart now**. The wizard opens again at your next sign-in, on the Apply page. Click **Apply the changes** again. Set again any value that you changed on the other pages |
    | "Sign out and sign in again before you run a job…" | Sign out of Windows and sign in again. You are now in Hyper-V Administrators, and Windows reads the groups at sign-in |
    | "Some things are still in the way, and each one below says what to do about it." | Read **STILL IN THE WAY**. Repair each item, then apply again |
    | "This host is prepared. Close the Automated Packaging window and open it again…" | Click **Next**: page 8, **Media**, helps you with the software and **NEXT STEPS**. Or close the application, start it again, and do them in order. A build is refused until they are done |
    | "This host is ready. Close the Automated Packaging window and open it again…" | Close the application and start it again. It reads `agent-channel.json` and `media.json` only when it starts |

    **SETTLED BY THE RESTART**, or **SETTLED BY THE SIGN-IN**, lists the checks that wait only for it. **Waits** counts them. They are not in the way.

    Below the result, the Apply page says what host preparation did with the service **AppVentiX Automated Packaging**:

    | The Apply page says | Do this |
    |---|---|
    | "Host preparation restarted the AppVentiX Automated Packaging service…" | Nothing. The service uses the new settings |
    | "…because a restart stops the jobs that run: …" | Let the jobs that it names end. Then restart the service in **Services** |
    | "…because the service did not say whether a job runs…" | When no job runs, restart the service in **Services** |
    | "The AppVentiX Automated Packaging service is stopped…" | Nothing. The service reads the new settings when it starts |
    | "Host preparation removed … earlier listener certificate(s) and the key of each one: …" | Nothing. After a new listener certificate, the earlier one and its key are of no use. Host preparation removes them when the service uses the new one |
    | "Host preparation did not remove … earlier listener certificate(s)…" | The service does not use the new listener certificate yet. Restart the service in **Services** when no job runs. Then run host preparation again and apply |
    | "Host preparation removed the key of the earlier listener certificate …, but the certificate stays in the store." | Another program wrote the store at the same time. The certificate has no key now and cannot be used. Open **Manage computer certificates**, then **Personal** > **Certificates**, and delete it |

    Host preparation restarts the service only when the service says that no job runs, because a stop of the service stops each job. When the machine has to restart, it leaves the service alone.

    When host preparation issues a new listener certificate, the earlier one stays in the computer's store until the service uses the new one. At the end of each run that applies changes, host preparation asks the service which listener certificate it uses. When that is the new one, or the service is stopped, host preparation removes the earlier certificate and its key. It removes only a certificate that it replaced itself, or one that a channel authority in the store issued.

=== "CLI"

    Run host preparation without a window, from an elevated prompt:

    ```
    AutomatedPackaging.PrepareHost.exe --check  [--report <path>]
    AutomatedPackaging.PrepareHost.exe --apply  [--report <path>]
    ```

    - `--check` changes nothing. It lists what `--apply` would do.
    - `--apply` fixes what it can. After a change, it restarts the service **AppVentiX Automated Packaging** when no job runs. Its last line says what it did with the service, as the GUI tab shows.
    - `--set <name>=<value>` gives a hypervisor setting. `--help` shows the other options.

    Both write `[Next]` for a check that is a next step, and then the list "Next steps, before you build a worker:". The exit code is 1 while a next step is open. `--check` and `--apply` do not prepare media.

    `--apply` writes `[Wait]` for a check that waits only for the restart or the sign-in, and then, for example, "The restart settles this."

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

After host preparation, **Settings > This host** shows one of these:

| **Result** says | Tabs | Meaning |
|---|---|---|
| "This host is not ready to build: … checks fail, … of which Prepare this host can put right." | Locked | Run host preparation, or run it again |
| "This host is not ready to build: … checks fail, and none of them can be put right automatically." | Available | Each line says what you do |
| "This host is prepared. Do the next steps before you build a worker." | Available | Do **NEXT STEPS** on the page, in order |
| "This host is ready to build." | Available | The host is ready |

On a host without Hyper-V, some rows say "Host preparation turns on the Hyper-V role, and the restart settles this. After the restart, run host preparation again."

The locked tabs are **Build** and **Workers**. **Settings > Media** stays open: each of its buttons says what it waits for. When you use one, the window says, for example: "Build is not available until this host is prepared. Settings > This host says what to do." After a repair, click **Check this host**. The button reads the host again and also checks Hyper-V.

The service button in the status bar shows **OK** after host preparation, also before the first worker. The bell then says "This host has no worker, so no job can run. Build a worker on the Workers screen." This is normal. If the service button shows **Problem**, see [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

## The account of a worker

The product makes one local account in each worker, `pkgbuilder`, when it builds the worker. It is an administrator of that worker only. The product signs in to the worker with it, and runs the installer and the capture there. The account does not exist on this host or in your domain.

The build makes a random password for each worker. The product keeps it on this host, encrypted, in `%ProgramData%\AppVentiX\Automated Packaging\secrets`. Only `Administrators`, `SYSTEM` and `Hyper-V Administrators` can read that folder. If the password is lost, rebuild the worker.

Normally, you do not need this account. `worker build --account` on the command line gives a worker a different account name.

## The authority

The authority is a private certificate authority. Host preparation makes it when this host has none. It has two uses:

- Each worker gets its own certificate from it when the worker is built. The worker makes its own key, and the key does not leave the worker.
- The listener of this host, which the workers connect to, gets its certificate from it.

The host accepts only a worker with a certificate of this authority. A worker connects only to a host with a certificate of this authority. The authority does not sign packages, and other computers do not have to trust it.

The authority is valid for 20 years, and its certificates for 10 years at most. You do not buy or request something. Its key is in the certificate store of this computer and cannot be exported. An uninstall does not remove it. Without it, the workers that you built cannot connect after a new installation.

On a host that has an authority, the page offers to keep it or to replace it. Keep it. After a replacement, the existing workers cannot connect until you update each one. The page says how many images that is.

## Host service in Hyper-V Administrators

This check gives a warning when `NT SERVICE\AutomatedPackaging` is not in Hyper-V Administrators. MCP clients cannot build a worker until it is. Apply adds only that account to only that group. The service uses the group after it starts again. Host preparation restarts it when no job runs.

## Folder access

The application runs elevated. It runs the signing tools in `<workingDir>\Tools`, and it reads its settings from the data folder. So host preparation closes both folders to other accounts. Three checks on the **This host** page show the state: **Working directory access**, **Data folder access** and **Password folder**.

**Working directory access** gives full control to `Administrators`, `SYSTEM` and `Hyper-V Administrators`, and **Modify** to `NT VIRTUAL MACHINE\Virtual Machines`. It removes the entries of other accounts in the folder tree. The fix does not change the owner of an item. When an item has an owner that is not an administrator, the result names each such item, and the check fails until it is gone. Find out what each item is, and delete it. If Windows refuses, run `takeown /a /f <item>` first, then delete it. Media that you copied in before the folder was closed can be such an item: delete it, and add it again with **Add ISO files…** on the **Media** page.

The check also finds a file or a folder that was **moved** into the working directory and kept the permissions of its earlier place. **Apply the changes** gives it the permissions of the folder. It does not change the owner.

When the working directory does not exist, the product creates it closed: only `Administrators`, `SYSTEM`, `Hyper-V Administrators` and the virtual machines that Hyper-V runs can change it. A working directory that exists already is not changed when the product starts.

**Data folder access** gives full control to `Administrators`, `SYSTEM` and `Hyper-V Administrators` only. Standard users can then not read the data folder.

**Password folder** checks `secrets\export` in the data folder. It holds the credentials of a share for the export. Only `Administrators` and `SYSTEM` can open it. `Hyper-V Administrators` cannot. The secret of an Azure signing profile, in `secrets\azure-signing`, is closed in the same way.

Host preparation stops and changes nothing if the folder tree holds a link: a junction, a symbolic link or a hard link. Remove the link, or move its target into the tree. Host preparation does not change the folders above the working directory. If another account can change one of them, the check says so. Correct that folder yourself.

A job does not start while another account can change the tools or the packages. It stops with `AP-SG-010` and names the account and the folder.

What this means every day:

- An Explorer window that is not elevated cannot open these folders. Use an elevated Explorer or PowerShell, or the application.
- If Explorer offers **Continue**, it adds an entry for your account. The checks accept this for an account that is directly a member of `Administrators`.

### The AppGo Capture Tool

An AppGo job needs the AppGo Capture Tool of AppVentiX. The product does not install it.

When the AppVentiX Management Console is installed on this host, a job uses the console's own file where it is. Thus an update of the console also updates the tool. The product finds the console through its entry in **Installed apps**. A job uses the console's file only when it passes the check below and only administrators can change it. If not, the job uses the copy in the tools folder, and the job log and the status say why:

    <working directory>\Tools\appgo\AppGo Capture Tool.exe

The **Media** page of host preparation puts it there, in the row **AppGo Capture Tool**:

- **Copy from console**: when the AppVentiX Management Console is installed on this host, the page copies its AppGo
  Capture Tool. After an update of the console, the page shows the button again if the console has a different build.
- **Add file…**: select the file that AppVentiX gave you.

Both copy the file only when it is signed by AppVentiX B.V., or is a build that the product knows. If not, the page
says why and copies nothing. You can also copy the file yourself. Only an administrator can write in the `Tools`
folder.

Each job checks the file in the same way before it uses it. If no file passes the check, the job stops before a worker
starts (`AP-PK-031`). The message gives the reason for each file. The job log names the file that the job used, with its
SHA-256. **Settings** > **Status**, group **Packaging tools**, shows the file that jobs use. After an upgrade of the product, update each Windows 11 worker on the **Workers** screen.

Next: [Stage media](stage-media.md).
