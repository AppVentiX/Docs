# Workspace Control - User Settings Reference

The User Settings module supports the following setting types:

* [Drive Mapping](#drive-mapping)
* [Environment Variables](#environment-variables)
* [External Tasks](#external-tasks)
* [File Type Association](#file-type-association)
* [Files and Folders](#files-and-folders)
* [Group Policy](#group-policy)
* [Printer Mapping](#printer-mapping)
* [Registry Settings](#registry-settings)
* [Shortcuts](#shortcuts)

See also [Assignment](#assignment) and [Folders](#folders).

Navigate to the **User Settings** tab and click **Create User Setting**.

![Create User Setting](user-settings-detailed-01.png)

The **Create New User Setting** window will open. Select the setting type you want to configure.

![Select User Setting](user-settings-detailed-02.png)

All setting types share the following common fields:

* **Name** - The name of the User Setting. This is a mandatory field.
* **Description** - An optional description for additional context.
* **Execution Order** - Controls the order in which settings are applied. A lower number runs earlier, for example 1 runs before 100. The range is 0 to 999 and the default is 100.
* **Enabled** - When cleared, the agents skip this user setting and remove what it applied earlier, as if it was not assigned. The assignments are kept. See [Enable and disable](#enable-and-disable).

![User Setting Fields](user-settings-detailed-03.png)

All setting types (except **File Type Association**) include a **Filters** tab. Here you can configure which Machine Groups a setting applies to. By default **All Machine Groups** is selected, which you can change as needed.

The **Filters** tab has more options:

* **Excluded User Groups** - Add the user groups the setting must **not** be applied to.
* **Reusable Filters** - Add [reusable filters](../user-settings-filters/index.md) and choose in **Execute this usersetting when** whether the setting runs when **one of the following filters matches** or only when **none of the following filters match**. For example, the second option applies a setting everywhere except on the machines of a filter. Use **Manage Filters** to create or change filters.
* **Execution Settings** - Choose when the setting is applied: **Apply at login** (on by default), **Apply at manual refresh** and **Apply at reconnect and unlock**.

![User Setting Filters](user-settings-detailed-04.png)

## Drive Mapping

Drive Mapping lets you map network shares to a drive letter, or control what happens with a specific drive letter.

Drive Mapping specific settings:

* **Drive Letter** - The drive letter you want to configure.
* **Network Path** - Path to the network share to bind to the drive letter.
* **Label** - An optional label to assign to the drive.
* Options:
    - **Do not execute drive mapping** - Use this if you only want to set a label for a drive letter without mapping a share. Select the drive letter, fill in the label, and save.
    - **Hide drive** - Hides the specified drive letter. For example, to hide the D: drive, select "D:", check this option, and save.

![Drive Mapping](user-settings-detailed-05.png)

When done, click **Save**.

If not all Machine Groups have User Settings enabled yet, you may see a warning. Click **Yes** to continue. You can enable User Settings on other Machine Groups later when you are ready to promote settings to your production environment.

![Warning Message](user-settings-detailed-06.png)

Click **Ok** on the Success popup message to continue.

## Environment Variables

Environment Variables lets you create new user environment variables, replace existing ones, or append data to existing variables.

Environment Variables specific settings:

* **Variable Name** - The name of the environment variable.
* **Value** - The value to assign to the variable.
* **Append to existing** - When enabled, the value is appended to an existing variable rather than replacing it. Useful for adding entries to `%PATH%`, for example.
* **Scope** - **User** or **System**.

![Environment Variables](user-settings-detailed-07.png)

## External Tasks

External Tasks lets you execute applications and scripts, for example to launch an intranet site or run a hidden script at the user's logon.

Four task types are available:

* **Execute process** - Launch an executable. By default, pre-filled with the Microsoft Edge path, which you can change as needed.
* **Execute PowerShell Script File** - Pre-filled to run a PowerShell script file.
* **Execute CMD Script File** - Pre-filled to run a `.cmd` or `.bat` file.
* **Execute Inline Script** - Add scripts directly in AppventiX, no file share required. Inline PowerShell and CMD scripts run through the AppventiX Script Host. They keep working when PowerShell is blocked for users by AppLocker.

![External Task Types](user-settings-detailed-08.png)

* Use **Remove Task** to remove a selected task from the list.
* Check **Run Once** to execute the setting only once per user.
* Click the **Reset Run Once** button to re-apply a Run Once task.
* Check the **Execute as SYSTEM** checkbox to run the task in the SYSTEM context.

!!! note
    You do not have to wrap the path in double quotes, just enter the path and executable as is.

!!! warning
    Be very careful with the **Execute as SYSTEM** option. When enabled, all tasks in this user setting are executed at the machine level.

    **Execute as SYSTEM** is only available for Inline Script tasks. Other task types are not available due to security restrictions.

    ![Execute as system](user-settings-detailed.png)

Each entry can be edited after it is added. For example, to use **pwsh.exe** instead of **powershell.exe**, set the executable to:

```
C:\Program Files\PowerShell\7\pwsh.exe
```

If the `-File` parameter does not work, for example when AppLocker is in use or you need to pass parameters, use `-Command` instead:

```
-NonInteractive -Command "& '\\fileserver.domain.local\share$\Scripts\Start-ThisScript.ps1' -Param1 Value1 -Param2 Value2 -EnableLogging"
```

To run the script or executable hidden, check the **Run Hidden** column. Use the **Timeout** field to set the maximum allowed run time in seconds. If the process is still running when the timeout expires, it will be terminated. Make sure the timeout is set to at least the expected run time of your script.

With **Wait for Completion** enabled, the agent waits for the script to finish before continuing. When disabled, the script is started and execution continues immediately. This applies to scripts only. The **Signed** column shows whether an inline PowerShell script carries an Authenticode signature. To sign it, open the script editor and click **Sign**.

![External Tasks](user-settings-detailed-09.png)

!!! note
    Scripts within the same User Setting are executed sequentially, from top to bottom. User Settings with the same Execution Order number are executed simultaneously.

With the fourth type **Execute Inline Script**, you can add scripts directly in AppventiX without needing a file share. Use the edit button on the row to change the script. Inline PowerShell and CMD scripts run through the AppventiX Script Host, so they keep working when AppLocker blocks PowerShell for your users.

![External Tasks](user-settings-detailed-10.png)

### Execute as SYSTEM

External tasks executed under system cannot interact with the user's desktop and run hidden.
When a task runs as SYSTEM, the APPVENTIX_* variables carry the identity of the user whose logon or refresh triggered the setting, so a SYSTEM-context task can still act on behalf of that user.

The variables the agent sets

| Variable | Value |
|---|---|
| APPVENTIX_USERNAME | sAMAccountName, e.g. jdoe |
| APPVENTIX_USERDOMAIN | NetBIOS domain, e.g. CONTOSO |
| APPVENTIX_USERACCOUNT | DOMAIN\user as one string |
| APPVENTIX_USERSID | the user's SID |
| APPVENTIX_USERUPN | the UPN, e.g. jdoe@contoso.com |
| APPVENTIX_SESSIONID | the RDS/console session ID |
| APPVENTIX_USERPROFILE | the profile folder from the ProfileList registry key, e.g. C:\Users\jdoe |

Two ways to use them:

In the task's executable path and arguments as %APPVENTIX_...%. The agent expands these tokens itself before starting the process, so they work even for plain Process tasks.

Inside the script as regular environment variables, because the agent also puts them in the child process environment.

Inline scripts are not token-expanded, so this is the way to use them there:
In a CMD script the same values are available as %APPVENTIX_USERNAME% and so on, since cmd.exe expands them from the environment.

Typical uses

Writing into the user's registry hive via HKEY_USERS\<SID>, which SYSTEM can do while the user is logged on.
Creating or repairing folders and files in the user's profile that need elevated rights.
Machine-level actions keyed to the user, such as granting a local group membership, adding a firewall rule or setting up a per-user scheduled task.
Logging or reporting which user triggered a machine-side action.


## File Type Association

File Type Association lets you configure which application opens a specific file extension.

This setting type works differently from the others. File Type Associations are packaged as an MSIX package. Click **Create Package** to start.

![File Type Association](user-settings-detailed-11.png)

If you have multiple content stores configured, select the location where the package should be created and click **Continue**.

![Select content store](user-settings-detailed-12.png)

Enter a name for the package in the **Package name** field. Make sure the name does not contain spaces. Optionally change the version at **Package version**. Click on the **Create new shortcut** menu item and choose **Executable**.

![Enter Package Name](user-settings-detailed-13.png)

Give the application (shortcut) a name at **Shortcut Name** and select **Hide from startmenu** if you don't want to show this shortcut in the Startmenu.
Select the **Executable Location**, provide a **Working Directory** if you need to change the default. And optionally add **Arguments**.
Click **Save Shortcut** to save the shortcut.

![Executable Location](user-settings-detailed-14.png)

Click the **Manage Content** button. A new column will appear where you can click the **File Associations** button.

![Manage Content](user-settings-detailed-15.png)

Select the application in the left column and click **Add FTA** under **File Type Associations**.

Provide an **Association Name** (No spaces allowed only the following characters _, -,  a-z,  A-Z or 0-9) and leave the **Executable** on the default value of **"PsfLauncher64.exe"**. Add the file type associations you need and finally click **Save FTA**. When finished, click **Close**.

![File Type Associations](user-settings-detailed-16.png)

When you have added your FTA details, click the **Save Package** button in the toolbar.

![Save Package](user-settings-detailed-17.png)

All MSIX packages must be signed. Select the code signing certificate to use. If you only have one, it will already be selected. When finished, click **Continue**.

![Select Code Sign Certificate](user-settings-detailed-18.png)

Finally, choose one of two options:

* **Publish Now** - Create a publishing rule to publish the package directly to your users.
* **Close** - Save the package without publishing, to publish it later.

![Publish or Close](user-settings-detailed-19.png)

## Files and Folders

Files and Folders lets you copy or delete one or more files and folders.

You can add one or more actions, and for each action choose either **Copy** or **Delete**. As a best practice, keep Copy and Delete actions in separate User Settings. The **Run Once** option is also available here.

For Copy actions, specify a **Source Path or File** and a **Destination Path or File**. You can choose to always overwrite the destination, or only when the source file is newer.

![Copy Files and Folders](user-settings-detailed-20.png)

When **Delete** is selected, only a single field is shown to enter the path or file to delete.

![Delete Files and Folders](user-settings-detailed-21.png)

## Group Policy

Group Policy lets you apply Group Policy settings to your users and assign policy sets to all users or to specific groups.

To get started, click **Browse** and select an ADMX file. Make sure the corresponding ADML file is in the same folder or in a language subfolder. The selected ADMX file will be uploaded to the content store. For subsequent policies from the same ADMX file, you can select it from the existing ADMX list.

!!! tip
    You can find the Windows ADMX/ADML files in the following locations:
>
> * `C:\Windows\PolicyDefinitions`
> * `\\<domain.local>\SYSVOL\<domain.local>\Policies\PolicyDefinitions`

![Add ADMX Policy](user-settings-detailed-22.png)

!!! note
    Only settings from one ADMX file can be configured per Group Policy User Setting.

Once an ADMX file is selected, use the search bar to filter settings by keyword. Check **Show only configured settings** to display only settings that have been enabled or disabled. Use the **Show** dropdown to switch between User, Machine, or Both policy scopes.

When changing a policy setting, click **Apply** to apply the change, then click **Save** when you are done.

![Group Policy](user-settings-detailed-23.png)

!!! note
    Machine level policies are not applied before the user logs in. They are applied during login, in the user's context.

## Printer Mapping

Printer Mapping lets you assign printers to your users.

Enter the print server FQDN and printer share in the **Printer Path** field. If your account has access to the printer share, the printer details will be automatically fetched and filled in the **Printer Details** field.

To set the printer as the default for your users, check the **Set as default printer** checkbox.

Check **Connect printer in the background** (Fast Connect) so the processing of the user setting does not wait for this printer to connect. A slow or unreachable print server then does not delay the logon or refresh. The printer can appear a short time after the refresh has completed, and **Set as default printer** is applied once the background connection is done. Printers linked to a shortcut (prelaunch) are always connected before the application starts.

![Printer Mapping](user-settings-detailed-24.png)

## Registry Settings

Registry Settings lets you create, edit, or delete registry keys and values. You can add entries manually, import a `.reg` file, or start from a set of default values.

* Click **Add Entry** to add a new entry.
* Click **Remove Entry** to remove a selected entry.
* Click **Import .reg File** to import from a `.reg` file.
* Click **Add Folder Redirection Keys** to add common folder redirection registry keys.

For each entry you have the following options:

* **Root Key** - _HKEY_CURRENT_USER_ or _HKEY_LOCAL_MACHINE_
* **Registry Key** - The path of the registry location.
* **Value Name** - The name of the registry value.
* **Value Data** - The data to store in the registry value.
* **Type** - _REG_SZ_, _REG_EXPAND_SZ_, _REG_DWORD_, _REG_QWORD_, _REG_BINARY_, or _REG_MULTI_SZ_
* **Action** - _Set_ to create or replace a value, _Remove_ to delete it.

![Registry Settings](user-settings-detailed-25.png)

!!! note
    If **Value Name** is left empty, the entire registry key will be created or removed.

### Run Once

Check **Run Once** to apply the registry entries of this user setting only once per user. What the user or the application changes afterwards is kept. This needs agent 6.0 or later: older agents apply the entries at every logon.

Click **Reset Run Once** to clear the "already run" marker. The setting is then applied again on the next agent refresh for every assigned user and machine. Use this after you change a setting that was previously marked Run Once.

### Treeview

To create and edit registry keys and values in a RegEdit-style tree view, click the **Modify entries using treeview**.

![Treeview](user-settings-detailed-40.png)

You can now edit the items you like, wen finished click **Apply and Close** in the top left.

![Apply and Close](user-settings-detailed-41.png)

## Shortcuts

Shortcuts supports two options for creating shortcuts for your users:

* **Managed Shortcuts** - Shortcuts that point to local or network executables and files, added to the Start menu or desktop.
* **MSIX** - Shortcuts packaged as an MSIX package, which can then be published to your users. Include executables, scripts, and files inside the package, or link to websites and network resources.

### Managed Shortcuts

Managed Shortcuts lets you add or remove shortcuts in the Start menu or on the desktop. Click **Add Shortcut** to add a new entry. Select an entry and click **Remove Shortcut** to remove it.

For each entry you have the following options:

* **Click to change** - Change the icon for the selected entry. You can select an icon from an `.exe`, `.ico`, `.png`, or `.jpg` file.
* **Shortcut name** - The name of the shortcut in the Start menu and on the desktop. Use `Folder\Name` to place it in a Start menu subfolder, for example `Office Tools\Application`. The desktop shortcut gets the name without the folder.
* **Executable or File** - The target of your shortcut.
* **Argument(s)** - Optional arguments for the executable.
* **Start Menu** - Place the shortcut in the Start Menu of the user. Clear it for a shortcut that is only placed on the desktop. This needs agent 6.0: older agents always create the Start Menu shortcut.
* **Desktop** - Check this to also add the shortcut to the desktop.
* **Working Dir** - Optional working directory for the shortcut.

![Native Shortcuts](user-settings-detailed-26.png)

Select **Only create a shortcut when its local target exists on the machine** to apply a check to every shortcut in this user setting. The agent checks each shortcut at logon and refresh. When the target is not found on a local drive of the machine, the shortcut is not created. An existing one (for example from a logon on another machine) is removed, together with its file type associations. Targets on a network share and targets without a full path, such as `notepad.exe` or a web address, are not checked and always get their shortcut.

If a shortcut has both **Start Menu** and **Desktop** switched off, it is not placed for the users. A shortcut that was placed for a user before is removed at the next logon or refresh.

#### Create managed shortcuts from a package

To get a **Shortcuts** user setting that is already filled in, right-click a package in App Delivery and choose **Create managed shortcuts**. See [Convert and edit packages](../package-editors/index.md).

The shortcuts of the package are then in the user setting. Select **Do not create shortcuts** for the package itself, otherwise users get duplicated shortcuts in their Start menu.

### MSIX Shortcuts

To create an MSIX shortcut, click **Create Package**. The current window will close and a new window will open where you can select the content store where the package will be created.

![Select content store for MSIX Shortcuts](user-settings-detailed-27.png)

In the next screen, provide a name for the package. Optionally uncheck **Enable Registry Virtualization** and **Enable File System Virtualization**. Click **Create new Shortcut** and select your shortcut target. In this example we are using an **Executable**.

![Create MSIX Shortcut](user-settings-detailed-28.png)

Fill in the shortcut details. Enter a **Shortcut Name** and optionally a Start menu folder name. Select the executable by browsing or entering the path in the **Executable Location** field. Optionally add arguments. When finished, click **Save Shortcut**.

![Enter shortcut details](user-settings-detailed-29.png)

!!! note
    The package name cannot contain spaces.

You can add more shortcuts or other shortcut types as needed. When finished, click **Save Package**.

![Save package](user-settings-detailed-30.png)

All MSIX packages must be signed. Select the code signing certificate to use. If you only have one, it will already be selected. When finished, click **Continue**.

![Select Code Sign Certificate](user-settings-detailed-31.png)

Finally, choose one of two options:

* **Publish Now** - Create a publishing rule to publish the package directly to your users.
* **Close** - Save the package without publishing, to publish it later.

![Close or Publish Shortcut](user-settings-detailed-32.png)

## Enable and disable

You can switch a user setting off and on without touching its assignments. Right-click the user setting and choose **Disable User Setting** or **Enable User Setting**, or use the **Enabled** check box in the user setting. While a user setting is disabled, the agents skip it and remove what it applied earlier, as if it was not assigned. The grid shows a tooltip "This user setting is disabled: the agents skip it." Use **Show hidden columns** in the ribbon to see the **Enabled** and **Filtered** columns.

## Assignment

Once your User Settings are created, you can assign them to your users. Settings can be assigned to _Everyone_, a _group_, or an individual _user_. **Everyone** is added by default and cannot be removed. To add a group or user, click **Add User or Group** in the toolbar. The selected object will appear in the **User Group Assignments** pane.

![Add User or Group](user-settings-detailed-33.png)

Select one or more items and drag them to the group you want to assign them to.

![Drag objects to group assignment](user-settings-detailed-34.png)

Confirm the changes by clicking **Yes**, or click **No** to cancel.

![Confirm changes](user-settings-detailed-35.png)

All your assignments are visible in the **User Group Assignments** pane.

![User Group Assignments](user-settings-detailed-36.png)

You can also manage the assignments from the user setting itself. Open the user setting and go to the **Assignments** tab. It lists the user groups the user setting is applied to. Use **Add** and **Remove** to change the list. Changes are saved together with the user setting.

## Folders

Over time your list of User Settings can grow. To keep things organized, you can group settings into folders. Select one or more items, right-click, and choose **Create Folder & Move Selected** from the context menu.

![Create Folders](user-settings-detailed-37.png)

Enter a name for the folder and click **OK**.

![Enter Folder Name](user-settings-detailed-38.png)

The selected items are moved to the newly created folder.

![Move Item](user-settings-detailed-39.png)

To import user settings into a folder, see [Import User Settings](../user-settings-import-export/index.md#import-user-settings).
