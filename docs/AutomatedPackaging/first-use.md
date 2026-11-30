# First use

This page takes you from a host without the product to your first package. Do the parts in order. Each step has one action.

The pages for later are linked. You do not need them now.

!!! tip
    The steps are for the window (**GUI**). Where the command line can do a part too, there is a **CLI** tab.

## 1. Collect what you need

- A computer with Windows Pro, Enterprise, Education or Business. You can restart it, and no other important work runs on it.
- Virtualization (VT-x or AMD-V) is on in its firmware.
- 16 GB of memory at least. 60 GB of free disk space at least.
- A local administrator account on it.
- Internet on it, for the downloads.
- The .NET 10 Runtime (x64) and the ASP.NET Core 10 Runtime (x64). See [two runtimes](install.md#before-you-start-two-runtimes).
- A Windows 11 25H2 installation ISO, and the Features on Demand ISO of Windows 11 25H2.
- The MSIX Packaging Tool and its licence file. These are two files.
- A Windows licence for the worker.
- A second computer with Windows 11, to try the package.

[Requirements](requirements.md) says where you get each file. You can start with a different Windows release: see [Which release to start with](requirements.md#which-release-to-start-with).

## 2. Install the product

=== "GUI"

    First install the two .NET runtimes. Then start `AutomatedPackaging-<version>.msi`.

    ### Welcome

    Click **Next**.

    ![The installer: the Welcome page](images/fu-msi-welcome.png)

    ### End-User License Agreement

    1. Read the licence.
    2. Tick **I accept the terms in the License Agreement**.
    3. Click **Next**.

    ![The installer: the licence page](images/fu-msi-licence.png)

    ### Destination Folder

    This is the **working directory**. It holds the Windows media, the workers and your packages. You cannot change it later.

    1. Enter a folder on a disk with much free space, for example `D:\AutomatedPackaging`. Do not use only a drive, such as `D:\`.
    2. Click **Next**.

    ![The installer: the folder page](images/fu-msi-folder.png)

    The program itself always goes to `C:\Program Files\Automated Packaging`. See [Select the working directory with care](install.md#select-the-working-directory-with-care).

    ### Improvement data

    Keep **Off**. You can change it later, on **Settings > Improvement data**. Click **Next**.

    ![The installer: the Improvement data page](images/fu-msi-improvement.png)

    ### Ready to install

    Click **Install**. When Windows asks for permission, click **Yes**. The installation takes about a minute.

    ![The installer: the Ready to install page](images/fu-msi-ready.png)

    ### Completed

    Click **Finish**.

    ![The installer: the Completed page](images/fu-msi-finish.png)

=== "CLI"

    In an elevated prompt:

    ```
    msiexec /i AutomatedPackaging-<version>.msi /qn WORKINGDIR=D:\AutomatedPackaging IMPROVEMENTDATA=Off
    ```

**How you know that it worked:** the Start menu has **Automated Packaging**.

**Only for AI agents:** add your account to the group **AppVentiX Packaging Operators**. Then sign out and sign in. Without an AI agent, skip this.

```
net localgroup "AppVentiX Packaging Operators" <your account> /add
```

If the installer stops, see [Install](install.md).

## 3. Start the application

=== "GUI"

    ### Open it

    In the Start menu, click **Automated Packaging**. When Windows asks for permission, click **Yes**.

    A small window shows the start.

    ![The start window](images/fu-start-splash.png)

    ### The Build screen opens first

    The application opens on the **Build** screen. Do nothing yet. The application now checks this host.

    ![The main window on the Build screen, just after the start](images/fu-start-build.png)

    ### Then the window goes to Settings > This host

    After some seconds, the check is ready. A new host is not ready, so the application goes by itself to **Settings > This host**. The tabs **Build**, **Workers** and **OS media** are now grey. This is correct.

    ![Settings, This host: the host is not ready to build](images/fu-start-this-host.png)

    You see many lines that fail. Part 4 repairs most of them. **Service: Problem**, at the bottom, is also normal now.

=== "CLI"

    ```
    AutomatedPackaging.Cli status
    ```

    The command line does not check the host. On a new host, the status is not OK. This is normal.

**How you know that it worked:** **Settings > This host** is open, and **Result** says that this host is not ready to build.

## 4. Prepare the host

The page of part 3, **Settings > This host**, is still open. Host preparation turns on Hyper-V and makes the other changes to Windows. Only its last page changes something.

=== "GUI"

    ### Open host preparation

    Scroll to the end of the card **HOST CHECKS**. Click **Prepare this host…**.

    ![The button Prepare this host, at the end of the card HOST CHECKS](images/fu-start-prepare-button.png)

    ### Page 1: What this will change

    This page lists all that host preparation can change. Read it. Click **Next**.

    ![Host preparation, page 1: What this will change](images/fu-prep-1.png)

    ### Page 2: Working directory

    You selected this folder in the installer. You cannot change it here. Remember the folder `_import\Windows11-25H2`: your ISOs go there in part 6. Click **Next**.

    ![Host preparation, page 2: Working directory](images/fu-prep-2.png)

    ### Page 3: The hypervisor

    ![Host preparation, page 3: The hypervisor](images/fu-prep-3.png)

    You can type in the fields, but this version of the product uses only the defaults. **Leave each field as it is.**

    - **Hypervisor:** where the workers run. The only choice is **Microsoft Hyper-V**. Leave this.
    - **Virtual switch:** the internal network between this host and the workers. Workers always use `PkgRobot-Internal`. Leave this. With a different name, host preparation makes a switch that no worker uses.
    - **Host address:** the address of this host on that network. Workers may connect only to `172.31.7.1`. Leave this.
    - **Host port:** the port that the workers connect to, `8443`. The page does not keep a different value. Leave this.
    - **Managed name prefix:** the page shows `PKG-`, but the product does not use this value. Leave this. The real prefix is `PKGMGR-`. **You can change that one** on **Settings > Advanced**, before you build the first worker.
    - **Worker folder:** where the disks of the workers go. They always go to the folder `Workers` in the working directory. Leave this. For a different disk, select a different working directory when you install.

    Click **Next**. If **Next** is not available, a field is empty or not valid: put the default back.

    ### Page 4: This host

    The product reads this host. The last column says what happens with each line.

    - **Fixed when you apply the changes.** You do nothing.
    - **Needs you: the wizard cannot do this.** Read the line. It says what you do.

    On a new host, continue with the lines **Channel configuration**, **Working directory** and **Media**. The next steps repair them. Lines about Hyper-V and the host address can wait for the restart. Repair other red lines first, for example too little memory. See [What happens to each line](prepare-host.md#what-happens-to-each-line).

    Click **Next**.

    ![Host preparation, page 4: This host](images/fu-prep-4.png)

    ### Page 5: Media

    This page lists the files that you supply. You do that in part 6. Click **Next**.

    ![Host preparation, page 5: Media](images/fu-prep-5.png)

    ### Page 6: Accounts

    This is the account inside a worker. Leave **Account name** and **Generate it** as they are. A worker that you build in the window always gets the account `pkgbuilder` and a generated password. A different choice here changes nothing. Click **Next**.

    ![Host preparation, page 6: Accounts](images/fu-prep-6.png)

    ### Page 7: The authority

    Workers use a private certificate of this host to prove who they are. The next page makes it. There is nothing to select. Click **Next**.

    ![Host preparation, page 7: The authority](images/fu-prep-7.png)

    ### Page 8: Apply

    Click **Apply the changes**. This takes some minutes.

    ![Host preparation, page 8: Apply, before the run](images/fu-prep-8.png)

    ### Restart

    When Hyper-V was off, the page asks for a restart.

    1. Save your other work.
    2. Click **Restart now**.
    3. Click **Yes**.

    ![Host preparation: the changes are in place, and this machine has to restart](images/fu-prep-restart.png)

    ### Apply again

    Sign in to Windows. Host preparation opens by itself on its last page. Click **Apply the changes** again.

    ![Host preparation after the restart: Continuing after the restart](images/fu-prep-continue.png)

    ### Close host preparation

    The page can say "Some things are still in the way". With only **Working directory** and **Media** in the list, this is correct: part 6 supplies them. When the page asks you to sign out, sign out of Windows and sign in again.

    ![Host preparation, the last page after the second run](images/fu-prep-done.png)

    1. Click **Close**.
    2. Close the application too, if it is open.
    3. Start **Automated Packaging** again from the Start menu.

=== "CLI"

    In an elevated prompt:

    ```
    AutomatedPackaging.PrepareHost.exe --apply
    ```

    With exit code 3010, restart the host and run it again. With 3011, sign out and sign in. Before part 6, exit code 1 is normal. See [Prepare the host](prepare-host.md).

**How you know that it worked:** the tabs **Build**, **Workers** and **OS media** are not grey.

![The main window after host preparation: all tabs are available](images/fu-unlocked.png)

**Service: Problem** stays until you have a worker. This is normal.

If a tab is still grey, look at **Settings > This host**. See [Troubleshooting](troubleshooting.md#installation-and-host-preparation).

## 5. Do the initial configuration

Two settings are necessary for the first package. The others can wait: see [Initial configuration](initial-configuration.md).

### Get the packaging tools

1. Click the **Settings** tab.
2. In the list, click **This host**.
3. At the right, under **ON THIS PAGE**, click **Packaging tools**.
4. Click **Get the packaging tools**. The product downloads them from Microsoft.

![Settings, This host: the card PACKAGING TOOLS before the download](images/fu-tools.png)

**How you know that it worked:** the three tools have a green mark.

![The card PACKAGING TOOLS after the download](images/fu-tools-ok.png)

### Make a test certificate

Each package is signed. For this first package, a test certificate is sufficient.

1. In the list, click **Signing**.
2. Click **Generate a test certificate**.

![Settings, Signing](images/fu-signing.png)

**How you know that it worked:** the card shows the new certificate. You need the file after **Public certificate** in part 9.

![The card TEST CERTIFICATE with the result](images/fu-signing-cert.png)

If you have a certificate for production, see [Signing](initial-configuration.md#6-signing).

## 6. Prepare the OS media

### Copy the files

1. Open PowerShell **as administrator**.
2. Copy the two Windows ISOs to `_import\Windows11-25H2` in the working directory.
3. Copy the two files of the MSIX Packaging Tool to `Distro\Tools` in the working directory.

**Copy** the files, do not move them. A moved file can keep its old permissions, and the tabs become grey again. Then click **Prepare this host…** and apply.

### Scan and prepare

=== "GUI"

    1. Click the **OS media** tab.
    2. Click **Look again**.
    3. Select **Windows11-25H2**.
    4. Click **Scan and prepare…**.

    ![The OS media screen: the release is not staged](images/fu-media-waiting.png)

    Each ISO takes some minutes. Do not close the application.

    ![The OS media screen during the preparation](images/fu-media-busy.png)

=== "CLI"

    The command line does not prepare media. Use the window.

**How you know that it worked:** the state of the release is **ready**.

![The OS media screen: the release is ready](images/fu-media-ready.png)

See [Stage media](stage-media.md) when a file is missing.

## 7. Build the first worker

A worker is a virtual machine that makes your packages.

=== "GUI"

    ### Open the window

    Click the **Workers** tab. Click **Build a worker…**.

    ![The Workers screen without workers](images/fu-workers.png)

    ### Fill it in

    1. **Windows release:** keep `Windows11-25H2`.
    2. **Edition:** keep the default.
    3. **Machine name:** type `001` after `PKGMGR-`.
    4. **Address:** leave it empty.
    5. **Windows activation:** click **KMS server** and type the name of your server. Without a KMS server, click **Not activated** and tick the confirmation.
    6. **Prerequisites:** leave **None**.
    7. Click **Build image**.

    ![The Build a worker window, filled in](images/fu-worker-form.png)

    A build takes 30 to 60 minutes. A bar shows the steps. Step 4 shows **Skipped**: this is correct. You can close this window, but do not close the application.

    ### Restart the service

    Look at the bottom of the window after your **first** worker is ready. If the service shows **Problem**, restart it. It reads its workers when it starts.

    1. Open **Services** of Windows.
    2. Right-click **AppVentiX Automated Packaging**. Click **Restart**.

=== "CLI"

    Close the application. Then, in an elevated prompt:

    ```
    AutomatedPackaging.Cli worker build PKGMGR-001 --medium Windows11-25H2 --kms-server kms.example.com
    net stop AutomatedPackaging
    net start AutomatedPackaging
    ```

**How you know that it worked:** the worker shows **Ready** on the **Workers** screen. At the bottom of the window, the service shows **OK**. The worker is off: a job starts it.

If a step fails, see [When a build fails](build-image.md#when-a-build-fails).

## 8. Make the first package

This example uses 7-Zip.

=== "GUI"

    ### Find 7-Zip

    1. Click the **Build** tab.
    2. Click **From WinGet…**.
    3. Type `7zip.7zip` and click **Search**.
    4. Select the package. Then select the `x64` installer of the type `wix`.
    5. Click **Use selected**.

    ![The From WinGet window](images/first-winget.png)

    If you have an MSI, you can click **Select file…** instead.

    ### Check the first column

    The product fills in the fields. If there is a warning under **Name**, remove the version from the name, for example `7-Zip`. Keep the other fields. If the product says that the installer is not signed, decide if you trust it.

    ![Column 1 of the Build screen with the MSI of 7-Zip, after Select file. There is a warning under Name](images/fu-build-installer.png)

    ### Check the second column

    1. **Must run on:** keep **Windows 11 only**.
    2. **Signing:** your test certificate.
    3. Change nothing else.

    ### Build

    1. Look at **BEFORE THE JOB STARTS**. There must be no red mark.
    2. Click **Build**.
    3. Click **Open in Jobs** to follow the job.

=== "CLI"

    ```
    AutomatedPackaging.Cli certificates
    AutomatedPackaging.Cli convert D:\Installers\7z2603-x64.msi --certificate-thumbprint <thumbprint>
    ```

    Exit code 0 means that the package is built. `convert` needs a file: it does not search WinGet.

**How you know that it worked:** the job shows **Built** on the **Jobs** screen. **Open folder** opens the folder with your `.msix` file.

If the job fails, the **Jobs** screen says why and what to try. See [Running a job](troubleshooting.md#running-a-job). All fields of the form are in [Convert an installer](convert.md).

## 9. Install the package on a test machine

Use a different computer with Windows 11.

1. Copy the `.msix` file to it.
2. Copy the `.cer` file of the test certificate to it. Its folder on the host is `C:\ProgramData\AppVentiX\Automated Packaging\certificates`. Use PowerShell as administrator.
3. On the test machine, open PowerShell as administrator. Trust the certificate:

    ```powershell
    Import-Certificate -FilePath .\<thumbprint>.cer -CertStoreLocation Cert:\LocalMachine\TrustedPeople
    ```

4. Open PowerShell as the user. Install the package:

    ```powershell
    Add-AppxPackage .\<package>.msix
    ```

**How you know that it worked:** 7-Zip File Manager is in the Start menu and starts. To remove the package, use **Settings > Apps** of Windows.

With a certificate from a public authority, skip steps 2 and 3. If Windows says that it cannot verify the publisher, see [Troubleshooting](troubleshooting.md).

## 10. Add the first scheduled item

Optional. The Scheduler looks for new versions in WinGet and builds them.

=== "GUI"

    1. On the **Build** screen, select 7-Zip again with **From WinGet…**.
    2. Click **Schedule…**.
    3. Tick the box to accept the licence of the vendor.
    4. Click **Save**.
    5. Click the **Scheduler** tab. The item is in the list.

    ![The Scheduler screen, before you add an item](images/first-scheduler-empty.png)

=== "CLI"

    ```
    AutomatedPackaging.Cli schedule add 7zip.7zip --installer-type msi --signing-profile <id> --accept-terms
    ```

**How you know that it worked:** the item shows its **Next check**. See [Scheduler](scheduler.md).

## Next steps

- [Initial configuration](initial-configuration.md): the other settings.
- [Signing](signing.md): replace the test certificate.
- [Export packages](export.md): copy each package to a share.
- [Convert an installer](convert.md): EXE installers, AppGo and App Attach.
- [Recipes](recipes.md): keep what an application needs.
- [Prerequisites](prerequisites.md): runtimes outside the package.
- [Keep images current](maintain-images.md): update the worker, for example each month.
- [Back up, restore and move](backup-restore.md): make the first backup.
- [AI agents (MCP)](mcp.md): let an AI agent build packages.

When something goes wrong, go to [Troubleshooting](troubleshooting.md). For an `AP-` code, go to [Error codes](error-codes.md).
