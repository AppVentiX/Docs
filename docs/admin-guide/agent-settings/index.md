# Machine Group Agent Settings

Configure Agent Options to fine-tune your deployment. Agent options are retrieved and applied by the agent running on the client machine. Agent settings are applied when the agent service (re)starts.

Most Agent Settings speak for themselves. The tooltip will provide additional information by holding your cursor on the question mark icon. All settings not in their own tab apply to all features; where they are different you will find them in their own tab/groupbox.

![Agent Settings overview](agent-settings-01.png)

---

## General Settings

Here you enable the features for the machine group. You can enable App-V and MSIX both to use them side by side. The settings are split between the features to easily navigate through the settings.

**Enable Features**

| Setting | Description |
|---------|-------------|
| Enable App-V management | Enable App-V application virtualization management. |
| Enable App Masking management | Enable central management of FSLogix App Masking (hiding) rules. Requires the FSLogix agent to be installed on the agent machine. |
| Enable MSIX management | Enable MSIX and MSIX App Attach package management. |
| Enable App Protect management | Enable centralized management of Windows App Control or AppLocker to block unauthorized applications and processes. By default, the machine group operates in Learning Mode, allowing you to create policies based on centrally logged audit events. Once no new relevant audit events are recorded and the policies have been validated, switch the machine group to Enforced Mode by right-clicking it on the App Protect page. From that point onward, unauthorized applications and processes will be blocked, and all blocking events will be recorded in the App Protect log. See [App Protect](../app-control/index.md). |
| Enable AppGo management | Enable AppGo management. A classic (non-MSIX) application is captured into a VHDX or CIM image with the AppventiX AppGo Capture Tool; the agent attaches the image and makes the application available on the machine, without a package container, for the user groups it is published to. See [AppGo](../appgo/index.md). |
| Enable Workspace Control | Enable central management of User Settings, like registry keys, userprofile files and drive mappings. |
| Enable local installed application management | Enable the management of local installed applications. MSI and EXE installers in the content store get an Install button in App Delivery, the agent installs them silently on the machine automatically for a machine or a user group, or on demand from the self-service window. See [Local Installed Apps](../local-installed-apps/index.md). |

**General settings**

