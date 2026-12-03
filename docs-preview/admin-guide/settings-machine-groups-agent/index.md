# Machine groups and agent settings

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Manage Machine Groups

### Ribbon tab

#### Copy

##### Copy settings from existing Machine Group

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Copy agent settings | Ribbon editor |  | On |
| Copy content store(s) | Ribbon editor |  |  |

### Machine Group Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Machine Group: | Text box |  |  |
| (no label) | Drop-down list | The OU(s) this machine group covers. Use 'Edit OUs...' to add, remove or change the sub-OU setting of each OU. |  |
| Friendly Name: | Text box |  |  |
| Priority: | Text box | Detection priority decides which machine group's agent settings become active when this machine is a member of multiple machine groups. The default is 100: lower a group's value to give its agent settings precedence over other groups. |  |
| Include all machines | Radio button |  | On |
| Dynamic name filter: | Radio button |  |  |
| (no label) | Text box | Use semicolons to separate multiple name patterns, e.g. AVD-*;PC-* |  |
| Entra ID group(s): | Radio button | Membership is the device members of the selected Entra ID group(s). Members are synced into the machine groups configuration on save and on Refresh Machine Groups. |  |
| (no label) | Text box | The selected Entra ID group(s). |  |

## AppventiX Agent Configuration

### General settings

#### General settings

