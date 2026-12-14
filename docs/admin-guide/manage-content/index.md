# Manage Content and Publishing Tasks

The Manage Content page allows you to inventory the content store(s) and manage the central configuration. Click on the eye icon next to the content store to inventory the share, or click the **Refresh Content** button in the top ribbon. Here you will find a lot of information about the packages. Do not forget to select the **Show All/Hidden Columns** checkbox to see even more information, like package size.

Double-click on a package (or select the package and click on the **Configure Package** button in the selected item actions ribbon menu) to open the package options.

![Content inventory overview](manage-content-01.png)

The inventory also lists [AppGo](../appgo/index.md) packages and MSI/EXE installers ([Local Installed Apps](../local-installed-apps/index.md)). For an installer, the button next to the item reads **Install** instead of **Publish**.

Here you can find details about the App-V, MSIX or AppGo package and also create a publishing task or configure package options for the selected package. You can also click on the publish and options button next to the package; it will take you directly to the new publishing task or package options window.

![Package options window](manage-content-02.png)

---

## Content Stores

Use the **Content Stores** dropdown to choose which content stores are shown in the view. The view is saved per console and restored when the console starts. All content stores are still refreshed at console start.

- **Show all:** Shows all content stores, except the stores with 'Hide in Inventory' (show those one by one).
- **Hide all:** Hides all content stores from the view. Their content is still refreshed at console start.

Hiding a store in the view does not affect the content cache of the agents.

To update the content cache without opening the console, run the Management Console with `-updatecontentcache`. It scans the content stores of a site and publishes the inventory. The PowerShell command [Invoke-AppVentiXUpdateContentCache](../../powershell-module/commands/Invoke-AppVentiXUpdateContentCache.md) runs it for you.

---

## Creating a Publishing Task

!!! note "MSIX packages that need the Windows App SDK runtime"
    Some MSIX packages, such as the Notepad app, need the Windows App SDK runtime. On machines with profile containers (FSLogix), install the runtime in the image before you publish these packages. See [Install the Windows App SDK runtime for MSIX applications](../../howto/Install-the-Windows-App-SDK-runtime.md).

![Publishing task creation - MSIX and App-V](manage-content-03.png)

![Publishing task options](manage-content-04.png)

When creating a publishing task, you can configure various options to suit your needs. Most options are straightforward:

- **User vs. global publish task:** Select **User publish task** to publish to specific user groups, or **Global publish task** to publish the package for every user who logs on to the computers the task applies to. Global tasks are available for MSIX and AppGo packages. Use the **Add Everyone** button in the user group list to add Everyone, so the task applies to every user.

![User vs Global](manage-content-1.png)

- **Computer AD groups (global tasks):** Select **Only for computers that are a member of these AD groups** to limit a global task to computers that are a member (direct or nested) of at least one of the selected Active Directory groups. The machine group selection still applies: the computer must be in a selected machine group and in one of the AD groups. AD groups can only be selected on a machine that is joined to an Active Directory domain.

![Group](manage-content-5.png)

- **On demand (self-service):** Select **On demand (self-service)** in the **Publishing Task** ribbon tab to offer the package in the self-service window instead of publishing it automatically. The members of the user groups of the task find it there under 'Available to install'. Once a user installs it from the self-service window, the choice is kept in the user profile, so it follows the user to other machines. See [Self-Service](../self-service/index.md).

![On demand](manage-content.png)

- **When the user has another version of this application:** This option of an MSIX or AppGo task sets how a different installed version is handled. **Upgrade only, when the application is closed (default)** makes a newer version active after the user closes the application (at once when it is not open), and a higher version that is already present is kept: the task never replaces it with its own lower version. **Upgrade or downgrade at once, closes the application** always makes the version of this task the active version, at once, and closes the application when it is open. This also replaces a higher version with the lower version of this task, so you can use it to go back to an earlier version (rollback).

![When the user has another version of this application](manage-content-2.png)

- **Unpublish tasks are unnecessary:** Deployment is fully automated. Removing a publishing task will automatically unpublish the package for the user or machine.
- **Missing package actions:** Define actions for cases where the package is missing during task execution. Options include dynamically adding the package or skipping the task altogether.
- **Machine group filter:** Restrict task execution to specific machine groups. By default, tasks apply to all machine groups.

![Machine Gorup](manage-content-3.png)

- **Execution priority:** Control the order in which tasks are executed. Lower values indicate higher priority, useful if certain packages need to be published before others.

![Execution priority](manage-content-4.png)

