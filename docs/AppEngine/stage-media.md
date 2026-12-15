# Stage media

A worker is built from media that you supply. The files go in folders of the working directory. Page 3 of host preparation, **Media**, asks for the packaging tool and the ISOs. Apply then downloads and copies them there for you, and prepares the Windows ISOs. Or do it later on **Settings > Media** in the application. For a host with no internet, the offline media kit gets the MSIX Packaging Tool and the other programs at one time: see [Media](settings.md#media).

## 1. The packaging tool

Each worker build installs the MSIX Packaging Tool, also when the built-in engine is the default. Without it, no worker can be built. You need **two files** from Microsoft: the tool bundle **and** its licence file.

**On a host with internet,** tick **MSIX Packaging Tool** on the **Media** page of host preparation. Or click **Download** on its row on **Settings > Media**. AppEngine gets version 1.2024.405.0 and its licence file from Microsoft into `<workingDir>\Distro\Tools\MsixPackagingTool`. It keeps the package only when Microsoft signed it, and the licence file only when AppEngine knows it. If one of the two fails, it keeps neither.

**On a host with no internet,** download the two files on a computer with internet access:

1. Open Microsoft's page [Using the MSIX Packaging Tool in a disconnected environment](https://learn.microsoft.com/windows/msix/packaging-tool/disconnected-environment).
2. Under **Get the MSIX Packaging Tool**, click **Download 1.2024.405.0 MSIX Packaging Tool**. You get the bundle, for example `MSIXPackagingtoolv1.2024.405.0.msixbundle`.
3. Below it, click **Offline copy of the license**. You get the licence, for example `MSIXPackagingtoolv1.2024.405.0.License.xml`.
4. Put both files in `<workingDir>\Distro\Tools\MsixPackagingTool`. One copy is sufficient for all releases. **Add files…** on the **Media** page of host preparation, or on **Settings > Media**, copies them there for you.

The two links go directly to `download.microsoft.com`. No sign-in is necessary. The version in the link text changes when Microsoft publishes a new release. Use the bundle and the licence of the same version.

!!! warning "The licence file is necessary"
    Microsoft's page offers the licence only "if you encounter issues". AppEngine always needs it. Without the licence, the tool installs and then does not run. Activation fails with `0x80072EE7`. This looks like a broken image, not like a missing file. A worker in this state fails with `AP-IM-009`.

AppEngine finds the two files by their extension, not by their name:

- the first `.msix`, `.msixbundle` or `.appxbundle` file in the folder,
- the first `.xml` file in the folder.

So keep one bundle and one `.xml` file in `<workingDir>\Distro\Tools\MsixPackagingTool`, and no other file: **Settings > Media** names another file there as wrong. Use lowercase extensions: AppEngine does not find `.MSIX` or `.MSIXBUNDLE`.

### Check that AppEngine found the tool

=== "GUI"

    1. Go to **Settings > This host**, and click **Prepare this host…**.
    2. Go to page 5, **This host**. Find the row **Media**.

    While no media and no tool are there, page 5 shows **NEXT STEPS** in place of the row. **NEXT STEPS** leaves out what Apply does with the media of page 3.

    | The row **Media** shows | Meaning |
    |---|---|
    | "… discovered, with the capture driver and the packaging tool." | Both files are found |
    | "No packaging tool package. AppEngine includes no Microsoft files." | The bundle or the licence is missing. The text does not show which. Look in `<workingDir>\Distro\Tools\MsixPackagingTool` for both files |

    The row **Working directory** shows "The packaging tool is not staged in …" only when the folder is empty. The row **MSIX Packaging Tool** on **Settings > Media** shows when the package or the licence file is missing.

=== "CLI"

    From an elevated prompt:

    ```
    AppEngine.PrepareHost.exe --check
    ```

    Find the check `product.media` in the report. It gives the same text as the row **Media** in the window.

If you build an image while a file is missing, the build stops at step 1, **Check this host**.

## 2. The ADK Deployment Tools

The application rebuilds the Windows ISOs with `oscdimg`, from the ADK Deployment Tools.

- Tick **Windows ADK Deployment Tools** on the **Media** page of host preparation. **Apply the changes** then downloads `adksetup.exe` into `<workingDir>\Distro\Tools\ADK`, and installs only the Deployment Tools. Without the tick, Apply leaves the ADK alone.
- `AppEngine.PrepareHost.exe --apply` installs them when their check fails.
- On **Settings > Media**, **Download and install** on the row **Windows ADK Deployment Tools** does the same.
- On a host with no internet, put `adksetup.exe` in `<workingDir>\Distro\Tools\ADK` first, and no other file. `adksetup.exe` still downloads its payload from Microsoft during the installation.

To install the Deployment Tools manually:

```
adksetup.exe /ceip off /norestart /quiet /features OptionId.DeploymentTools
```

A download by AppEngine keeps the file only when all three are true:

- Its name is `adksetup.exe`.
- It is smaller than 32 MB.
- Windows accepts it as signed by Microsoft.

## 3. The Windows media

For each release, put **both** ISOs in `<workingDir>\_import\<release>`. For example, `_import\Windows11-25H2`:

- the Windows installation ISO,
- the Features on Demand ISO of the same release.

For Windows 11, Microsoft calls the second one Languages and Optional Features. Windows 11 24H2, Windows 11 25H2 and Windows Server 2025 use the same one. You get both with a volume licence: **Microsoft 365 admin center > Billing > Your products > Volume licensing**.

**Add ISO files…** on the **Media** page of host preparation takes the ISOs of one or more releases. Apply copies them into the folder of their release for you. See [What the Media page shows](#what-the-media-page-shows). On **Settings > Media**, **Add ISO files…** copies them into the folder of the selected release.

The folder name tells AppEngine the release of the two ISOs. See [Supported Windows releases](requirements.md#supported-windows-releases) for the folder names.

In the window, a right-click on a release of **Settings > Media** opens a menu with **Scan and prepare…**, **Open drop folder** and **Copy name**. See [The right-click menu of a list](jobs.md#the-right-click-menu-of-a-list).

## 4. Scan and prepare

Apply in host preparation does this too, for each complete release of its **Media** page: see [The Media page](prepare-host.md#the-media-page). This is the procedure in the application:

1. In the application, open **Settings > Media**, card **Windows releases**. While a release is not ready, the **Media** row of the list shows a count, for example **2 waiting**, and **Notifications** (the bell at the right of the top bar) has an entry with a **Media** button.
2. Click **Look again** after you add files or install the ADK. It reads the drop folders again, and checks again for `oscdimg`.
3. Select the release in the list.
4. Click **Scan and prepare…**.

![Settings, Media: the releases are ready](images/media-releases.png)
<!-- PICTURE media-releases.png: take again. "Every release is ready. Scan and prepare has nothing to do." with a green check (product CH-1705) -->

The scan reads each ISO in the drop folder of that release:

| ISO | What the scan does | Result |
|---|---|---|
| Windows installation ISO | Rebuilds it so that it starts with no key press | `Distro\OS\<release>\ISO\<name>-pkgmanaged.iso` |
| Features on Demand ISO | Reduces it to the capture driver | `Distro\OS\<release>\FOD\<release>-CaptureDriver.iso` |

A rebuild takes several minutes for each ISO. A moving bar shows in the card. A line above the bar shows the ISO, the step and the time. **Look again** and **Scan and prepare…** wait until the preparation ends. The rest of the window stays available.

- **Stop** stops after the current ISO. The current ISO is completed first.
- The scan writes each ISO with a temporary name, `.iso.partial`. It renames the file only when it is complete. An ISO that was not completed never counts as staged.
- A release with both ISOs staged is not read again.
- Only one preparation or copy runs at a time, in the application or in host preparation.
- An ISO that another program still writes is not prepared.
- When you close the application during a scan, the ISO that was not complete is removed and dismounted. Its folder goes too, if it is empty.

The release is ready when its two ISOs show **staged**. Its badge then shows **ready**. The other badges are **partway** (one of the two ISOs) and **not staged**.

## What the Media page shows

This is page 3 of host preparation. It only asks: nothing is copied on it. See [The Media page](prepare-host.md#the-media-page).

- **Add ISO files…** takes the ISO files of one or more releases. The page reads each file at once: it mounts the ISO and reads what it is. The file name does not count.
- A moving bar shows on the release and at the bottom of the window while a file is read. You can click **Next** when that is done.
- The window shows the drives of the account that runs host preparation. If a network drive is not there, type the path of the share as the file name, for example `\\server\share`.
- **Remove** takes a file off the list. The file stays on the disk.
- **Apply the changes**, on page 8, copies the files into `_import\<release>` and prepares each complete release.
- After **Apply the changes**, you cannot change the page. To add media then, use **Settings > Media**, or run host preparation again.

The page sorts the files into releases. A release or a group shows a badge:

| The page shows | Meaning | What you do |
|---|---|---|
| **complete** | The Windows ISO and the Features on Demand ISO of the release are there | Nothing |
| **one ISO missing** | One of the two is there | Add the other one, or add it later on **Settings > Media** |
| **select a release** | A Features on Demand ISO does not tell its release. It is in the group **Features on Demand ISO without a release** | Select the release in **For release**. When exactly one release waits for its Features on Demand ISO, the page selects that one |
| **reading** | The page reads the file now. It is in the group **Not known yet** | Wait. It can take a minute |
| **wrong** | In the group **Cannot be used**: the file is not a Windows ISO or a Features on Demand ISO, or AppEngine cannot use its build. At a release: two Windows ISO files | Do what the line tells you. Remove the file that is wrong |

## What Settings > Media shows

| What you see | Meaning |
|---|---|
| **1 waiting** on the **Media** row of Settings | One release in the list is not **ready** yet. You put files in its folder, or prepared only one of its ISOs. An empty release folder does not count |
| The state **not staged** | Nothing is prepared for this release |
| The state **partway** | One of the two ISOs is prepared. The column of the other one shows **missing** |
| The state **ready** | Both ISOs are prepared |
| "Scan and prepare needs the Windows ADK Deployment Tools. Get them in Software above." | On the row of the ADK, click **Download and install**. Then click **Look again** |
| "Scan and prepare: there is nothing to prepare. Add ISO files first." | There is no release in the list. Click **Add ISO files…** |
| "Every release is ready. Scan and prepare has nothing to do.", with a green check | Each release in the list is **ready**. **Scan and prepare…** is not available, and you do nothing |
| **End of support** with a date | Microsoft stopped the updates of this release. The date is for the Enterprise and Education editions, and Windows 10 can have paid updates. For Windows Server, it is the end of the extended support. You can still build and use such a worker |

The label shows only after the date. Windows 10 22H2 and Windows 11 22H2 show it, with 2025-10-14.

![Settings, Media: Windows 10 22H2 with End of support and its date](images/media-releases.png)

## A moved ISO

**Add ISO files…** always copies. If you put files in the folder yourself, copy them, do not move them. A file that you move on the same drive can keep the permissions of its old folder. The check **Working directory access** can then fail, and **Build** and **Workers** are locked until you apply host preparation again.

AppEngine repairs the permissions of such an ISO itself, before it reads it. An ISO whose permissions an administrator closed keeps them. AppEngine refuses an ISO that belongs to a person who is not an administrator of this host, and a link. Remove that one. Then add the ISO again with **Add ISO files…** on **Settings > Media**.

Next: [Build a worker image](build-image.md).
