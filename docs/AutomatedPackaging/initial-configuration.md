# Initial configuration

This page goes through the settings of a new host, in the order that matters. It is part 5 of [First use](first-use.md). Do it after host preparation, and before the first package. [Settings](settings.md) describes each setting in full.

## What to set

Open the **Settings** tab (Ctrl+7). The list at the left has the pages. **Find a setting**, above the list, finds a setting by a word. The last column gives the position of the page in the list.

| Order | Page of Settings | For the first package | Default | In the list |
|---|---|---|---|---|
| 1 | [**Status**](#1-status) | Look at it | - | 1 |
| 2 | [**Licence**](#2-licence) | Optional. The starter allowance is sufficient | Starter: one image and five packages | 2 |
| 3 | [**This host**](#3-this-host-the-packaging-tools) | **Needed**: the packaging tools | Not there | 5 |
| 4 | [**Signing**](#4-signing) | **Needed**: one certificate or Azure profile | None | 6 |
| 5 | [**Folders**](#5-folders) | Look at it | 14 and 30 days | 4 |
| 6 | [**Export**](#6-export) | Optional | No location: nothing is exported | 9 |
| 7 | [**AI agents (MCP)**](#7-ai-agents) | Optional | Agents sign with a test certificate, and cannot remove workers | 7 |
| 8 | [**Product updates**](#8-product-updates) | Your choice | On in a release. A check build cannot check | 3 |
| 9 | [**Improvement data**](#9-improvement-data) | Your choice | **Off**, or what you selected at installation | 14 |
| 10 | [**Appearance**](#10-appearance) | Optional | **Follow Windows** | 8 |
| 11 | [**Advanced**](#11-advanced) | Change nothing | See below | 15 |
| 12 | [**Configuration**](#12-configuration) | **Recommended**: a backup, after the first worker | No backup | 16 |

You do not need **Exclusions**, **Recipes**, **Diagnostics** and **Record steps** now.

At the right, **ON THIS PAGE** goes to a card of a page with more than one card. **LAST ACTION** shows the result of your last action on it, for example after **Save**.

!!! note "GUI and CLI"
    You change settings in the window. The command line uses them. Where the command line can do a step too, this page has a **CLI** tab.

## 1. Status

Look here first when something does not work.

=== "GUI"

    Click the service button in the status bar, or go to **Settings > Status**. The page has the groups **Service**, **Versions**, **Connections**, **Environment**, **Work**, **Licence and certificates** and **Recent problems**.

    - A line that the product judges has a mark and a word: **OK**, **Warning** or **Failed**. A line that needs action has the action under it.
    - **Start** shows only when the service is stopped. **Refresh** reads the status again. **Copy status** copies the text without private names.
    - On the line **Host checks**, **Open This host** shows the checks.

    On a new host it is correct that **Work** says that no worker is free: "Build a worker on the Workers screen."

    The four buttons of the status bar stay in view on all screens. Point to one to see its full text.

    | Button | What it shows | What it opens |
    |---|---|---|
    | Working directory | The folder | **Folders** |
    | Service | **OK**, **Starting**, **Problem**, **Different version**, **Not answering**, **Stopped** or **Not installed** | **Status** |
    | Licence | **Starter**, **Licensed**, or what needs attention | **Licence** |
    | Version | The version of the window | **Product updates** |

=== "CLI"

    ```
    AutomatedPackaging.Cli status
    ```

**How you know that it is correct:** the group **Service** shows **OK**, and **Window** and **Service** in **Versions** have the same version.

## 2. Licence

Without a licence, the product runs on the **starter allowance**: one image and five packages, counted for good. An update or rebuild of your image is not a new image. See [Licence](index.md#licence).

1. Go to **Settings > Licence**.
2. Click **Install licence…** and select the licence file.

**How you know that it is correct:** the page says **Starter**, or "Licensed to …". The licence button in the status bar then shows **Starter** or **Licensed**.

## 3. This host: the packaging tools

The host makes and signs packages with tools of the Windows SDK. The product does not ship them. Without them, a job cannot end.

1. Go to **Settings > This host**, card **PACKAGING TOOLS**.
2. Click **Get the packaging tools**. The product downloads them from Microsoft and checks each signature. Nothing is downloaded before you click.

**How you know that it is correct:** the card says "All … tools are the acquired copy, signed by Microsoft." A host with the Windows SDK shows "from an installed Windows SDK". Jobs run with that copy too.

On a host without internet, install the Windows SDK. See [The packaging tools of the host](signing.md#the-packaging-tools-of-the-host).

The card **PACKAGE SUPPORT FRAMEWORK** is optional. Most applications do not need it.

## 4. Signing

Every package is signed. The certificate decides the publisher of the package. To Windows, a package with a different publisher is a different application. So select the certificate for production before you give packages to users.

| You have | What to use | Effect on the target machines |
|---|---|---|
| A code signing certificate from a public authority | Import it with its private key into the **computer** store, `LocalMachine\My` | None |
| A certificate of your own authority | The same | They must trust your root |
| Azure Artifact Signing | A profile on the card **AZURE ARTIFACT SIGNING** | None with Public Trust |
| Nothing yet | **Generate a test certificate** | Each machine must trust the certificate first |

Go to **Settings > Signing**.

**A certificate that you have.** It must be in the list **SIGNING CERTIFICATES**. Click **Test** on its row. The product signs a scratch file, and shows the subject and the publisher. If the certificate is under **IN YOUR OWN CERTIFICATE STORE**, click **Move to this computer**. The service signs the packages, and it cannot read your own store.

**A test certificate, for the first package.**

1. On the card **TEST CERTIFICATE**, keep the **Test certificate subject** or change it.
2. Click **Generate a test certificate**.
3. Read the result. It gives the thumbprint, the public certificate (`.cer`) and the command for each target machine.
4. Optional: click **Trust it on this machine…** to install packages on the host itself.

![Settings, Signing: the card TEST CERTIFICATE](images/config-test-certificate.png)

**Azure Artifact Signing.** Click **Add a profile**, or **Fill from Azure…** to fill the form from your Azure account. Save the profile, then click **Test** on its row. See [Azure Artifact Signing](signing.md#azure-artifact-signing).

=== "GUI"

    **How you know that it is correct:** the certificate or the profile is in its list. After **Test**, the page says "… signed a test file in … s."

=== "CLI"

    ```
    AutomatedPackaging.Cli certificates
    ```

    The list has the certificate or the profile. The command line does not make or remove certificates.

For a certificate on a hardware token, see [A certificate on a hardware token](signing.md#a-certificate-on-a-hardware-token).

## 5. Folders

**Settings > Folders** shows the folders. You cannot change them here.

| Folder | What it holds |
|---|---|
| **Finished packages** | The packages that you use |
| **Working directory** | Jobs, logs, media, prerequisites and worker disks. You selected it at installation |
| **Settings and database** | The data folder: settings, database, certificates and stored passwords |

The card **HOUSEKEEPING** removes old files of jobs. The defaults are good for most hosts: a failed job keeps its build folders for **14** days, and a job keeps its logs for **30** days. **Save housekeeping** saves a change. Housekeeping does not remove finished packages. Keep free disk space in view on **Settings > Status**.

## 6. Export

Use export when each package must go to a share, for example for AppVentiX Central View. Without an **Export location**, the packages stay in the finished packages folder.

1. Go to **Settings > Export** and enter the **Export location**, for example `\\server\share\packages`.
2. Give the computer account of the host write access to it. The service writes the copy, not you.
3. Tick **Export every successful package, unless a job's Advanced setting says otherwise**, if you want that.
4. Click **Save export**. It also checks the location.

![Settings, Export: the export location, Every package and Output folder](images/settings-export.png)

**How you know that it is correct:** the page says "This host can write to …". See [Export packages](export.md).

## 7. AI agents

Skip this page when you do not use an AI agent. An agent needs three things: your account in the local group **AppVentiX Packaging Operators**, the setting in your MCP client, and your choice of what it may do.

1. Add your account to the group, sign out and sign in. See [Set it up](mcp.md#set-it-up).
2. Go to **Settings > AI agents (MCP)**. The card **CONNECT AN AI AGENT** must say "Your account is in AppVentiX Packaging Operators."
3. Click **Copy client setting**, and paste it into the settings of your MCP client.
4. On the card **WHAT AN AGENT MAY DO**, keep **Off: agents use a test certificate** until you know the agent. **Agents can remove workers and forget images** and **Agents can give a job internet hosts** are off. Click **Save** after a change.

## 8. Product updates

**Check for product updates** is on by default. The application then sends one request to AppVentiX at each start. The server sees the IP address of the host and the product version, and nothing else. The application does not download or install an update. Untick the box to send nothing. In a check build the box is not available, and the card says why.

## 9. Improvement data

The host can keep records of how jobs and worker builds ended: **Off**, **Minimal** or **All**. The default is **Off**. You also answered this question at installation. The records stay on the host. The product does not send them. You can look at them with **Show**.

=== "GUI"

    Go to **Settings > Improvement data** and select the **Level**. A policy of your organization can limit it.

=== "CLI"

    ```
    AutomatedPackaging.Cli improvement set Minimal
    ```

[Improvement data](settings.md#improvement-data) lists what each level collects, and what is never collected.

## 10. Appearance

**Follow Windows**, **Light** or **Dark**. The change is immediate, and only for your account. The page also lists the keyboard shortcuts.

## 11. Advanced

Change nothing for the first package.

| Card | Default | Change it when |
|---|---|---|
| **MANAGED NAME PREFIX** | `PKGMGR-` | Other virtual machines on this host already have names with this prefix. Change it **before** you build the first worker |
| **CONVERSION ENGINE** | **Built-in engine (experimental)** on a new installation | You want Microsoft's MSIX Packaging Tool for each job. You can also select it for one job, in **Advanced…** on the Build screen |
| **WORKER INTERNET** | Off | An installer must download something, or you want Windows updates in an update of a worker. See [Internet for a worker](worker-internet.md) |
| **APPGO FILES** | 4 gigabytes, 100 files | You make AppGo packages of large applications |

## 12. Configuration

Make a backup after you build the first worker, and then regularly. A backup holds the job history and the settings. It holds no passwords and no certificates. Keep a copy of your signing certificate yourself.

=== "GUI"

    1. Go to **Settings > Configuration**, card **BACKUP**.
    2. Click **Back up now…** and select a folder on a different disk.

    **Restore…** opens host preparation on its restore page, and closes the application.

=== "CLI"

    ```
    AutomatedPackaging.Cli backup E:\Backups\first-backup
    ```

**How you know that it is correct:** the card names the new folder, its number of files and its size. See [Back up, restore and move](backup-restore.md).

The card **CONFIGURATION BUNDLE** is for a different purpose: it carries settings to another host. You do not need it now.

The card **NAMES OF SCHEDULED APPLICATIONS** is also on this page. `_` takes the place of a character that a name cannot hold. Keep it for the first scheduled item.

Next: go back to [First use, part 6: Prepare the OS media](first-use.md#6-prepare-the-os-media).