- **Always publish:** The agent checks for already-published packages and skips redundant tasks. The "Always publish this package even when already published" option overrides this behavior. Use this setting only if necessary, such as when dealing with profile solution issues.

![Always publish](manage-content-7.png)

- **Global publishing for specific user groups:** Some App-V packages (like Adobe Acrobat DC) must be published globally and do not support per-user publishing. The "Publish this package globally for this user group" setting allows the agent to globally publish packages based on user groups when required.

![Global publishing for specific user groups](manage-content-6.png)
---

## Desktop and Seamless Application Scenario

AppventiX supports full desktop and seamless application publishing scenarios. Full desktop does not need any additional configuration; just create and save the publishing task.

For seamless application publishing, check the **Publish as RemoteApp** checkbox. The window will be extended:

![Publish as RemoteApp configuration](manage-content-05.png)

Now you can select the application you want to publish, or configure a PowerShell or cmd script to run. Scripts can run inside or outside the virtual environment.

When you click on the copy button next to the selected application, the command to publish the application is copied to your clipboard. Paste this command in your seamless application delivery solution (RDS, Citrix, VMware, etc.).

![Publish as RemoteApp - extended view](manage-content-06.png)

There is also a direct integration with [Azure Virtual Desktop (AVD)](../azure-virtual-desktop/index.md), which will publish the application directly in AVD and also remove the application when the publishing task is removed.

!!! note
    In full desktop scenarios the "Publish as RemoteApp" checkbox is not needed.

---

## Auto Start Applications

With auto start applications you can select applications from the package that should be auto-started for the user. The selected application(s) will be started automatically when the user logs in.

![Auto start applications](manage-content-07.png)

---

## Configure Package Options

When you click on **Configure Package Options**, you will see the following window:

![Package options window](manage-content-08.png)

- **Drain:** When you enable drain for a package, the agent will remove the package and prevent it from deploying again. Make sure that the enable drain feature is enabled in the agent settings (default). When there are publishing tasks configured for the package, they will be removed automatically.
- **Pre-stage registry (App-V only):** Use this option for very large packages. When enabled, the agent will start the virtual environment of the package one time after it is deployed. This will increase the initial launch time of the application.
- **Cache this application locally before it is attached:** The package is cached on the local disk of the machine and attached from there instead of over the network, also when 'Cache packages locally' is switched off in the agent settings of the machine group. It applies to every version of this application. With pre-cache enabled on the content store the package is cached in advance, otherwise at the first logon of an assigned user.
- **Machine group filter:** Filter on which machine group the configured package options should apply.

---

## After Stage Actions

With after stage actions you can provide commands which are executed after the package has been staged on the machine.

![After stage actions](manage-content-09.png)

For example, when importing Microsoft Teams from the Import from Microsoft Store window, the following after stage action is configured automatically to install the Teams Office Add-in:

```
msiexec.exe /i "C:\Program Files\WindowsApps\MSTeams_24004.1309.2689.2246_x64__8wekyb3d8bbwe\MicrosoftTeamsMeetingAddinInstaller.msi" ALLUSERS=1 /qn /norestart TARGETDIR="C:\Program Files (x86)\Microsoft\TeamsMeetingAddin";REG Add HKLM\SOFTWARE\Microsoft\Teams /v disableAutoUpdate /t REG_DWORD /d 1 /f
```

You can separate multiple commands with the `;` character. Make sure to include quotes where necessary.

![After stage actions example](manage-content-10.png)

---

## Show Publishing Tasks and Package Options

On the inventory content window, you will find two buttons:

![Show publishing tasks and package options buttons](manage-content-11.jpg)

- **Show Publishing Tasks:** See an overview of all publishing tasks. You can filter and sort the tasks, edit the tasks, or delete the tasks.
- **Show Package Options:** See all configured package options.

In the selected items ribbon menu you will find different actions for selected items (depending on what package types are found in the inventory).

![Content page actions ribbon](manage-content-12.png)

For example, you can create App-V connection groups by selecting specific packages or editing existing groups. You can also create MSIX shared containers directly from this page.

From the content page, you also have the option to convert App-V packages to MSIX (**Convert to MSIX**), enabling a smooth migration at your own pace. Managing App-V and MSIX side by side is straightforward and efficient.

!!! note
    You need a code signing certificate to sign MSIX packages. This certificate can be obtained from an internal or external Certificate Authority like Sectigo, or you can create one using the Management Console. When you create a certificate in the Management Console it will automatically be deployed to the machines so packages signed with this certificate are automatically trusted. More information about certificates can be found in the [MSIX Certificate Management](../msix-certificates/index.md) section.
