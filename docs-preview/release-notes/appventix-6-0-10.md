# AppventiX 6.0.10 release notes

AppventiX 6.0.10 delivers every application the way it works best. Alongside App-V and MSIX, two new delivery methods are introduced: AppGo for classic applications that are attached instead of installed, and Local Installed Apps for MSI and EXE installers. Users get a new self-service portal with on-demand applications, while administrators benefit from built-in package converters, an App-V package editor and simplified package imports. Enhanced Workspace Control features make managing the user workspace even easier, all from the new AppventiX Management Console.

## New features and improvements

### AppGo: classic applications, attached instead of installed

- **AppGo**: A new delivery format for the applications that do not fit in MSIX or App-V. The application is captured once into a disk image, placed on a content store and attached to the machine by the agent. There is no isolation, so it runs like an installed application. Shortcuts are published per user, like App-V and MSIX.
- **Lightning fast with CIM**: AppGo images can be VHDX or CIM. CIM images attach faster and use fewer resources than VHDX.
- **Persistent and non-persistent**: On persistent machines such as laptops and fat clients the application is cached locally, so it also works offline. On non-persistent machines it is attached straight from the content store. Both can be combined in the same environment.
- **AppGo Capture Tool**: Capture an installation with a wizard or from the command line. The tool filters out noise, can install straight from winget and can update an existing package.
- **Convert to AppGo**: Right-click an App-V or MSIX package to convert it, including services, fonts, Default Programs, startup tasks and environment variables.
- **Publish as usual**: User groups, global tasks, RemoteApp, auto start at login, pre-cache and package options work the same as for App-V and MSIX.
- **Edit Package**: Change shortcuts, files and registry of an AppGo package. A shortcut-only change needs no new image.
- **App Protect and App Masking included**: One automatically created policy allows all AppGo applications, and a hiding rule for App Masking is created from the console.
- **Standalone package**: One EXE to test an AppGo package on a machine without the AppventiX agent.

### Local Installed Apps: for when an installer is the right answer

- **Local Installed Apps**: The agent installs MSI and EXE installers silently, for machines or for user groups, and uninstalls the application when its task no longer applies.
- **Import from Catalog**: Search winget, Evergreen and Chocolatey and import an installer with its silent switches and checksum. The same page shows when a newer version is available.
- **No interrupted users**: When the application is in use, the user chooses to close it or to postpone the installation.
- **Report and inventory**: The new installed applications report, the machine inventory and the Agent GUI show what AppventiX installed where.

![App Delivery with App-V, MSIX, AppGo and Local Installed Apps - AppventiX 6.0.10](images/6-0/release-6-0-10-01.png)

### Self-service portal and on-demand applications

- **Self-service portal**: A new portal with application tiles, favorites, dark mode and your own logo, in English, Dutch, German and French.
- **On-demand applications**: Mark a publishing task (App-V, MSIX, AppGo) or an installation task as on demand. The application is listed under "Available to install" and is only published after the user picks it. The choice roams with the user.

![Self-service portal - AppventiX 6.0.10](images/6-0/release-6-0-10-02.png)

![Workspace Analyzer with on-demand applications - AppventiX 6.0.10](images/6-0/release-6-0-10-03.png)

### Publishing

- **Global tasks for MSIX and AppGo**: Publish an MSIX or AppGo package to every user of the targeted machines.
- **Computer AD groups**: Limit a global task to AD groups that contain computers, without a separate machine group for every set of machines.
- **Roll back a version**: The version option of an MSIX or AppGo publishing task can force a lower version, and pre-cache no longer undoes that choice.
- **Add Everyone**: One click in the publish window.

### Packaging and App Delivery

- **Convert App-V to MSIX in the console**: The Management Console has its own converter, so the MSIX Packaging Tool is no longer needed. Shortcut arguments are kept, and child processes stay inside the package, as with App-V.
- **App-V package editor**: Create and edit .appv packages, including shortcuts, files and registry.
- **Redesigned MSIX editor**: Navigation on the left, one Save Package button, a manifest editor with validation, and a button to remove the Windows App Runtime 1.4 dependency.
- **Import Wizard**: Microsoft Store, AppventiX Store and the application catalogs in one wizard. A Store import downloads only the dependencies the package needs.
- **Create managed shortcuts**: Right-click a package to get a Shortcuts user setting that is already filled in.
- **Content Stores dropdown**: Replaces the content store grid, with a saved view per console. Hiding a store no longer affects the content cache of the agents.
- **Content cache from the command line**: -updatecontentcache updates the shared content cache without opening the console.

