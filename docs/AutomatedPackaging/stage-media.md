# Stage media

A worker is built from media that you supply. You put the files in folders of the working directory. The product then prepares the Windows ISOs. You do that on the last page of host preparation, **Windows media**, or on the **OS media** tab of the application. The command line has no command for it.

## 1. The packaging tool

Each worker build installs the MSIX Packaging Tool, also when the built-in engine is the default. Without it, no worker can be built. You need **two files** from Microsoft: the tool bundle **and** its licence file. Download them on a computer with internet access.

1. Open Microsoft's page [Using the MSIX Packaging Tool in a disconnected environment](https://learn.microsoft.com/windows/msix/packaging-tool/disconnected-environment).
2. Under **Get the MSIX Packaging Tool**, click **Download 1.2024.405.0 MSIX Packaging Tool**. You get the bundle, for example `MSIXPackagingtoolv1.2024.405.0.msixbundle`.
3. Below it, click **Offline copy of the license**. You get the licence, for example `MSIXPackagingtoolv1.2024.405.0.License.xml`.
4. Put both files in `<workingDir>\Distro\Tools`. One copy serves all releases.

The two links go directly to `download.microsoft.com`. No sign-in is necessary. The version in the link text changes when Microsoft publishes a new release. Use the bundle and the licence of the same version.

!!! warning "The licence file is necessary"
    Microsoft's page offers the licence only "if you encounter issues". Automated Packaging always needs it. Without the licence, the tool installs and then does not run. Activation fails with `0x80072EE7`. This looks like a broken image, not like a missing file. A worker in this state fails with `AP-IM-009`.

The product finds the two files by their extension, not by their name:

- the first `.msix`, `.msixbundle` or `.appxbundle` file in the folder,
- the first `.xml` file in the folder.

So keep one bundle and one `.xml` file in `<workingDir>\Distro\Tools`, and no other `.xml` file. Use lowercase extensions: the product does not find `.MSIX` or `.MSIXBUNDLE`.

### Check that the product found the tool

=== "GUI"

    1. Go to **Settings > This host**, and click **Prepare this host…**.
    2. Go to page 4, **This host**. Find the row **Media**.

    While no media and no tool are there, page 4 shows **NEXT STEPS** in place of the row.

    | The row **Media** says | Meaning |
    |---|---|
    | "… discovered, with the capture driver and the packaging tool." | Both files are found |
    | "No packaging tool package. The product ships no Microsoft binaries." | The bundle or the licence is missing. The text does not say which. Look in `<workingDir>\Distro\Tools` for both files |

    The row **Working directory** says "The packaging tool is not staged in …" only when the folder is empty. Page 5, **Media**, also counts only whether the folder has files: "This page does not check which tool files are there."

=== "CLI"

    From an elevated prompt:

    ```
    AutomatedPackaging.PrepareHost.exe --check
    ```

    Find the check `product.media` in the report. It gives the same text as the row **Media** in the window.

If you build an image while a file is missing, the build stops at step 1, **Check this host**.

## 2. The ADK Deployment Tools

The application rebuilds the Windows ISOs with `oscdimg`, from the ADK Deployment Tools.

- **Apply the changes** in host preparation downloads `adksetup.exe` into `<workingDir>\Tools`. It then installs only the Deployment Tools.
- On a host with no internet, put `adksetup.exe` in `<workingDir>\Tools` first. `adksetup.exe` still downloads its payload from Microsoft during the installation.

To install the Deployment Tools manually:

```
adksetup.exe /ceip off /norestart /quiet /features OptionId.DeploymentTools
```

A download by the product keeps the file only when all three are true:

- Its name is `adksetup.exe`.
- It is smaller than 32 MB.
- Windows accepts it as signed by Microsoft.

## 3. The Windows media

For each release, put **both** ISOs in `<workingDir>\_import\<release>`. For example, `_import\Windows11-25H2`:

- the Windows installation ISO,
- the Features on Demand ISO of the same release.

For Windows 11, Microsoft calls the second one Languages and Optional Features. Windows 11 24H2, Windows 11 25H2 and Windows Server 2025 use the same one. You get both with a volume licence: **Microsoft 365 admin center > Billing > Your products > Volume licensing**.

