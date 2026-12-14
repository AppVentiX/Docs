# Import from a store or catalog

The import wizard brings packages and installers into a content store from one place. It covers the Microsoft Store, the AppventiX Store and the application catalogs winget, Evergreen and Chocolatey.

![Import from a store or catalog](import-wizard-01.png)

## Open the wizard

1. In the Management Console, open the **App Delivery** tab.
2. In the **Import** group, click **Import from Store**.

The tooltip of the button reads: Download and import packages from the Microsoft Store (MSIX) or the AppventiX Store (MSIX, App-V, AppGo), or installers from the application catalogs (MSI / EXE for Local Installed Apps).

To import a package file from your own computer instead, use **Import from File** in the same group.

## Choose a content store

The wizard first asks where to put what you import.

| Setting | Description |
|---|---|
| **Content store** | The content store that gets what you import. Every package or installer is put in a folder of its own. |

Select a card, then click **Next >**. Use **< Back** to return to the cards. While an import runs, **Close** changes to **Cancel**.

The wizard has three cards.

| Card | Contains | Use it to |
|---|---|---|
| **Microsoft Store** | MSIX packages | Search the Microsoft Store and import an app as an MSIX package, together with the dependency packages it needs. Also check for newer versions of Store packages you imported before, and import the latest Microsoft Teams package. |
| **AppventiX Store** | MSIX packages, App-V packages, AppGo packages | Import packages made by AppventiX: our own tools, such as PrintMate, and example packages to test your deployment with. |
| **Application catalogs** | MSI and EXE installers (Local Installed Apps) | Search the public catalogs winget, Evergreen and Chocolatey for an application and import its installer. Also see which imported installers have a newer version in their catalog. |

An installer is not a package: the agent installs it on the machine itself. See [Local Installed Apps](../local-installed-apps/index.md).

The wizard can show a note under the cards when a feature is not switched on yet:

- Catalogs: "Not available yet: Local Installed Apps is not enabled for any machine group." Enable local installed application management for a machine group first.
- Microsoft Store: "The MSIX feature is not enabled for any machine group yet." You can still import, but a package can only be deployed to a machine group that has the feature enabled (**Enable MSIX management**). See [MSIX](../msix/index.md).

## Microsoft Store

Choose the **Microsoft Store** card to import MSIX packages. The dependency packages the app needs are placed in a **Dependencies** folder next to the package and are deployed automatically. Dependency packages the Microsoft Store offers but the imported package does not use are not downloaded. The wizard lists them afterwards.

### Search and import an app

1. In **App name:**, type the name of an app and click **Search**.
2. Click **Select** on the app you want. The list shows **Name**, **Publisher**, **Description** and **ID**.
3. If you already know the product ID, type it in **or Microsoft Store product ID:** and click **Search on product ID**. The product ID is the last part of the address of the app on apps.microsoft.com, for example 9NTXR16HNW1T.
4. The packages of the app are listed as **Package**, **Dependency** or **Bundle**. Once they are shown, the button changes to **Refresh packages**.
5. Click **Import selected packages**. To look for another app, click **Start New Search**.

### Download options

Before the download starts, the **Microsoft Store Download Options** window asks you to select the method to download the Microsoft Store package.

| Setting | Description |
|---|---|
| **Direct** | Supports downloading all Microsoft Store packages. The download links are retrieved directly from the store. |
| **WinGet** | Does not support downloading all packages from the Microsoft Store. A store authentication popup can also be shown to retrieve the download link for the package. If it doesn't succeed, try the direct method. |

With both methods, the packages are downloaded directly from Microsoft.

A **Confirm Download** question follows once the download URL is retrieved: do you want to continue from Microsoft?

If the **WinGet** download cannot be completed, the wizard shows the winget output and error and tells you that you can try the other download option.

### Re-sign the package

After the download, the wizard asks whether to re-sign the imported package or packages with your company certificate. Re-signing allows the package to be deployed as your own Enterprise application. Store and application vendor license requirements may apply.

### What you see afterward

- If the destination folder already exists on the content store, no import is performed.
- If the selected package already exists on the content store, there is no newer version to import.
- When the import succeeds, the content inventory is refreshed when you close the wizard and then shows the imported MSIX packages. Dependency packages are not shown in the content inventory.
- If the wizard cannot access the content store with the configured account, check the account credentials on the configuration store tab of the settings window.

### Check updates for imported packages

Click **Check updates for imported packages** to check whether there are newer versions of the Store packages you imported before to the selected content store.

When a newer version exists, an **Update Available** question shows the existing version and the latest version and asks whether to download the latest version. When nothing is newer, the wizard says that all Microsoft Store packages on the content store are up to date.

The automatic update check only works for Microsoft Store packages imported from AppventiX version 4.2 and above. If no such packages are found on the content store, the wizard tells you so.

### Import the latest Teams package

Click **Import latest Teams package** to import the latest Microsoft Teams package to the selected content store, with the package option that installs the Office meeting add-in.

When the import succeeds, an after stage action is configured. It installs the Office Meetings Addin (the MSI included in the package) on the machine and disables Teams auto updating. The package option shows up in the content inventory when you close the wizard.

