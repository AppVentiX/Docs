# Initial configuration

This page goes through the settings of a new host, page by page, in the order of the list. It is part 5 of [First use](first-use.md). Do it after host preparation.

For the first package you need only two pages: [This host](#5-this-host) and [Signing](#6-signing). Look at the others when you have time. [Settings](settings.md) describes each setting in full.

Click the **Settings** tab. Click a page in the list at the left. **Find a setting**, above the list, finds a setting by a word.

!!! note
    You change settings in the window. Where the command line can do a step too, there is a **CLI** tab.

## 1. Status

Look here first when something does not work. Each line has a mark. A line that needs action says what you do.

=== "GUI"

    1. Click **Status**.
    2. Click **Refresh** to read the status again.

    **Start** shows only when the service is stopped. **Copy status** copies the text without private names. On the line **Host checks**, **Open This host** shows the checks.

    Before the first worker, the service shows **Problem**. This is normal. If it still shows **Problem** after the first worker, restart the service in **Services**: see [Build the first worker](first-use.md#7-build-the-first-worker).

=== "CLI"

    ```
    AutomatedPackaging.Cli status
    ```

**How you know that it is correct:** after the first worker, the group **Service** shows **OK**.

The buttons at the bottom of the window show the working directory, the service, the licence and the version. Each opens its page. The service button shows **OK**, **Starting**, **Problem**, **Different version**, **Not answering**, **Stopped** or **Not installed**.

## 2. Licence

Without a licence, you can build one image and five packages. See [Licence](index.md#licence). With a licence file:

1. Click **Install licence…**.
2. Select the licence file.

![Settings, Licence](images/ic-licence.png)

**How you know that it is correct:** the page says **Starter**, or "Licensed to …".

## 3. Product updates

Keep the tick. At each start, the application asks AppVentiX if there is a new version. The server sees the IP address of this host and the product version, and nothing else. The application does not download or install an update.

To send nothing, untick **Check for product updates**. In a check build, the box is not available.

![Settings, Product updates, in a check build](images/ic-updates.png)

## 4. Folders

Look only. You cannot change the folders here. **Finished packages** is where you find your packages. The working directory is the folder of the installer. **Settings and database** holds the settings, the certificates and the stored passwords.

**HOUSEKEEPING** removes old files of jobs after 14 and 30 days. It does not remove finished packages. Keep it. **Save housekeeping** saves a change. Look at the free disk space on the page **Status**.

![Settings, Folders](images/ic-folders.png)

## 5. This host

**Needed for the first package.** The product makes and signs packages with tools of Microsoft. You get them here.

1. At the right, under **ON THIS PAGE**, click **Packaging tools**.
2. Click **Get the packaging tools**. The product checks the signature of each tool.

![Settings, This host: the card PACKAGING TOOLS](images/fu-tools.png)

**How you know that it is correct:** the three tools have a green mark.

A host with the Windows SDK shows "from an installed Windows SDK". Jobs run with that copy too. On a host without internet, install the Windows SDK: see [The packaging tools of the host](signing.md#the-packaging-tools-of-the-host). You do not need the card **PACKAGE SUPPORT FRAMEWORK** now.

## 6. Signing

**Needed for the first package.** Each package is signed with a certificate. To Windows, a package with a different publisher is a different application. So use the certificate for production before you give packages to users.

![Settings, Signing](images/fu-signing.png)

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
    AutomatedPackaging.Cli certificates
    ```

    The command line shows the certificates. It does not make or remove them.

**How you know that it is correct:** the certificate or the profile is in its list. After **Test**, the page says "… signed a test file in … s."

## 7. AI agents

Skip this page when you do not use an AI agent.

1. Add your account to the group **AppVentiX Packaging Operators**. Sign out and sign in. See [Set it up](mcp.md#set-it-up).
2. Click **Copy client setting**. Paste it into the settings of your AI agent.
3. Keep **Off: agents use a test certificate** until you know the agent. Keep the two ticks under **Workers** off.

![Settings, AI agents (MCP)](images/ic-agents.png)

**How you know that it is correct:** the page says "Your account is in AppVentiX Packaging Operators."

## 8. Appearance

Select **Follow Windows**, **Light** or **Dark**. The change is immediate, and only for you. The page also lists the keyboard shortcuts.

![Settings, Appearance](images/ic-appearance.png)

## 9. Export

Optional. Use it when each package must go to a share, for example for AppVentiX Central View.

1. Enter the **Export location**, for example `\\server\share\packages`.
2. Give the computer account of this host write access to it.
3. Tick **Export every successful package…** if you want that.
4. Click **Save export**.

![Settings, Export](images/ic-export.png)

**How you know that it is correct:** the page says "This host can write to …". See [Export packages](export.md).

## 10. Exclusions, Recipes, Diagnostics and Record steps

You do not need these four pages now.

## 11. Improvement data

Keep the level that you selected at installation. The records stay on this host. The product does not send them. **Show** opens them. A policy of your organization can limit the level.

=== "GUI"

    1. Select the **Level**: **Off**, **Minimal** or **All**.

    ![Settings, Improvement data](images/ic-improvement.png)

=== "CLI"

    ```
    AutomatedPackaging.Cli improvement set Minimal
    ```

[Improvement data](settings.md#improvement-data) lists what each level keeps.

## 12. Advanced

Change nothing for the first package.

- **MANAGED NAME PREFIX:** the names of the workers start with `PKGMGR-`. Change it only when other virtual machines on this host use that name, and before you build the first worker.
- **CONVERSION ENGINE:** the built-in engine. You can select Microsoft's MSIX Packaging Tool here, or for one job in **Advanced…** on the Build screen.
- **APPGO FILES:** 4 gigabytes and 100 files. Only for AppGo packages of large applications.
- **WORKER INTERNET:** off. See [Internet for a worker](worker-internet.md) when an installer must download something.

![Settings, Advanced](images/ic-advanced.png)

## 13. Configuration

Make a backup after you build the first worker, and then regularly. It holds the job history and the settings. It holds no passwords and no certificates: keep a copy of your signing certificate yourself.

=== "GUI"

    1. On the card **BACKUP**, click **Back up now…**.
    2. Select a folder on a different disk.

    ![Settings, Configuration](images/ic-configuration.png)

    **Restore…** opens host preparation on its restore page, and closes the application.

=== "CLI"

    ```
    AutomatedPackaging.Cli backup E:\Backups\first-backup
    ```

**How you know that it is correct:** the card names the new folder, its number of files and its size. See [Back up, restore and move](backup-restore.md).

You do not need the cards **CONFIGURATION BUNDLE** and **NAMES OF SCHEDULED APPLICATIONS** now. In a name of a scheduled application, `_` takes the place of a character that a name cannot hold.

Next: [First use, part 6](first-use.md#6-prepare-the-os-media).
