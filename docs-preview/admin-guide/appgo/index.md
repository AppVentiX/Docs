# AppGo

AppventiX 6 adds a new package format: AppGo. An AppGo package is AppventiX's own container format for distributing and managing applications.

## Initial configuration

The AppventiX Agent 6.x supports this format, but it is disabled by default. Enable it per machine group first.

To enable support for AppGo packages:

1. Navigate to **Machines & Inventory**.
2. Click **Machine Group Configuration**.
3. Select the machine group you want to enable this option for.
4. Click **Configure Agent for selected Machine Group**.
5. Select the **Enable AppGo management** check box.

!!! note
    [See more about Agent Settings here and specific configuration](../agent-settings/index.md)

Make sure to **Enable AppGo management**

![Enable Settings](appgo-1.png)

Next you need to select your machine type

* Laptops and fat clients (physical machines)
* Persistent virtual machines
* Non-persistent virtual machines

![Select your machine type](appgo-2.png)

Next you will need to select your profile type

!!! note
    Depending on what you have chosen before the window can be slightly different.

* Choose for **profile containers** if you have a solution like FSLogix or Citrix Profile containers in your deployment
* Choose **Local profiles** when you have a local profile solution or any other non-containerized profile.

![Select profile type](appgo-3.png)

## How AppGo works

AppGo is a delivery format for applications that do not fit in MSIX or App-V. You capture the application once into a disk image, place the package on a content store, and the agent attaches the image to the machine. The application is made available on the machine without a package container.

AppGo applications have no isolation, so they run like an installed application. Shortcuts are published per user, like App-V and MSIX.

An AppGo image is either VHDX or CIM. CIM attaches faster and uses fewer resources. CIM is recommended for Windows 11 and Windows Server 2025: capture a CIM image on the same Windows version as the machines that will use it. VHDX works across Windows versions and is backward compatible with older Windows versions.

AppGo works on persistent and non-persistent machines, and you can combine both:

- On persistent machines (laptops, fat clients), the application is cached locally, so it also works offline.
- On non-persistent machines, the application is attached straight from the content store.

Only applications that have a publishing task are attached to a machine.

## Agent settings for AppGo