![Import from a store or catalog - AppventiX 6.0.10](images/6-0/release-6-0-10-04.png)

### Workspace Control

- **Enable and disable**: Switch a user setting off and on without touching its assignments.
- **Assignments tab**: Add and remove user groups from the user setting itself.
- **Registry Run Once**: Apply a registry user setting once per user.
- **Smarter shortcuts**: Only create a shortcut when its local target exists, choose per shortcut whether it appears in the Start Menu, and use .ico files as icon.
- **Filters**: New filter type Computer AD group and a new mode "none of the filters match".
- **Linked user settings**: Prelaunch and postlaunch user settings can have their own user groups.
- **Inline scripts**: Inline PowerShell and CMD scripts run through the AppventiX Script Host and keep working when PowerShell is blocked for users by AppLocker.
- **Import user settings**: Keep the Ids or create new ones, import into a folder and take the assignments along.

![Workspace Control - AppventiX 6.0.10](images/6-0/release-6-0-10-05.png)

### App Protect

- **App Protect**: App Control and AppLocker are now shown together under one name.
- **Excluded keywords**: Keep known noise out of the log with keywords, or with "Exclude from future logs" on an event.
- **Scripts and installers**: The log shows the scripts and installers that script enforcement stopped, and the AppLocker events for packaged apps.
- **AppLocker rules**: UNC paths, an any-user wildcard and folder rule collections. Events on a mapped network drive are reported with their UNC path.

![App Protect - AppventiX 6.0.10](images/6-0/release-6-0-10-06.png)

### Agent and performance

- **Repair App-V client**: Reset a broken App-V client with one click in the elevated Agent GUI. Packages and connection groups are removed, the package store and catalog are cleared, and services are restarted. The next refresh redeploys the assigned packages.
- **Faster in large environments**: The inventory of packages, user settings and App Protect uses far fewer requests to the stores, and the folder trees stay fast with many user settings.
- **64-bit components**: Workspace Refresh, the wrapper, the logon handler and the logoff handler are now 64-bit.

### Management Console

- **Machine groups**: The friendly name can be changed, and the console warns when the first OU of a machine group changes.
- **Agent settings**: Closing without Done discards the changes, and unsaved settings ask before leaving.
- **Audit trail**: Changes to App Control policies, user settings and App Masking rules are now also recorded.

## Fixes

- Fixed an issue where AD group based machine groups were not detected when the group name differed from its pre-Windows 2000 name. Groups are now matched on their SID.
- Fixed an issue where the agent kept using the wrong configuration store layout after a start with an unreachable configuration store.
- Fixed an issue where the first application of a Citrix session did not start when it was an MSIX RemoteApp.
- Fixed an issue where an interrupted copy could leave a damaged MSIX package on the content store. Packages are now replaced in one step.
- Fixed an issue where the setting to refresh user settings in the refresh cycle did the opposite of its check box.
- Fixed an issue where one App-V package that the App-V client could not report on was shown without its name in the machine inventory and emptied the App-V tab of the Agent GUI.
- Fixed an issue where renaming an App Control or AppLocker policy could leave machines without the policy when the rename failed halfway.
- Fixed an issue where a package that was imported by the Microsoft Store update check was not checked for updates again.
- Fixed an issue where Import latest Teams left the old after-stage action behind on deep content store paths.
- Fixed an issue where the Edit publishing task window came up empty after a package options page was opened.
- Fixed an issue where a damaged local content cache was not rebuilt.

## Before you upgrade

- **Your current agents keep working.** Agents of version 4.x and 5.x still work with the 6.0 Management Console. To benefit from all improvements, update the agents to 6.0 as well.
- **Central View is now the AppventiX Management Console.** The console has a new name that better reflects everything you can manage with AppventiX. The executable and installer have been renamed accordingly. If you have created your own shortcuts, pinned the console to your taskbar or configured exclusions based on the old executable name, make sure to update them. Installation folders, the agent service, registry keys and the event log remain unchanged.