The folder name tells the product the release of the two ISOs. See [Supported Windows releases](requirements.md#supported-windows-releases) for the folder names.

In the window, a right-click on a row of the **OS media** list opens a menu with **Scan and prepare…**, **Open drop folder** and **Copy name**. See [The right-click menu of a list](jobs.md#the-right-click-menu-of-a-list).

## 4. Scan and prepare

The **Windows media** page of host preparation does this too: see [The Windows media page](prepare-host.md#the-windows-media-page). This is the procedure in the application:

1. In the application, click the **OS media** tab (Ctrl+5). While a release is not ready, the **OS media** tab shows a count, for example **2 waiting**. You see the count from all screens. The tab is grey until this host is prepared, as **Build** and **Workers** are.
2. Click **Look again** after you add files or install the ADK. It reads the drop folders again, and checks again for `oscdimg`.
3. Select the release in the list.
4. Click **Scan and prepare…**.

![The OS media screen: five releases ready, and the panel at the right with the selected release](images/os-media.png)

The scan reads each ISO in the drop folder of that release:

| ISO | What the scan does | Result |
|---|---|---|
| Windows installation ISO | Rebuilds it so that it starts with no key press | `Distro\OS\<release>\ISO\<name>-pkgmanaged.iso` |
| Features on Demand ISO | Reduces it to the capture driver | `Distro\OS\<release>\FOD\<release>-CaptureDriver.iso` |

A rebuild takes several minutes for each ISO. A moving bar shows in the panel at the right. A line above the bar shows the ISO, the step and the time. The rest of the window stays available.

- **Stop** stops after the current ISO. The current ISO is completed first.
- The scan writes each ISO with a temporary name, `.iso.partial`. It renames the file only when it is complete. An ISO that was not completed never counts as staged.
- A release with both ISOs staged is not read again.
- Only one preparation runs at a time, in the application or in host preparation.
- An ISO that another program still writes is not prepared.
- When you close the application during a scan, the ISO that was not complete is removed and dismounted. Its folder goes too, if it is empty.

The release is ready when the right panel says "Installation media and capture driver both staged — ready to build a worker". Its badge then shows **ready**. The other badges are **partway** (one of the two ISOs) and **not staged**.

## What the Windows media page shows

This is page 9 of host preparation. It looks again every two seconds, and shows one line for each ISO and each file of the packaging tool.

| The line shows | Meaning | What you do |
|---|---|---|
| **Waits** | The file is not there yet | Copy it into the folder |
| **Copying** | A program still writes the file | Wait |
| "Copied. The product reads it in a moment." or "The product reads what it is." | The product opens the ISO and reads it. The file name does not count | Wait. It can take a minute |
| **Found** (green) | The file is there | Nothing |
| **Missing** (amber) | The other one of the two is there | Copy the one that the line names |
| A red line | Two of a kind, an ISO of another Windows, a file that is not an ISO, or an ISO that the product cannot read | Do what the line says |

The page cannot tell the 24H2 ISO from the 25H2 ISO. It also cannot tell the release of a Features on Demand ISO. So use the folder of the correct release.

## What the OS media screen shows

| What you see | Meaning |
|---|---|
| **1 waiting** on the **OS media** tab | One release in the list is not **ready** yet. You put files in its folder, or prepared only one of its ISOs. An empty release folder does not count |
| The state **not staged** | Nothing is prepared for this release |
| The state **partway** | One of the two ISOs is prepared. The panel names the one that is missing |
| The state **ready** | Both ISOs are prepared |
| "Preparing media needs the ADK Deployment Tools (oscdimg), which are not installed…" | Apply host preparation again: it installs them. Then click **Look again** |

## A moved ISO

Copy files into the working directory, do not move them. A file that you move on the same drive can keep the permissions of its old folder. The check **Working directory access** can then fail, and **Build**, **Workers** and **OS media** are locked until you apply host preparation again.

The product repairs the permissions of such an ISO itself, before it reads it. It refuses an ISO that belongs to a person who is not an administrator of this host, and a link. Delete that one and copy the ISO again, with PowerShell as administrator.

Next: [Build a worker image](build-image.md).
