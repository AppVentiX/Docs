# Initial configuration

This page goes through the settings of a new host, page by page, in the order of the list. It is part 5 of [First use](first-use.md). Do it after host preparation.

For the first package you need only two pages: [Media](#5-media-the-windows-sdk-tools), for the Windows SDK tools, and [Signing](#6-signing). Look at the others when you have time. [Settings](settings.md) describes each setting in full.

Click the **Settings** tab. It opens on **Status** when no page has a warning mark. The list at the left has the pages in six groups. Click a heading to open its group, then click a page. **Find a setting**, above the list, finds a setting by a word.

!!! note
    You change settings in the window. Where the command line can do a step too, there is a **CLI** tab.

## 1. Status

Look here first when something does not work. The page reads the service, the versions, the certificates and the disk. Each line has a mark: **OK**, **Warning** or **Failed**. A line that needs action shows what you do. The page changes nothing.

The page starts with **Needs attention**: each entry of Settings with a warning mark, with the reason. **Open** goes to that entry. With no mark, it shows "Nothing needs attention: Settings shows no marks."

The buttons at the bottom of the window show the same in short: the working directory, the service, the licence and the version. Each opens its page. The service button shows **OK**, **Starting**, **Problem**, **Different version**, **Not answering**, **Stopped** or **Not installed**.

=== "GUI"

    1. Click **Status**.
    2. Click **Refresh** to read the status again.

    **Start** shows only when the service is stopped. **Copy status** copies the text without private names. On the line **Host checks**, **Open Host preparation** shows the checks.

    Before the first worker, the service shows **OK**, and the line **Workers** shows a warning. The line **Host checks** can show "Prepared, 2 next steps on Host preparation". Both are normal. If the service shows **Problem**, read the text on that page.

=== "CLI"

    ```
    AppEngine.Cli status
    ```

**How you know that it is correct:** the group **Service** shows **OK**.

![Settings, Status: the groups Service, Versions and Connections](images/ic-status.png)

## 2. Licence

Without a licence, AppEngine is the **Free edition**: three active applications, no Scheduler, one worker and one operation at a time. This is sufficient to try AppEngine. See [Editions](editions.md).

With a licence file:

1. Click **Install licence…**.
2. Select the licence file.

**How you know that it is correct:** the page shows the edition of the licence, Basic or Pro, and "Licensed to" with the name of your organization.

<!-- PICTURE each picture of Settings on this page: take again. The explanations are now behind question marks at the right -->
![Settings, Licence](images/ic-licence.png)

## 3. Product updates

Keep the tick. The host service asks AppventiX if there is a new version, when it starts and then every 24 hours. The server sees the IP address of this host and the AppEngine version, and nothing else. AppEngine does not download or install an update: it only tells you. See [Product updates](troubleshooting.md#product-updates).

To send nothing, untick **Check for product updates**. Keep **Also show pre-releases** off, unless you want to test a version before its release.

![Settings, Product updates](images/ic-updates.png)

## 4. Folders

Look only. You cannot change the folders here. **Finished packages** is where you find your packages. The working directory is the folder that you selected in the installer. **Settings and database** contains the settings, the certificates and the stored passwords.

**HOUSEKEEPING** removes old files of jobs after 14 and 30 days. It does not remove finished packages. Keep it. **Save housekeeping** saves a change. Look at the free disk space on the page **Status**.

![Settings, Folders](images/ic-folders.png)

## 5. Media: the Windows SDK tools

**Needed for the first package.** A worker makes the package, but this host checks, corrects and signs it. For that, it uses three tools of Microsoft: `makeappx`, `signtool` and `makecat`. AppEngine does not contain them, so you get them here one time.

A host with the Windows SDK finds the tools there. Jobs run with that copy too. On a host without internet, install the Windows SDK: see [The packaging tools of the host](signing.md#the-packaging-tools-of-the-host). You do not need the row **Package Support Framework (PSF)** now.

1. In the list, click **Media**.
2. On the row **Windows SDK tools (MakeAppx, SignTool, MakeCat)**, click **Download**. AppEngine checks the signature of each tool.

**How you know that it is correct:** the row has a green mark and shows "Ready. Each file is signed by Microsoft."

![Settings, Media: the card SOFTWARE](images/media-software.png)

## 6. Signing

**Needed for the first package.** Each package is signed with a certificate. To Windows, a package with a different publisher is a different application. So choose the certificate that you will keep before you give packages to users. A test certificate is free and made here. It is also a valid choice for packages that go to your users, when their machines trust it. An MSIX package installs only where the certificate is in Trusted People. The AppventiX Agent installs the certificates that are in the `Certificates` folder of the Content Store. An AppGo package does not need a certificate. [Signing](signing.md) has the details.

=== "GUI"

    Do one of these three.

    **A test certificate, for the first package**

    1. Click **Generate a test certificate**.
    2. Read the result. It names the file that each test machine must trust.
    3. Optional: click **Trust it on this machine…** to install packages on this host.

    **A certificate that you have**

    1. Import it with its private key into the **computer** store, `LocalMachine\My`.
    2. Find it in the list **SIGNING CERTIFICATES**. Click **Test** on its row.
    3. If it is under **IN YOUR OWN CERTIFICATE STORE**, click **Move to this computer**. The service cannot read your own store.

    With a certificate of a public authority, the target machines need nothing. With your own authority, they must trust your root. For a hardware token, see [A certificate on a hardware token](signing.md#a-certificate-on-a-hardware-token).

    **Azure Artifact Signing**

    1. Click **Add a profile**, or **Fill from Azure…**.
    2. Save the profile. Click **Test** on its row.

    See [Azure Artifact Signing](signing.md#azure-artifact-signing).

=== "CLI"

    ```
    AppEngine.Cli certificates
    ```

    The command line shows the certificates. It does not make or remove them.

**How you know that it is correct:** the certificate or the profile is in its list. After **Test**, the page shows "… signed a test file in … s."

![Settings, Signing](images/fu-signing.png)

## 7. AI agents

Skip this page when you do not use an AI agent. An AI agent, such as Claude, can use this host for you through MCP: it can read your jobs, build packages and build workers. On this page you decide what it may do. The safe choices are already selected.

An agent uses the account that starts it. That account must be a member of the local group **AppventiX AppEngine Operators**. Add only accounts that you trust, because the service that runs their jobs is an administrator. If you ticked the box in the installer, your account is in the list already.

1. Look at **Members of AppventiX AppEngine Operators**. If your account is not there, type it in **Name or SID** and click **Add**. Sign out of Windows and sign in again.
2. Click **Copy client setting**. Paste it into the settings of your AI agent.
3. Keep **Off** under **Signing** until you know the agent. Its jobs then use a test certificate. Then no package of an agent has your own signature.
4. Keep the two ticks under **Workers** off. Then an agent cannot remove a worker or give a job internet.

**How you know that it is correct:** the page shows "Your account is in AppventiX AppEngine Operators."

![Settings, AI agents (MCP)](images/ic-agents.png)

## 8. Appearance

Select **Follow Windows**, **Light** or **Dark**. The change is immediate, and only for you. The page also lists the keyboard shortcuts.

![Settings, Appearance](images/ic-appearance.png)

## 9. Export

Optional. A package is always in the folder of the finished packages on this host. Export also copies it to one or more **export locations** that AppventiX uses: a share, a folder, or a container in Azure Blob. The service writes the copy, not you. So the computer account of this host needs write access to the share. See [Export packages](export.md).

1. Go to **Settings > Export**, and click **Add…**.
2. In the wizard, select **SMB share** and enter the path, for example `\\server\share\packages`.
3. Give the computer account of this host write access to it. A share that does not know this account, for example a NAS in a workgroup, needs saved credentials. See [Credentials of the share](export.md#credentials-of-the-share).
4. Click **Test**, then **Next**. Give the location a name, tick **Default** if jobs that select no location must export there, and click **Save**.

**How you know that it is correct:** the test shows that it wrote, read and removed a file at the path.

<!-- PICTURE ic-export.png: Settings, Export: the list with one location that is a default (replaces the old picture of the Content Store box) -->

## 10. Exclusions, Recipes, Diagnostics and Record steps

You do not need these four pages now.

- **Exclusions:** what a capture must not put in a package. AppEngine has a good set. See [Exclusions](settings.md#exclusions).
- **Recipes:** what one application needs, kept for the next time. See [Recipes](recipes.md).
- **Diagnostics:** makes a file for AppventiX when you need help. See [The support information](troubleshooting.md#the-support-information).
- **Record steps:** off. Writes what you do in the window to a file. See [Record steps](settings.md#record-steps).

## 11. Improvement data

The host can keep records that help AppventiX to make AppEngine better. **Off** keeps nothing. **Minimal** keeps how each job and each worker build ended, with no application names. **All** also keeps the name and the version of each application that is not internal. The records stay on this host: AppEngine does not send them. **Show** opens them.

Keep the level that you selected at installation. A policy of your organization can limit it. [Improvement data](settings.md#improvement-data) lists each item.

=== "GUI"

    1. Select the **Level**: **Off**, **Minimal** or **All**.

    ![Settings, Improvement data](images/ic-improvement.png)

=== "CLI"

    ```
    AppEngine.Cli improvement set Minimal
    ```

## 12. Jobs and Workers

Change nothing for the first package.

On **Settings > Jobs**:

- **CONVERSION ENGINE:** the built-in engine. You can select Microsoft's MSIX Packaging Tool here, or for one job in **Advanced…** on the Build screen. The packaging tool is necessary also with the built-in engine: each worker build installs it.
- **APPGO FILES:** 4 gigabytes and 100 files. Only for AppGo packages of large applications. **User settings** and **User files** are off.

On **Settings > Workers**:

- **MANAGED NAME PREFIX:** the names of the workers start with `PKGMGR-`. Change it only when other virtual machines on this host use that name, and before you build the first worker.
- **WORKER INTERNET:** off. See [Internet for a worker](worker-internet.md) when an installer must download something.

On **Settings > Export**, the card **Time limit for an export**: a job gives up on its export after 30 minutes without progress.

![Settings, Jobs](images/ic-jobs.png)

## 13. Configuration

Make a backup after you build the first worker, and then regularly. It contains the job history, the settings, the recipes and the prerequisites library. With it, you can bring a new host to the same state. It contains no passwords, no certificates and no workers: keep a copy of your signing certificate yourself. See [Back up, restore and move](backup-restore.md).

You do not need the cards **CONFIGURATION BUNDLE** and **NAMES OF SCHEDULED APPLICATIONS** now. In a name of a scheduled application, `_` takes the place of a character that a name cannot have.

=== "GUI"

    1. On the card **BACKUP**, click **Back up now…**.
    2. Select a folder on a different disk.

    **How you know that it is correct:** the card shows the new folder, its number of files and its size.

    **Restore…** opens host preparation on its restore page, and closes the application.

    ![Settings, Configuration](images/ic-configuration.png)

=== "CLI"

    ```
    AppEngine.Cli backup E:\Backups\first-backup
    ```

## The Windows media

A worker needs the Windows ISO and the Features on Demand ISO of one release, and the MSIX Packaging Tool. You can give them on page 3 of host preparation, **Media**, or later on **Settings > Media**. In short, on the **Media** page of host preparation:

1. Tick **MSIX Packaging Tool**. Apply gets the package and the licence file from Microsoft. On a host with no internet, click **Add files…**, and select the two files.
2. Tick **Windows ADK Deployment Tools** if the row has a tick. Apply needs them to prepare the ISOs.
3. Click **Add ISO files…**, and select the two ISOs of the release. The page reads them and shows the release as **complete**.
4. Click **Next** up to page 8, and click **Apply the changes**. Apply copies the ISOs into the folder of their release, and prepares them.

[First use](first-use.md#page-3-media) shows each click.

**How you know that it is correct:** the state of the release on **Settings > Media** is **ready**.

Next: [First use, part 6](first-use.md#6-prepare-the-windows-media).