Besides **Enable AppGo management** (see [Initial configuration](#initial-configuration)), the agent settings of a machine group have the following AppGo settings. For the other agent settings, see [Agent settings](../agent-settings/index.md).

The settings on the **AppGo** tab of the agent configuration:

| Setting | Description | Default |
|---|---|---|
| **Cache packages locally** | When disabled, an application is attached from the content store over the network. A package that is already on the machine is still attached from the local copy. When enabled, a package is always copied to the machine first and attached from the local copy. Use this for the machine that builds an image and for laptops that are not always on the network. When the copy happens follows the pre-cache setting of the content store: with pre-cache, at machine start and in every refresh cycle; without pre-cache, when an assigned user logs on. Packages on Azure Blob storage are always copied to the machine. To cache a single application locally, use the package option **Cache locally**. | Disabled |
| **Cache only, do not attach applications on this machine (image build machine)** | Enable this only for the machine group of the machine that builds an image. The packages are copied to the machine, but no application is attached: not in the refresh cycle and not when a user logs on. Applications that are already attached are detached. Users of a machine group with this setting do not get AppGo applications. The agent logs warning 50603 at every start as a reminder. | Disabled |
| **Automatically detach unused AppGo disks at logoff** | Applies to an application that is still published, but that none of the logged on users is assigned to. When enabled, the application is detached about 30 seconds after the last assigned user logs off (its folders, registry, services and the disk are removed from the machine) and attached again when the next assigned user logs on. Use this on multi-session machines. It only applies to applications on a content store without pre-cache. | Disabled |
| **Remove the application shortcuts of the user at logoff** | Use this with profile containers (FSLogix, Citrix) or roaming profiles. The Start Menu and desktop shortcuts of AppGo applications are removed from the user profile at logoff and created again at the next logon. When disabled, shortcuts of an application that is no longer assigned are removed at the next logon or refresh. | Disabled |

The settings on the **AppGo** tab of the refresh settings:

| Setting | Description | Default |
|---|---|---|
| **Enable user publishing refresh at logon** | Enables or disables the processing of AppGo user publishing tasks at logon. Applications on a content store with pre-cache are still attached to the machine in the refresh cycle. The user gets the shortcuts when the publishing tasks are processed. | Enabled |
| **Enable user publishing refresh at reconnect and unlock** | Refreshes the user publishing tasks at reconnect and unlock, so new applications are available when the user reconnects or unlocks the session. | Enabled |
| **Refresh user publishing tasks for currently logged on users when the refresh cycle runs** | When the refresh is started from the Management Console, the Agent GUI or PowerShell, the publishing tasks of the users that are logged on are executed. This is one setting for App-V, MSIX and AppGo. | Enabled |
| **Remove packages from the cache that are no longer on the configured content store(s) (auto balance)** | Cleans up the local copies of AppGo packages. These only exist with **Cache packages locally**, the package option **Cache locally** or Azure Blob storage. When enabled, the refresh cycle removes the local copy of a package that is no longer on any configured content store. Use this on persistent machines and laptops, where the cache would otherwise keep growing. A package that is attached is not removed until a later cycle, after it is detached. This setting does not detach applications. | Disabled |
| **Enable Draining of selected packages** | You can select a package in the Management Console (package options) that must be removed from all machines. A drained AppGo package is detached when it is not in use, its local copy is removed and it is no longer cached or attached. When the package is in use, this is tried again at the next refresh cycle, user refresh and logoff. | Enabled |

Whatever the settings, an application is detached when it has no publishing task anymore, when its version is drained or replaced by a higher version, with **Cache only**, and when AppGo is disabled for the machine group. An application that is in use is never detached. This is tried again later.

## Create a package

You create an AppGo package with the AppGo Capture Tool on a separate, clean packaging machine. The wizard is described step by step in [Create an AppGo application](../appgo-create-application/index.md).

## Convert an App-V or MSIX package

You can convert an existing App-V or MSIX package to AppGo. Right-click the package and choose **Convert to AppGo**. The conversion includes services, fonts, Default Programs, startup tasks and environment variables.

The new package is saved next to the source package on the same content store. The source package and its publishing tasks are not changed, and a conversion report is saved next to the new package. In the window you set:

- **Package name** and **Version**: the version of the application, for example 3.6.1. The version in an App-V package is the version of the package, not of the application, so change it to the application version when you know it.
- **Application ID**: identifies the application on the machines. Every version of the same application must have the same application ID, so that a newer version replaces the older one. It may only contain letters, digits, dots, dashes and underscores.
- **Image type**: **VHDX** or **CIM**.
- **Do not create shortcuts**: the agent attaches the application without creating its shortcuts. Manage them with a Shortcuts user setting instead: right-click the package in App Delivery and choose **Create managed shortcuts**.
- **Include the profile files in the package**: shown when the source package has files for the user profile. When selected, the files are put in the AppGo package as an extra read-only folder (`Program Files\AppGo User Data\<application ID>`) and **Export user settings** adds a user setting that copies them to the user once. Most applications create these files themselves the first time they start.

The **Export user settings...** button saves the user data of the package (registry of the user and profile files) as user settings in a .zip file. Import it in Workspace Control with **Import from File** and assign the user settings to the users of the application. This is often not needed.

The image of the new package is built on the computer that runs the Management Console, so you must run the console as administrator. Click **Convert**. When the conversion is done, click **Publish Now** to assign the new package, or **Close** to publish it later.

## Publish an AppGo package

You publish an AppGo package the same way as an App-V or MSIX package: with user groups, global tasks, RemoteApp, auto start at login, pre-cache and the package options. See [Manage content](../manage-content/index.md) for content stores, pre-cache and the package options.

Global tasks are available for MSIX and AppGo. A machine has one version of an application attached at a time, because all versions of an application have the same application ID. In the publishing task you choose what happens when the user has another version of the application:

- **Upgrade only, when the application is closed (default)**: a newer version becomes active when the application is no longer in use on the machine, or at once when it is not open. A higher version that is already attached is kept. The task never replaces it with its own lower version.
- **Upgrade or downgrade at once, closes the application**: the version of this task always becomes the active version, at once. When the user has the application open, it is closed. This also replaces a higher version with the lower version of this task, so you can use it to go back to an earlier version (rollback).

## Edit a package

With **Edit Package** you change the shortcuts, files and registry of an AppGo package. Right-click the package in the Management Console to open it. **Save Package** writes the changes as a new version to the content store. The current version stays there and keeps its publishing task until you publish the new one.

The version is increased automatically: the fourth part counts the changes made to the package, and the first parts stay the version of the application. The application ID stays the same for every version.

- **Shortcuts**: use **New** to add a shortcut, or select a shortcut to change it: name, icon, Start Menu folder, **Also place the shortcut on the desktop**, **Target**, **Arguments** and **Working directory**. The agent creates the shortcut in the Start Menu of every user the package is published for, and removes it when the user is no longer assigned. You can also select **Do not create shortcuts**.
- **Package files**: shows the folders of the application as they appear on a machine. **Open in Explorer** shows the working copy of the package: add, replace or delete files there, then click **Refresh**. The folders under Files are the application folders (read-only on the machine), the folders under Seed are copied to ProgramData.
- **Edit Registry**: edits the machine registry (HKEY_LOCAL_MACHINE) that the package brings to a machine.

A shortcut-only change needs no new image: the new version uses the image of the current version and nothing is copied. Keep that image on the content store. Changing the registry or the files builds a new image and copies it to the content store. This needs the Management Console to run as administrator. Shortcuts can be changed without it.

Machines keep using the current version until you publish the new one. Click **Publish Now** to assign it immediately, or **Close** to publish it later.

## App Protect and App Masking

One automatically created App Protect policy allows all AppGo applications. For more about App Protect, see [App Protect](../app-control/index.md).

You create a hiding rule for App Masking from the Management Console. Right-click the AppGo package to create an App Mask rule that hides the application files for the users the package is not published to. For more about App Masking, see [App Masking](../app-masking/index.md).

## Test with a standalone package

A standalone package is one EXE that installs an AppGo application on a machine without the AppventiX agent. Use it to test an AppGo package. There is no central management, so it is mainly meant for testing.

Run the EXE to open a window with **Install**, **Remove** and **Close**. The application is installed for all users. A start-up task attaches it again after Windows starts, and it is listed in **Installed apps** in Windows Settings. To remove it, use **Installed apps** or run the EXE with `-uninstall`.

To install without questions, run the EXE with these switches:

| Switch | Description |
|---|---|
| `-install` | Installs the application of the package without questions. |
| `-install -ignoreagent` | Installs anyway when the AppventiX agent is on the machine. |
| `-uninstall [-quiet]` | Removes the application again. |

When the AppventiX agent is installed on the machine, the standalone package warns you: the agent manages AppGo applications there, and a standalone package next to it can conflict with the applications the agent attaches.

The exit codes are:

| Code | Meaning |
|---|---|
| 0 | Done |
| 1 | Error |
| 2 | The AppventiX agent is on this machine (use `-ignoreagent`) |
| 3 | The application is in use |
| 4 | A newer version is installed |
| 5 | This file carries no package |
| 6 | Not installed |