##### Enable Features

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable App-V management | Check box | Enable App-V application virtualization management. | Off |
| Enable App Masking management | Check box | Enable central management of FSLogix App Masking (hiding) rules. Requires the FSLogix agent to be installed on the agent machine. | Off |
| Enable MSIX management | Check box | Enable MSIX and MSIX App Attach package management. | Off |
| Enable App Protect management | Check box | Enable centralized management of Windows App Control or AppLocker to block unauthorized applications and processes. By default, the machine group operates in Learning Mode, allowing you to create policies based on centrally logged audit events. Once no new relevant audit events are recorded and the policies have been validated, switch the machine group to Enforced Mode by right-clicking it on the App Protect page. From that point onward, unauthorized applications and processes will be blocked, and all blocking events will be recorded in the App Protect log. | Off |
| Enable AppGo management | Check box | Enable AppGo management. A classic (non-MSIX) application is captured into a VHDX or CIM image with the AppventiX AppGo Capture Tool; the agent attaches the image and makes the application available on the machine, without a package container, for the user groups it is published to. | Off |
| Enable Workspace Control | Check box | Enable central management of User Settings, like registry keys, userprofile files and drive mappings. | Off |
| Enable local installed application management | Check box | Enable the management of local installed applications. MSI and EXE installers in the content store get an Install button in App Delivery, the agent installs them silently on the machine automatically for a machine or a user group, or on demand from the self-service window. | Off |

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatically unpublish unmanaged packages | Check box | When a package is registered for a user and it's no longer covered by a publishing task, it's considered unmanaged and will be automatically removed for the user. This will make sure old packages\versions are cleaned up for the user. | On |
| Prevent package cleanup by Windows | Check box | AppventiX will register the package under a local user account, this will prevent Windows from removing the package as part of the cleanup when no user has the package installed. Automatic cleanup can be done by AppventiX as part of the cache balance feature. | Off |
| Enable MSIX app attach | Check box | When enabled the agent will deploy and manage MSIX App Attach packages | On |
| Automatically detach unused app attach disks at logoff | Check box | Normally the app attach disk is detached when the machine is rebooted or when running the refresh cycle after configuring the drain option for the package, this is an extra feature that will detach the disk automatically when a user logs off (only when it's not in use by another user). This will allow you to remove disk images from the content store sooner. | Off |
| Allow AppventiX to register packages containing a service for non-admin users | Check box | With this feature normal users can receive packages containing a service, normally this requires admin privileges | On |
| Only process publishing tasks for packages on content store(s) configured for this machine group | Check box | By default publishing tasks are always executed for users, also when a package is not on one of the content store(s) configured for the machine group. When this setting is enabled only publishing tasks for packages that are on one of the content store(s) configured for the machine group are executed, otherwise the publishing task will be skipped. | On |
| Profile container (FSlogix, Citrix) | Radio button |  |  |
| Roaming profile (Windows) | Radio button |  |  |
| Local profile (No roaming) | Radio button |  |  |
| Retain user settings in the following package folders: | Check box |  |  |
| (no label) | Text box | FSlogix will discard some profile folders by default, often they can contain user settings for packages. Enabling this setting will make sure the user settings in this folders are retained. |  |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatically unpublish unmanaged packages and connectiongroups | Check box | When a package is published globally or for a user and it's no longer covered by a publishing task (unmanaged) this feature will automatically unpublish it. | On |
| Unpublish packages and connectiongroups at logoff | Check box | This feature will unpublish packages and connection groups at logoff, this will make sure no orphaned shortcuts remains in the user profile. | Off |
| Publish packages globally when there is no user publishing task configured | Check box | When there is no user publishing task configured for a package or connectiongroup in the Management Console it will be published globally automatically | Off |
| Only process publishing tasks for packages on content store(s) configured for this machine group | Check box | By default publishing tasks are always executed for users, also when a package is not on one of the content store(s) configured for the machine group. When this setting is enabled only publishing tasks for packages that are on one of the content store(s) configured for the machine group are executed, otherwise the publishing task will be skipped. | On |

##### AppGo

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Cache packages locally | Check box | Disabled (default): an application is attached from the content store over the network. A package that is already on the machine (for example in an image that was built with this setting enabled) is still attached from the local copy. Enabled: a package is always copied to the machine first and attached from the local copy. Use this for the machine that builds an image, and for laptops that are not always on the network. When this happens follows the pre-cache setting of the content store: - Pre-cache enabled: at machine start and in every refresh cycle, so the application is available before a user logs on. With this setting enabled the highest version of every application on the share is copied, plus every version that has a publishing task. - Pre-cache disabled: when an assigned user logs on. Only applications with a publishing task are attached. A single application can be cached locally with the package option 'Cache locally' while this setting is disabled. Packages on Azure Blob storage are always copied to the machine. | Off |
| Cache only, do not attach applications on this machine (image build machine) | Check box | Disabled (default). Enable this ONLY for the machine group of the machine that builds an image. Enabled: the packages are copied to the machine, but no application is attached on this machine: not in the refresh cycle and not when a user logs on. Applications that are already attached are detached. The image then carries the package files only, and the production machines (in a machine group without this setting) attach the applications from those local copies. Without this setting the applications are also attached on the build machine and their folders, registry and services become part of the image. Every machine started from the image then first restores that state, also for applications that were updated or unassigned since the image was built. Users of a machine group with this setting enabled do not get AppGo applications. The agent logs warning 50603 at every start as a reminder. | Off |
| Automatically detach unused AppGo disks at logoff | Check box | This setting is about an application that is still published, but that none of the logged on users is assigned to. For example: an application is published to the Finance group and the last Finance user logs off. Disabled (default): the application stays attached to the machine. The next assigned user who logs on has it immediately. Enabled: about 30 seconds after that logoff the application is detached (its folders, registry, services and the disk are removed from the machine). It is attached again when the next assigned user logs on. Use this on multi-session machines where you do not want applications, their services and an open disk on the content store left behind when nobody assigned is logged on. The next logon of an assigned user takes a little longer. This only applies to applications on a content store without pre-cache: on a share with pre-cache the refresh cycle keeps the published applications attached. Whatever this setting, an application is detached when it has no publishing task anymore, when its version is drained or replaced by a higher version, with 'Cache only', and when AppGo is disabled for the machine group. An application that is in use is never detached, this is tried again later. | Off |
| Remove the application shortcuts of the user at logoff | Check box | Use this with profile containers (FSLogix, Citrix) or roaming profiles: the Start Menu and desktop shortcuts of AppGo applications are removed from the user profile at logoff, so no shortcut stays behind when an application is unassigned while the user is logged off. They are created again at the next logon. Disabled (default): shortcuts of an application that is no longer assigned are removed at the next logon or refresh. | Off |

##### Local Apps

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Copy the installer to the machine before it is installed | Check box | Enabled (default): the agent copies the installer from the content store to a protected folder on the machine, checks that it is the file the installation task was made for (SHA-256) and starts it from there. Disabled: the installer is checked and then started directly from the network share. Only possible when the agent reaches the share with the machine account. The installer is always copied first for Azure Blob storage and when the agents use a specified account for the share: an installation runs as SYSTEM, which cannot read the share then. | On |
| Keep the local copy of the installer after the installation | Check box | Disabled (default): the local copy is removed when the installation has finished. Enabled: the copy stays in C:\ProgramData\AppVentiX-Agent\LocalApps\Cache. Use this for Windows Installer packages that need their source for a repair. | Off |
| Show on-demand applications in the self-service window | Check box | Enabled (default): applications with an on-demand installation task are offered to the assigned users in the self-service window of the agent, where the user installs them with one click. Disabled: on-demand applications are not offered on the machines of this group. | On |
| Installation timeout (minutes): | Text box | How long an installation may take (default 60 minutes). An installer that has not finished by then is ended and the attempt counts as failed. An installer that waits for input in the background never finishes, the timeout makes sure the agent continues. An installation task can have its own timeout. | 60 |
| Maximum installation attempts: | Text box | How often the agent tries an installation that fails (default 3). After that the application is not tried again on that machine until the installation task is changed in the Management Console, so a broken installer is not started at every machine start and refresh. | 3 |

##### App Protect

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable App Locker (user group based rules) | Check box | AppLocker policies: the rules apply to the user groups selected when the policy is assigned to the machine group. Learning and Enforced mode of the machine group apply, and AppLocker block and audit events are shown in the App Control log. | Off |
| Enable App Control (machine wide policies) | Check box | App Control for Business policies: a base policy per machine group plus the assigned supplemental policies, applied to the whole machine (all users). | Off |
| Only allow signed App Control policies | Check box | When enabled, the Management Console blocks assigning unsigned App Control policies to this machine group. | Off |
| Inventory App Protect events | Check box | When disabled, no audit or block events will be inventoried, they will not be visible in the App Protect log | On |
| Number of days to retain App Protect block and audit history (days): | Text box | Number of days to retain App Control block and audit inventory history | 7 |
| Interval to check for new App Protect block and audit events (seconds): | Text box | The interval to check for new audit and block events, only new events compared to the last inventory will be retrieved. | 1800 |

##### User Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Interval to update the user settings cache (seconds): | Text box | The time interval when the user settings cache is updated, when an assigned user setting is not found in the cache it will be retrieved online automatically. Optionally you can redirect the cache location to another drive in the advanced settings. | 1800 |
| Enable User State Roaming for this machine group | Check box | When enabled, the agent service lets the registry keys, files and folders defined in the User State Roaming rules follow the user. Application rules (User State Roaming tab of a Shortcuts user setting) are restored when the application starts and captured when it closes. Global rule sets (User State Roaming window) are restored when the user logs on and captured when the user logs off. The service writes to the storage location below; users need no access to it. | Off |
| Storage location: | Text box | Root of the storage location. The service writes to <location>\UserState\<DOMAIN or AzureAD>_<user>. The UserState folder is created and secured when the machine group is saved (UNC: SYSTEM, Administrators, the console account, Domain Computers and the configured share accounts only). Default: the configuration store (UNC) or the 'userstate' container (Azure Blob). Users need no access to this location. | Settings.DefaultUserStateRoamingLocation |
| Encrypt captured settings | Check box | Encrypts the captured settings (AES-256) with a per-site key that the Management Console generates when the machine group is saved and stores in the Machinegroups configuration store (AppVentiX-UserStateKey.xml). Agents receive the key through their protected cache; it is never exposed to users. Back up the key file: without it captured settings cannot be restored. Archives captured before encryption was enabled are not restored anymore; the next capture replaces them. | Off |

### Machine Start settings

#### When the machine starts

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Disable logons to the machine until the cache is up to date | Check box | When you select this option, the logons are disabled while the cache is filled at machine startup and enabled again after the cache is up to date | Off |
| Run refresh cycle to update the cache | Check box | At machine start the refresh cycle is invoked to ensure all packages and connectiongroups from the content store(s) are available (when pre-cache is enabled for the content store), also auto clean-up is performed when enabled in the refresh settings. | On |
| Detect image state (Enable Citrix PVS\MCS integration) | Check box | AppventiX can detect the image state, you can configure an image state action when you select this option | Off |
| Private mode: Stop refresh cycle and don't load (pre-cache) any packages in the cache | Radio button | No packages will be deployed when AppventiX detects that the image is in private mode, in read only mode packages are deployed (for example to persistent disk). Use this for multi session OS |  |
| Private mode: Load (pre-cache) all packages in the cache | Radio button | When the machine boots and private mode is detected, the cache is balanced with the content store (old packages removed and new packages deployed). Use this in large VDI scenarios |  |

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Clear MSIX cache before updating the cache | Check box | When this setting is enabled the service will remove all packages when the machine reboots. | Off |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Clear App-V cache before updating the cache | Check box | When this setting is enabled the service will remove all packages and connection groups when the machine starts. Use this setting only for non-persistent images where you redirected the cache to a persistent drive | Off |

### Refresh settings

#### General Refresh Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable user refresh at logon | Check box | Disabling this setting will skip the entire user refresh for all features at logon, this allows you to invoke the user refresh manually when desired for example. | On |
| Show refresh progress at logon | Check box | Displays a refresh progress window in the bottom right corner during user login. | On |
| Use compact instead of full progress window when invoking manual refresh | Check box | When enabled, the compact refresh notification is shown in the bottom-right corner instead of the full progress window when the user manually triggers a workspace refresh. | Off |

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable user publishing refresh at logon | Check box | This setting will enable or disable the processing of MSIX user publishing tasks at logon | On |
| Enable user publishing refresh at reconnect and unlock | Check box | When enabled user publishing tasks are refreshed at reconnect, this means new applications will be available for a user when they reconnect to the session | On |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable user publishing refresh at logon | Check box | This setting will enable or disable the processing of App-V user publishing tasks at logon | On |
| Enable user publishing refresh at reconnect and unlock | Check box | When enabled user publishing tasks are refreshed at reconnect and unlock, this means new applications will be available for a user when they reconnect or unlock the session | On |

##### AppGo

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable user publishing refresh at logon | Check box | This setting will enable or disable the processing of AppGo user publishing tasks at logon. Applications on a content store with pre-cache are still attached to the machine in the refresh cycle; the user gets the shortcuts when the publishing tasks are processed. | On |
| Enable user publishing refresh at reconnect and unlock | Check box | When enabled user publishing tasks are refreshed at reconnect and unlock, this means new applications will be available for a user when they reconnect or unlock the session | On |

##### Local Apps

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Install applications for the user at logon | Check box | Enabled (default): the applications of the automatic installation tasks that are assigned to a user group of the user are installed when the user logs on. They are installed last, after Workspace Control and the App-V, MSIX and AppGo publishing, with their progress in the refresh progress window. | On |
| Install applications at a workspace refresh | Check box | Enabled (default): the same check runs when the user refreshes the workspace, so a new application or version is installed without a logoff. When the installation task names processes of the application and one of them is running, the user is asked to close the application or to postpone the installation. | On |

#### When the refresh cycle runs (invoked by timer, manual or through AppventiX Management Console)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Execute package pre-cache and auto balance at time interval | Check box | By default the refresh runs at machine startup and performs cache management like pre-caching and cleanup (when enabled), you can enable a timer how often the refresh runs during runtime of the machine | Off |
| Time interval when the refresh cycle runs: | Slider | The refresh cycle will pre-cache new packages and refresh publishing tasks for users. By default the refresh cycle runs at machine start. Range: Minimum 9, Maximum 1440, SmallChange 1 |  |
| Execute user refresh at time interval | Check box | When enabled, the publishing tasks for currently logged-in users will also be refreshed at the configured time interval | On |

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh user publishing tasks for currently logged on users when the refresh cycle runs | Check box | By default user publishing is refreshed when the user logs in, when the refresh is invoked by the Management Console, Agent GUI or Powershell the publishing tasks for currently logged in users will be executed, this can be disabled with this setting | On |
| Remove packages from the cache that are no longer on the configured content store(s) (auto balance) | Check box | This feature will keep your cache and content store always in balance, use this in persistent image scenarios. | Off |
| Enable Draining of selected packages | Check box | You can select a package in the Management Console that should be removed from all machines. | On |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh user publishing tasks for currently logged on users when the refresh cycle runs | Check box | By default user publishing is refreshed when the user logs in, when the refresh is invoked by the Management Console, Agent GUI or Powershell the publishing tasks for currently logged in users will be executed, this can be disabled with this setting | On |
| Remove packages from the cache that are no longer on the configured content store(s) (auto cleanup) | Check box | This feature will keep your cache and content store always in balance, use this in persistent image scenarios. | Off |
| Process Deployment configuration files when adding packages | Check box | When the Deployment Configuration file (.appd) is detected in the same folder as the package it will be processed when adding the package to the system. Packages that are already on the machine when a configuration file is activated are updated at the next refresh cycle (agent 5.3 or later) | On |
| Process Global pending tasks | Check box | When global pending tasks are detected, check every x seconds if the package is still in use, if the package is no longer in use publish the pending package | Off |
| Remove User pending tasks | Check box | Remove user pending tasks before executing user publishing tasks to make sure the publish operation is retried when a package is in use | Off |
| Enable Draining of selected packages and connectiongroups | Check box | You can select a package or connectiongroup in the Management Console that should be removed from all machines. When a package is in use, this feature will retry the removal every 10 seconds. | On |

##### AppGo

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh user publishing tasks for currently logged on users when the refresh cycle runs | Check box | By default user publishing is refreshed when the user logs in, when the refresh is invoked by the Management Console, Agent GUI or Powershell the publishing tasks for currently logged in users will be executed, this can be disabled with this setting. This is one setting for App-V, MSIX and AppGo. | On |
| Remove packages from the cache that are no longer on the configured content store(s) (auto balance) | Check box | Cleans up the local copies of AppGo packages on the machine. These only exist with 'Cache packages locally', the package option 'Cache locally' or Azure Blob storage. Disabled (default): a local copy stays on the machine when its package is removed from the content store. Fine for non-persistent machines, where the image is rebuilt anyway. Enabled: during the refresh cycle the local copy of a package that is no longer on any configured content store is removed. Use this on persistent machines and laptops, where the cache would otherwise keep growing. Never removed: a package that is attached (it is removed in a later cycle, after it is detached) and a copy that was not made by the agent. Nothing is removed when not every content store could be read completely in that cycle. This setting does not detach applications, and it does not remove a copy because the package is no longer published: as long as the package is on a content store the copy stays. The local copy of an older version without a publishing task is always removed once a higher version is cached, also when this setting is disabled. | Off |
| Enable Draining of selected packages | Check box | You can select a package in the Management Console (package options) that should be removed from all machines. A drained AppGo package is detached when it is not in use, its local copy is removed and it is no longer cached or attached. When the package is in use this is tried again at the next refresh cycle, user refresh and logoff. | On |

##### Local Apps

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Install machine scoped applications at machine start and when the refresh cycle runs | Check box | Enabled (default): the applications of the installation tasks with machine scope are installed in the cache management part of the refresh cycle: at machine start and whenever that part runs again (the timer with 'Execute cache management', a refresh from the Management Console or the Agent GUI). An application that is already on the machine is skipped. The task priority decides the order. Disabled: machine scoped installation tasks are not processed on the machines of this group. | On |
| Automatically uninstall applications that left the content store or have no installation task | Check box | Enabled (default): an application that the agent installed is uninstalled when its installer is removed from the content store, or when no installation task applies to the machine anymore. Nothing is uninstalled while a newer version of the application is in the content store (the newer version replaces it), or when the content store cannot be reached or read completely. Only applications that AppventiX installed itself are uninstalled. An application that was already on the machine is never removed. Disabled: applications stay on the machine. | On |

##### User Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh usersettings for currently logged on users when the refresh cycle runs | Check box | Enabled (default): the user settings with 'Apply at refresh' are also refreshed for the logged on users when the refresh cycle runs. Disabled: the refresh cycle skips user settings; they are still applied at login, reconnect/unlock and a Workspace Refresh by the user. Requires AppventiX Agent 6.0 or higher, older agents always refresh user settings in the refresh cycle. | On |

### Client settings

#### Client configuration (The agent will configure the client, no GPO's needed)

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| MSIX Default volume: | Text box | The default volume where MSIX packages are stored. | C: |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Side Load | Radio button | Side Load is needed to deploy MSIX packages, Developer mode allows advanced development features |  |
| Developer mode | Radio button |  |  |
| Enable | Radio button |  |  |
| Disable (prevent) | Radio button |  |  |
| Not Configured | Radio button |  |  |
| Enable | Radio button |  |  |
| Disable (prevent) | Radio button |  |  |
| Not Configured | Radio button |  |  |
| Disable Microsoft Store updates (recommended when using FSlogix) | Radio button |  |  |
| Enable Microsoft Store updates | Radio button |  |  |
| Do not configure the Microsoft Store update setting | Radio button |  |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Skip MSIX Client settings | Check box | When enabled, AppventiX will not configure MSIX client settings | Off |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable App-V Client | Check box | When enabled, the AppventiX will enable the App-V client when it's disabled. | On |
| Skip App-V Client settings | Check box | When enabled, AppventiX will not configure App-V client settings | Off |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable Shared Content Store (SCS) mode | Check box | In SCS mode, package data is accessed over the network and only pointers are created on disk (which saves a lot of disk space). | On |
| Enable Dynamic Virtualization | Check box | Setting if internet explorer and shell extensions are allowed (this will lower isolation). | On |
| Enable Package Scripts | Check box | Setting if scripts are allowed to run in packages. | Off |
| Enable 8.3 name creation on App-V package drive | Check box | 8Dot3Name creation (short name creation) is required for the App-V client | On |
| Enable Office365 integration with App-V packages | Check box | This option will configure the registry keys on the agent needed for packages to work with Office 365 proplus. | Off |
| Enable App-V Client auto cleanup | Check box | Sets the 'AutoCleanupEnabled' setting of the App-V Client. Enabled: the App-V Client itself removes the packages that are no longer published to a user or to the machine, after a restart of the machine. This frees disk space in the App-V cache. Disabled (default): the App-V Client leaves those packages on the machine. | Off |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Mount all packages | Radio button | All packages are fully mounted in the cache |  |
| Managed mode: Mount selected packages, use SCS mode for the rest | Radio button | Mount only configured packages (configured in the Management Console) with this option you can use a combination of SCS mode and select individual packages that should be fully mounted in the cache |  |
| Use SCS mode only | Radio button | Use SCS mode for all packages, when SCS mode is turned off packages are streamed on the demand when they are started by the user |  |
| App-V Cache Location: | Text box | The location where the App-V cache is stored. | @"%programdata%\App-V |

### Inventory & Report

#### Real-Time inventory settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable real-time inventory | Check box | Real-time inventory machines using the buttons in the Machines and Inventory page. Please note that agents needs modify permissions to the inventory folder. | On |
| Inventory location: | Text box | The base folder for the inventory. Agents write the inventory to the 'Inventory' subfolder of this location (shown below the box). Please note the agent needs modify permissions to that folder. | Settings.DefaultInventoryLocation |

#### Report settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable application usage report | Check box | When enabled the agent tracks which applications the user starts. The report can be viewed with the Report button in the Management Console. The agent needs modify permissions to the report location. | Off |
| Enable AppventiX agent event report | Check box | When enabled the agent collects events from the AppventiX Agent eventlog and uploads them to the report location. The report can be viewed with the Report button in the Management Console. | Off |
| Report location: | Text box | The base folder for the report data, by default the same location as the inventory. Agents write the reports to the 'Report' subfolder of this location (shown below the box). The agent needs modify permissions to that folder. | Settings.DefaultInventoryLocation |
| Upload interval (minutes): | Text box | The interval in minutes at which the agent uploads the locally collected report to the report location. The report is also uploaded when the workspace is refreshed. | 15 |
| Include all applications in the report | Check box | By default only App-V and MSIX managed applications are tracked. When enabled, all applications started by interactive users are reported. | Off |
| Event level: | Drop-down list | Which event levels the agent collects for the event report. Default is errors only. Including information events collects a lot of data and is only recommended for troubleshooting. | Errors |
| Anonymize usernames in application report | Check box | When enabled, usernames are replaced by an anonymous value. The report then shows usage per anonymous user and can never be traced back to a person. | Off |
| Enable installed applications report | Check box | When enabled the agent reports which applications are installed on the machine. The report 'Installed applications' (Report button in the Management Console) then shows on which machines an application is installed. The agent writes the list after an installation and at least once a day. | Off |
| Include: | Drop-down list | Installed by AppventiX only: the applications the agent installed with an installation task. All installed applications: every application in the installed programs list of Windows, with a mark on the ones AppventiX installed. | AppVentiXInstalled |

### Advanced settings

#### Advanced settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Exclude the following directory names from the configured content store(s) during package pre-caching: | Text box | Below directory names will be excluded by the agent when packages from the content store(s) are pre-cached. |  |
| Agent content cache location: | Text box | To reduce the number of reads on the share, the agent will keep a cache of the package content and usersettings. When using a non-persistent image you can configure this cache location to a persistent disk (D:\AppVentiXCache) for example. | C:\\ProgramData\\AppVentiX-Agent |
| Skip publishing tasks and user settings for members of the following user groups: | List | Members of the configured user groups will be excluded from publishing task processing and user settings. Use this to prevent admin accounts from receiving published applications and user settings. |  |
| Allow only local administrators to access the AppventiX Agent GUI | Check box | This setting prevents non-admin users from launching the agent GUI | Off |

##### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| On | Radio button |  |  |
| Off | Radio button |  |  |
| Not configured | Radio button |  |  |
| Max concurrent registrations: | Text box | The number of parallel MSIX registrations at the same time (throttling), can be increased when using fast network\storage resources and can be reduced when having lower resources | 6 |
| Restart explorer to refresh taskbar icons | Check box | In profile container scenarios with dynamic delivery (no pre-caching), pinned taskbar icons may appear transparent. This setting restarts Explorer once after login to refresh the icons. | Off |

##### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable staged package load procedure | Check box | In some cases, when a lot of packages are loaded in the cache at the same time, the App-V client doesn't load some packages correctly. When this feature is enabled, packages will be loaded using an interval to prevent this issue from occurring. | Off |
| Enable App-V cache validation after loading packages | Check box | This feature will validate the App-V cache and reload packages that are not loaded in the cache correctly | On |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Wait time before executing user publishing tasks: | Slider | By default user publishing tasks will be executed directly after user login, this is recommend. If you have a special use case, you can configure a wait time before tasks are executed. Range: Maximum 60, SmallChange 1 | 0 |
| Seconds | Slider | Range: Minimum 600, Maximum 1800, SmallChange 1 |  |
| Wrapper wait time (for launching remote apps): | Slider | Maximum time the AppventiX Wrapper waits for the App-V or MSIX package to be published or registered for the user before it shows an error. Default 300 seconds. Range: Minimum 30, Maximum 1800, SmallChange 10, TickFrequency 10 | 300 |

## Select OU

### Select OU

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Search: | Text box | Type part of an OU name to filter the tree. Clear the box to show all OUs again. |  |

## Share permission information

### Windows file share, Storage vendor file share or Azure file share that is Active Directory integrated

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Integrated Authentication | Text box |  |  |
| Configured account (service account) | Text box |  |  |

### Azure file share which is Kerberos integrated, AD integrated or Stand-alone

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Configured account (service account) | Text box |  |  |

## Agent Rotation

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Machine group: | Drop-down list |  |  |
| Show only machines that have never rotated | Check box |  |  |