| Setting | Description |
|---------|-------------|
| Enable user publishing refresh at logon | Enables the service to process user publishing tasks when a user logs in (App-V and MSIX) |
| Enable user publishing refresh at reconnect and unlock | Enables the service to process user publishing tasks when a user reconnects or unlocks their session (App-V and MSIX) |
| Publish packages globally when there is no user publishing task configured | Instructs the agent to deploy packages globally when there is no user task configured for the package (App-V only) |
| Unpublish packages and connectiongroups at logoff | Designed for environments where users frequently log in to different machines. Ensures packages are unpublished at logoff, preventing orphaned shortcuts or registrations if user assignments change or packages are removed while the user is logged off, maintaining a clean publish state. |
| Automatically unpublish unmanaged packages | Makes the deployment fully managed. When you remove a publishing task the package will be unpublished/removed for the user automatically (App-V and MSIX) |
| Enable MSIX app attach | Enables the App Attach integration in the agent (MSIX only) |
| Automatically detach unused app attach disks at logoff | Disabled by default. By default, app attach disks are automatically detached when the machine is rebooted. Optionally enable this setting to detach unused app attach disks at logoff. When enabled, the service will check 30 seconds after a user logoff if the app attach disk is still in use; if not, it will be detached. Especially useful for shared OS (like RDS/multi-user OS) and when you have many app attach disks to manage and machines are rebooted less frequently. |
| Allow AppventiX to register packages containing a service for non-admin users | MSIX packages containing a service can only be added with elevated permissions. AppventiX can add the package to allow the service to install and will then register it for a normal user account. |
| Prevent package cleanup by Windows | When you use FSLogix or another profile container solution and a user logs off, the profile is removed from the machine. Windows can detect that a package is no longer needed and removes it. With this setting the package will stay on the machine when the user logs off. AppventiX will then remove packages using the balance cache feature when they are no longer on a content store. |
| MSIX data roaming | Configures the profile solution you are using: **Profile container (FSlogix, Citrix)**, **Roaming profile (Windows)** or **Local profile (No roaming)**. By default the profile container option is enabled, making package deployment compatible with container-based profile solutions. |
| Retain user settings in the following package folders | FSLogix discards some profile folders by default, and they can often contain user settings for packages. Enabling this setting makes sure the user settings in these folders are retained. |
| Inventory App Protect events | Enables inventory and logging for App Protect block and audit events. When disabled, no audit or block events are inventoried and they are not visible in the App Protect log. Events are stored centrally in the Inventory folder of the configuration store. |
| Number of days to retain App Protect block and audit history | Specifies the number of days that block and audit events are collected and stored before being overwritten by newer events. |
| Interval to check for new App Protect block and audit events | Specifies the interval for checking new audit and block events. Only events newer than the previous inventory are processed, ensuring efficient, low-impact checks. During learning mode, configure a shorter interval to collect events more quickly. |
| Interval to update the user settings cache | The time interval when the user settings cache is updated. When an assigned user setting is not found in the cache it will be retrieved online automatically. Optionally you can redirect the cache location to another drive in the advanced settings. |
| Enable User State Roaming for this machine group | When enabled, the agent service lets the registry keys, files and folders defined in the User State Roaming rules follow the user. Application rules (User State Roaming tab of a Shortcuts user setting) are restored when the application starts and captured when it closes. Global rule sets (User State Roaming window) are restored when the user logs on and captured when the user logs off. The service writes to the storage location below; users need no access to it. |
| Storage location | Root of the storage location. The service writes to `<location>\UserState\<DOMAIN or AzureAD>_<user>`. The UserState folder is created and secured when the machine group is saved (UNC: SYSTEM, Administrators, the console account, Domain Computers and the configured share accounts only). Default: the configuration store (UNC) or the `userstate` container (Azure Blob). The Management Console does not create the `userstate` container; create it first, see [User State Roaming container](../azure-blob-storage/index.md#user-state-roaming-container). Users need no access to this location. |
| Encrypt captured settings | Encrypts the captured settings (AES-256) with a per-site key that the Management Console generates when the machine group is saved and stores in the Machinegroups configuration store (`AppVentiX-UserStateKey.xml`). Agents receive the key through their protected cache; it is never exposed to users. Back up the key file: without it captured settings cannot be restored. Archives captured before encryption was enabled are not restored anymore; the next capture replaces them. |

**General Settings - MSIX**

![General MSIX Settings](agent-settings-01.png)

**General Settings - APP-V**

![General APP-V Settings](agent-settings-02.png)

**General Settings - AppGo**

| Setting | Description |
|---------|-------------|
| Cache packages locally | Disabled (default): an application is attached from the content store over the network. A package that is already on the machine (for example in an image that was built with this setting enabled) is still attached from the local copy. Enabled: a package is always copied to the machine first and attached from the local copy. Use this for the machine that builds an image, and for laptops that are not always on the network. When the copy happens follows the pre-cache setting of the content store. With pre-cache enabled, the copy is made at machine start and in every refresh cycle, so the application is available before a user logs on; the highest version of every application on the share is copied, plus every version that has a publishing task. With pre-cache disabled, the copy is made when an assigned user logs on, and only applications with a publishing task are attached. A single application can be cached locally with the package option **Cache locally** while this setting is disabled. Packages on Azure Blob storage are always copied to the machine. |
| Cache only, do not attach applications on this machine (image build machine) | Disabled (default). Enable this only for the machine group of the machine that builds an image. Enabled: the packages are copied to the machine, but no application is attached on this machine, not in the refresh cycle and not when a user logs on. Applications that are already attached are detached. The image then carries the package files only, and the production machines (in a machine group without this setting) attach the applications from those local copies. Without this setting the applications are also attached on the build machine and their folders, registry and services become part of the image. Every machine started from the image then first restores that state, also for applications that were updated or unassigned since the image was built. Users of a machine group with this setting enabled do not get AppGo applications. The agent logs warning 50603 at every start as a reminder. |
| Automatically detach unused AppGo disks at logoff | This setting is about an application that is still published, but that none of the logged on users is assigned to. For example: an application is published to the Finance group and the last Finance user logs off. Disabled (default): the application stays attached to the machine, so the next assigned user who logs on has it immediately. Enabled: about 30 seconds after that logoff the application is detached (its folders, registry, services and the disk are removed from the machine). It is attached again when the next assigned user logs on, which takes a little longer. Use this on multi-session machines where you do not want applications, their services and an open disk on the content store left behind when nobody assigned is logged on. This only applies to applications on a content store without pre-cache: on a share with pre-cache the refresh cycle keeps the published applications attached. Whatever this setting, an application is detached when it has no publishing task anymore, when its version is drained or replaced by a higher version, with **Cache only**, and when AppGo is disabled for the machine group. An application that is in use is never detached; this is tried again later. |
| Remove the application shortcuts of the user at logoff | Use this with profile containers (FSLogix, Citrix) or roaming profiles: the Start Menu and desktop shortcuts of AppGo applications are removed from the user profile at logoff, so no shortcut stays behind when an application is unassigned while the user is logged off. They are created again at the next logon. Disabled (default): shortcuts of an application that is no longer assigned are removed at the next logon or refresh. |

![General AppGo Settings](agent-settings-15.png)

**General Settings - Local Apps**

| Setting | Description |
|---------|-------------|
| Copy the installer to the machine before it is installed | Enabled (default): the agent copies the installer from the content store to a protected folder on the machine, checks that it is the file the installation task was made for (SHA-256) and starts it from there. Disabled: the installer is checked and then started directly from the network share. This is only possible when the agent reaches the share with the machine account. The installer is always copied first for Azure Blob storage and when the agents use a specified account for the share, because an installation runs as SYSTEM, which cannot read the share then. |
| Keep the local copy of the installer after the installation | Disabled (default): the local copy is removed when the installation has finished. Enabled: the copy stays in `C:\ProgramData\AppVentiX-Agent\LocalApps\Cache`. Use this for Windows Installer packages that need their source for a repair. |
| Show on-demand applications in the self-service window | Enabled (default): applications with an on-demand installation task are offered to the assigned users in the self-service window of the agent, where the user installs them with one click. Disabled: on-demand applications are not offered on the machines of this group. See [Self-Service](../self-service/index.md). |
| Installation timeout (minutes) | How long an installation may take (default 60 minutes). An installer that has not finished by then is ended and the attempt counts as failed. An installer that waits for input in the background never finishes, so the timeout makes sure the agent continues. An installation task can have its own timeout. |
| Maximum installation attempts | How often the agent tries an installation that fails (default 3). After that the application is not tried again on that machine until the installation task is changed in the Management Console, so a broken installer is not started at every machine start and refresh. |

![General Settings - Local Apps](agent-settings-17.png)

**General Settings - App Protect**

App Protect covers both Windows App Control and AppLocker. Enable the technology the machine group uses:

| Setting | Description |
|---------|-------------|
| Enable App Control (machine wide policies) | App Control for Business policies: a base policy per machine group plus the assigned supplemental policies, applied to the whole machine (all users). |
| Enable App Locker (user group based rules) | AppLocker policies: the rules apply to the user groups selected when the policy is assigned to the machine group. Learning and Enforced mode of the machine group apply, and AppLocker block and audit events are shown in the App Protect log. |
| Only allow signed App Control policies | When enabled, the Management Console blocks assigning unsigned App Control policies to this machine group. |

![General App Protect Settings](agent-settings-03.png)

**General Settings - User Settings**

![General User Settings Settings](agent-settings-04.png)

---

## Machine Start Actions

With machine start actions you can configure the machine start configuration.

| Setting | Description |
|---------|-------------|
| Disable logons to the machine until the cache is up to date | The agent will disable logins while the cache is updated at machine start. It will enable logins again when the cache is up to date. |
| Run refresh cycle to update the cache | Invoke the refresh cycle at machine start to pre-cache packages from the content store(s) (when enabled for the content store). |
| Detect image state (Enable Citrix PVS\MCS integration) | When the machine starts, the agent can detect the image state (read-only or read/write) and make smart decisions about how to deploy packages. Other agent settings are updated automatically when you enable this feature. There are 2 supported scenarios: **Scenario 1:** Private mode: Stop Refresh cycle. Read-only mode: Deploy packages. Often used for non-persistent RDS environments; you can redirect the cache to a persistent drive. **Scenario 2:** Private mode: Deploy packages in the cache. Read-only mode: Deploy new packages using optimized delivery (App-V SCS mode or MSIX App Attach). Often used for non-persistent VDI environments. When the image is opened for updates, the agent pre-caches all packages from the content stores. When running in read-only mode, the agent uses SCS mode (App-V) or App Attach (MSIX) to prevent write cache pollution. |
| Clear MSIX cache before updating the cache | When enabled, the service removes all packages when the machine reboots. |
| Clear App-V cache before updating the cache | Instructs the agent to clear the cache at machine start before packages from the content store(s) are pre-cached. This is an advanced feature: it first removes packages and then removes any leftovers in the cache to make sure it is empty. Often used for non-persistent environments where the cache is redirected to another drive. |

**Machine Start Actions - MSIX**

![Machine Start Actions - MSIX](agent-settings-05.png)

**Machine Start Actions - App-V**

![Machine Start Actions - App-V](agent-settings-06.png)

---

## Refresh settings

Here you can configure the refresh settings.

**General Refresh Settings**

| Setting | Description |
|---------|-------------|
| Enable user refresh at logon | Disabling this setting skips the entire user refresh for all features at logon. This allows you to invoke the user refresh manually when desired. |
| Show refresh progress at logon | Displays a refresh progress window in the bottom right corner during user login. |
| Use compact instead of full progress window when invoking manual refresh | When enabled, the compact refresh notification is shown in the bottom-right corner instead of the full progress window when the user manually triggers a workspace refresh. |

**When the refresh cycle runs**

| Setting | Description |
|---------|-------------|
| Execute package pre-cache and auto balance at time interval | Configure the refresh cycle to run at a time interval. The refresh cycle already runs at machine start-up to perform cache management, like pre-caching and cleanup (when enabled). You can enable a timer for how often the refresh cycle should run during machine uptime. |
| Time interval when the refresh cycle runs | The refresh cycle pre-caches new packages and refreshes publishing tasks for users. By default the refresh cycle runs at machine start. The slider ranges from 9 to 1440 minutes. |
| Execute user refresh at time interval | When enabled, the publishing tasks for currently logged-in users are also refreshed at the configured time interval. |

**Refresh settings for App-V and MSIX**

| Setting | Description |
|---------|-------------|
| Refresh user publishing tasks for currently logged on users when the refresh cycle runs | Publish new or updated packages to users while they are logged in. They do not have to log off and back on again. |
| Only process publishing tasks for packages on content store(s) configured for this machine group | Publishing tasks are executed for users on machines regardless of where the package is stored by default. With this setting, only publishing tasks are executed for packages that are on one of the content store(s) configured for the machine group. |
| Remove packages from the cache that are no longer on the configured content store(s) (auto balance for MSIX, auto cleanup for App-V) | Removes packages from the cache when they are no longer found on one of the configured content store(s). Especially useful for persistent environments to keep the cache clean and up to date. Often not needed when clear cache at machine start is enabled. |
| Process Deployment configuration files when adding packages | When enabled (default), the AppventiX agent will process the deployment configuration file in the same folder as the package. The configuration file needs the .appd extension. Multiple .appd files in the same directory are supported. When you want to assign a specific .appd file to a package, give the .appd file the exact name of the package (for example: for package `Archi_530.100.appv`, name the config file `Archi_530.100.appd` or `Archi_530.100_DeploymentConfig.appd`). Applies to App-V only. |
| Process Global pending tasks | When a globally published package is in use when a newer version is deployed, the App-V client generates a pending task to publish the package when the machine reboots. With this setting enabled, the AppventiX agent detects global pending tasks and processes them automatically when the package is no longer in use. The user only needs to close the application. Applies to App-V only. |
| Remove User pending tasks | Removes user pending tasks before executing user publishing tasks to make sure the publish operation is retried when a package was in use the previous time. Applies to App-V only. |
| Enable Draining of selected packages (and connectiongroups for App-V) | Enables the draining feature. When selecting packages in the Management Console you can select "Drain this package" in the package options. The agent will remove packages on the drain list and prevent them from deploying again. |

**Refresh settings - MSIX**

![Refresh settings - MSIX](agent-settings-07.png)

**Refresh settings - App-V**

![Refresh settings - App-V](agent-settings-08.png)

**Refresh settings - User Settings**

| Setting | Description |
|---------|-------------|
| Refresh usersettings for currently logged on users when the refresh cycle runs | Enabled (default): the user settings with **Apply at refresh** are also refreshed for the logged on users when the refresh cycle runs. Disabled: the refresh cycle skips user settings; they are still applied at login, reconnect/unlock and a Workspace Refresh by the user. Requires AppventiX Agent 6.0 or higher, older agents always refresh user settings in the refresh cycle. |

![Refresh settings - User Settings](agent-settings-09.png)

**Refresh settings - AppGo**

| Setting | Description |
|---------|-------------|
| Enable user publishing refresh at logon | Enables or disables the processing of AppGo user publishing tasks at logon. Applications on a content store with pre-cache are still attached to the machine in the refresh cycle; the user gets the shortcuts when the publishing tasks are processed. |
| Enable user publishing refresh at reconnect and unlock | When enabled, user publishing tasks are refreshed at reconnect and unlock, so new applications are available for a user when they reconnect or unlock the session. |
| Refresh user publishing tasks for currently logged on users when the refresh cycle runs | By default user publishing is refreshed when the user logs in. When the refresh is invoked by the Management Console, Agent GUI or PowerShell, the publishing tasks for currently logged in users are executed; this can be disabled with this setting. This is one setting for App-V, MSIX and AppGo. |
| Remove packages from the cache that are no longer on the configured content store(s) (auto balance) | Cleans up the local copies of AppGo packages on the machine. These only exist with **Cache packages locally**, the package option **Cache locally** or Azure Blob storage. Disabled (default): a local copy stays on the machine when its package is removed from the content store. This is fine for non-persistent machines, where the image is rebuilt anyway. Enabled: during the refresh cycle the local copy of a package that is no longer on any configured content store is removed. Use this on persistent machines and laptops, where the cache would otherwise keep growing. A package that is attached (it is removed in a later cycle, after it is detached) and a copy that was not made by the agent are never removed. Nothing is removed when not every content store could be read completely in that cycle. This setting does not detach applications, and it does not remove a copy because the package is no longer published: as long as the package is on a content store the copy stays. The local copy of an older version without a publishing task is always removed once a higher version is cached, also when this setting is disabled. |
| Enable Draining of selected packages | You can select a package in the Management Console (package options) that should be removed from all machines. A drained AppGo package is detached when it is not in use, its local copy is removed and it is no longer cached or attached. When the package is in use this is tried again at the next refresh cycle, user refresh and logoff. |

![Refresh settings - AppGo](agent-settings-16.png)

**Refresh settings - Local Apps**

| Setting | Description |
|---------|-------------|
| Install applications for the user at logon | Enabled (default): the applications of the automatic installation tasks that are assigned to a user group of the user are installed when the user logs on. They are installed last, after Workspace Control and the App-V, MSIX and AppGo publishing, with their progress in the refresh progress window. |
| Install applications at a workspace refresh | Enabled (default): the same check runs when the user refreshes the workspace, so a new application or version is installed without a logoff. When the installation task names processes of the application and one of them is running, the user is asked to close the application or to postpone the installation. |
| Install machine scoped applications at machine start and when the refresh cycle runs | Enabled (default): the applications of the installation tasks with machine scope are installed in the cache management part of the refresh cycle: at machine start and whenever that part runs again (the timer with **Execute cache management**, a refresh from the Management Console or the Agent GUI). An application that is already on the machine is skipped. The task priority decides the order. Disabled: machine scoped installation tasks are not processed on the machines of this group. |
| Automatically uninstall applications that left the content store or have no installation task | Enabled (default): an application that the agent installed is uninstalled when its installer is removed from the content store, or when no installation task applies to the machine anymore. Nothing is uninstalled while a newer version of the application is in the content store (the newer version replaces it), or when the content store cannot be reached or read completely. Only applications that AppventiX installed itself are uninstalled. An application that was already on the machine is never removed. Disabled: applications stay on the machine. |

---

## Client Settings

With client settings you can configure the App-V and/or MSIX client. No GPOs are needed; the agent configures the settings for you. A single point of configuration.

| Setting | Description |
|---------|-------------|
| Enable App-V Client | The AppventiX agent will enable the App-V client for you. No need to enable the App-V client on the machines manually. |
| Skip App-V Client settings | When enabled, AppventiX does not configure App-V client settings. |
| App-V Cache Location | The location where the App-V cache is stored. |
| Enable Shared Content Store (SCS) mode | Configure if SCS mode should be enabled or disabled (enabled by default). The service configures SCS mode automatically when the service starts. Applies to App-V only. |
| Enable Dynamic Virtualization | Enabled by default. This feature integrates packages automatically with Internet Explorer and Windows Explorer (for plugins and context menus in Explorer). Turn this off if you want more isolation and control. Applies to App-V only. |
| Enable Package Scripts | Disabled by default. If enabled, the App-V client will allow the use of package scripts. Applies to App-V only. |
| Enable 8.3 name creation on App-V package drive | The App-V client requires 8.3 name creation to be enabled on the disk containing the packages. This option ensures it is enabled. |
| Enable Office365 integration with App-V packages | Enables virtual applications to be integrated with the installed Office 365 installation. Applies to App-V only. |
| Enable App-V Client auto cleanup | Sets the `AutoCleanupEnabled` setting of the App-V Client. Enabled: the App-V Client itself removes the packages that are no longer published to a user or to the machine, after a restart of the machine. This frees disk space in the App-V cache. Disabled (default): the App-V Client leaves those packages on the machine. Applies to App-V only. |
| Cache mode | Configure the desired cache mode. When SCS mode is enabled: **Mount all packages** will always mount (pre-cache) all packages. **Managed mode: Mount selected packages, use SCS mode for the rest** (recommended): configure which packages should be mounted in the console; for other packages SCS mode is used. **Use SCS mode only**: no packages will be mounted in the cache; every package uses SCS mode and reads content directly from the network share. When SCS mode is disabled: **Stream packages on demand**: packages are loaded in the cache when they are started. Applies to App-V only. |
| MSIX Default volume | The default volume where MSIX packages are stored (default `C:`). Applies to MSIX only. |
| Deployment mode | Choose **Side Load** or **Developer mode**. Side Load is needed to deploy MSIX packages, Developer mode allows advanced development features. This is now the default in Windows. Applies to MSIX only. |
| Microsoft Store updates | Choose **Disable Microsoft Store updates (recommended when using FSlogix)**, **Enable Microsoft Store updates** or **Do not configure the Microsoft Store update setting**. Applies to MSIX only. |
| Skip MSIX Client settings | When enabled, AppventiX does not configure MSIX client settings. Applies to MSIX only. |

**Client Settings - MSIX**

![Client Settings - MSIX](agent-settings-10.png)

**Client Settings - App-V**

![Client Settings - App-V](agent-settings-11.png)

---

## Inventory and Report Settings

On the **Inventory & Report** tab you can configure the real-time inventory settings:

| Setting | Description |
|---------|-------------|
| Enable real-time inventory | Real-time inventory machines using the buttons in the Machines and Inventory page. Please note that agents need modify permissions to the inventory folder. |
| Inventory location | The base folder for the inventory. Agents write the inventory to the **Inventory** subfolder of this location. Please note the agent needs modify permissions to that folder. |

By default the inventory data is stored on the configuration store. By changing the inventory location you can determine a different location for these files. Please note that the machines need write permissions to the inventory location to be able to save the inventory data. The configuration store only needs read permissions.

On this tab you can also enable the reporting feature in the Report settings:

| Setting | Description |
|---------|-------------|
| Enable application usage report^1^ | When enabled the agent tracks which applications the user starts. The report can be viewed with the Report button in the Management Console. The agent needs modify permissions to the report location. |
| Enable AppventiX agent event report^2^ | When enabled the agent collects events from the AppventiX Agent eventlog and uploads them to the report location. The report can be viewed with the Report button in the Management Console. |
| Report location | The base folder for the report data, by default the same location as the inventory. Agents write the reports to the **Report** subfolder of this location. The agent needs modify permissions to that folder. |
| Upload interval (in minutes) | The interval in minutes at which the agent uploads the locally collected report to the report location. The report is also uploaded when the workspace is refreshed. |
| Include all applications in the report | Only configurable when ^1^ is enabled. By default only App-V and MSIX managed applications are tracked. When enabled, all applications started by interactive users are reported. |
| Anonymize usernames in the application report | Only configurable when ^1^ is enabled. When enabled, usernames are replaced by an anonymous value. The report then shows usage per anonymous user and can never be traced back to a person. |
| Event level | Only configurable when ^2^ is enabled. Which event levels the agent collects for the event report. Default is errors only. Including information events collects a lot of data and is only recommended for troubleshooting. |
| Enable installed applications report | When enabled the agent reports which applications are installed on the machine. The report **Installed applications** (Report button in the Management Console) then shows on which machines an application is installed. The agent writes the list after an installation and at least once a day. |
| Include | **Installed by AppventiX only**: the applications the agent installed with an installation task. **All installed applications**: every application in the installed programs list of Windows, with a mark on the ones AppventiX installed. |

For the reports in the Management Console, see [Application Reports](../application-reports/index.md).

![Inventory Settings](agent-settings-12.png)
---

## Advanced Settings

Only change advanced settings when you have a special use case for them.

| Setting | Description |
|---------|-------------|
| Exclude the following directory names from the configured content store(s) during package pre-caching | A list of folder names skipped by the agent when performing pre-cache or balance cache procedures. By default, folders containing "backup" and "dfsrprivate" are excluded. The list is separated with a semicolon (;). |
| Wait time before executing user publishing tasks | Normally not needed, but here you can configure a specific timeout after a user login before the user publishing tasks are executed. |
| Boot time value | The time the service detects that the machine has just rebooted and machine start-up actions are executed. Default is 900 seconds. Increase this value if your machines have a very long start-up time. |
| Enable staged package load procedure | In some cases when many packages are loaded in the cache at the same time, the App-V client does not load some packages correctly. When this feature is enabled, packages are loaded using an interval to prevent this issue. |
| Enable App-V cache validation after loading packages | Validates the App-V cache and reloads packages that are not loaded correctly. This feature ensures the App-V cache is always healthy. |
| Show save package data progress at logoff | When a user logs off, the package data is saved. This provides a status window to the user. It only takes milliseconds, so this option is usually not needed. |
| Agent content cache location | For the pre-cache and balance cache methods, the content store is scanned for changes. The content cache keeps a cache of the content on the share(s) so the number of reads is reduced. In non-persistent scenarios this location can be configured to a persistent drive like `D:\AppVentiXCache`. |
| Max concurrent registrations (default 6) | The number of parallel MSIX registrations at the same time (throttling). Can be increased when using fast network/storage resources and reduced when having lower resources. |
| Restart explorer to refresh taskbar icons | In profile container scenarios with dynamic delivery (no pre-caching), pinned taskbar icons may appear transparent. This setting restarts Explorer once after login to refresh the icons on the taskbar. |
| Wrapper wait time (for launching remote apps) | Maximum time the AppventiX Wrapper waits for the App-V or MSIX package to be published or registered for the user before it shows an error. Default 300 seconds (range 30 to 1800). |
| Allow only local administrators to access the AppventiX Agent GUI | Prevents non-admin users from launching the agent GUI. |
| Skip publishing tasks and user settings for members of the following user groups | Multiple groups can be configured (Domain Admins is added by default but can be removed). Users who are members of one of these groups will be skipped from user settings and publishing tasks. |

**Advanced Settings - MSIX**

![Advanced Settings - MSIX](agent-settings-13.png)

**Advanced Settings - App-V**

![Advanced Settings - App-V](agent-settings-14.png)