### Windows App SDK runtime advice

If the imported package needs a Windows App SDK runtime, the wizard opens the **Windows App SDK runtime** window with the title "Install the Windows App SDK runtime in the image". It explains the reason: with profile containers (FSLogix), MSIX packages are de-registered at logoff. Windows then also removes the runtime for the user and can damage it when the profile is unloaded during that removal. Install the runtime for all users in the image to prevent this. AppventiX still deploys the dependency in the **Dependencies** folder of the package.

The window shows the silent installation command, `--quiet`, to run elevated, for example while building the image. It also lists the machine groups with profile containers. Click **Copy** to copy this information, including the download links, to the clipboard.

## AppventiX Store

Choose the **AppventiX Store** card to import packages made by AppventiX. The AppventiX Store is not a catalog of applications. Your own applications are easy to capture yourself with **Create Package** in App Delivery (MSIX, App-V or AppGo). See [Application overview](../application-overview/index.md).

1. Under **Show:**, select the formats you want: **MSIX**, **App-V** and **AppGo**. All three are selected by default. Each check box shows how many packages of that format the store has.
2. Tick the packages you want. The list shows **Format**, **Name**, **Version**, **Description** and **On the content store**.
3. Click **Import selected packages**.

Click **Refresh** to read the package list of the AppventiX Store again.

Each imported package is in a folder of its own on the content store and is listed in App Delivery after you close the wizard. If a format needs a feature that is not enabled for any machine group, the wizard says so. You can import, but such a package can only be deployed to a machine group that has the feature enabled (**Machine Group Configuration** > **Configure Agent for selected Machine Group** > **General settings**).

## Application catalogs

Choose the **Application catalogs** card to copy an installer (MSI or EXE) from a public catalog to the content store. The Management Console downloads the installer to this computer, checks it against the checksum of the catalog and reads it. Nothing is installed or started on this computer. Afterward the installer is in App Delivery, where **Install** creates the installation task.

The page has two tabs: **Search the catalogs** and **Imported applications**.

### Search the catalogs

1. In **Application name:**, type at least two characters of the application name.
2. Select the catalogs to search. All three are selected by default.
3. Click **Search**.
4. Select an application in the results to see its installers. The list shows **Catalog**, **Application**, **Publisher**, **Latest version**, **Package id**, **On the content store** and **Description**.
5. If the application has more than one installer, select one in **Installer:**.
6. Click **Import**.

| Catalog | Description |
|---|---|
| **winget** | The Windows Package Manager community repository (Microsoft). Gives the download address, a SHA-256 checksum and the silent switches. |
| **Evergreen** | Evergreen (stealthpuppy.com): the current installers straight from the vendor. Often without a checksum. The silent switches are read from the installer. |
| **Chocolatey** | The Chocolatey community repository. A Chocolatey package is an installation script. The Management Console never runs it, it only reads the download address, checksum and silent arguments from it. That does not work for every package. |

For a Chocolatey package, click **Read the package** first. This downloads the package to this computer and looks up its installer in it (download address, checksum, silent arguments). Nothing in the package is run. If no installer can be read, the package script works out the download address while it runs, or the package only installs other packages. Try another catalog.

If a catalog has no MSI or EXE installer for 64-bit Windows (only a Store package, a portable version or another platform), the wizard tells you to try another catalog.

### Silent switches

For the selected installer, the wizard shows how it will be installed:

- A Windows Installer file is installed with `/qn /norestart`, plus any extra arguments that come from the catalog.
- Otherwise it shows the silent arguments of the catalog.
- When the catalog names no silent arguments, they are read from the installer itself, when that is a known installer type.
- An installer that installs per user gets a warning: the agents install as SYSTEM, so use it only when the vendor documents a machine-wide installation with it.

### Checksum

Before anything is copied to the content store, the download is compared with the SHA-256 checksum of the catalog. If the catalog has no checksum for the file, the download cannot be compared with anything, and the wizard tells you to import it only when you trust the address shown.

When the import is done, the message states whether the download matched the checksum of the catalog or not. The installer is listed in App Delivery after you close the wizard. Click **Install** there to create its installation task. The installation arguments and the detection rule are filled in and can be checked there.

### Imported applications

The **Imported applications** tab compares the installers on the content stores that were imported from a catalog with the latest version the catalog has.

| Column | Description |
|---|---|
| **Application** | The name of the application. |
| **Imported version** | The version on the content store. |
| **Catalog** | The catalog it was imported from. |
| **Package id** | The package ID in that catalog. |
| **Catalog version** | The latest version in the catalog. |
| **Status** | For example "Not in the catalog anymore" or "Older version ({highest} is imported too)". |
| **Installer** | The installer path. |

1. Click **Check again** to check the catalogs for newer versions.
2. The hint above the list says how many applications have a newer version. Select one.
3. Click **Get the new version...**. The application opens on the search tab with the installers of its latest version, ready to import.

The version that is on the content store stays. Its installation tasks are not changed. The new version is imported next to it.
