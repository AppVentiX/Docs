# HowTo: Remove User Settings with PowerShell

This guide shows how to remove User Settings, their user group assignments and their folders with the AppventiX PowerShell module.

## Overview

| Task | Command | What is kept |
|------|---------|--------------|
| Remove a User Setting | `Remove-AppVentiXUserSetting` | The user groups, the folder and linked shortcuts |
| Only unassign it from a user group | `Remove-AppVentiXUserSettingsAssignment` | The User Setting and the user group |
| Remove a folder | `Remove-AppVentiXUserSettingFolder` | The User Settings in the folder |

!!! warning
    A removed User Setting cannot be restored by the module. To stop applying it for now and keep its configuration and assignments, use `Disable-AppVentiXUserSetting` instead.

!!! note "About the examples"
    The names of User Settings, groups and folders are placeholders. Replace them with the values from your own environment.

## Prerequisites

- AppventiX PowerShell module version 2026.1201.1700 or later
- A valid AppventiX license
- Write access to the AppventiX Configuration Store

```powershell
Import-Module AppVentiX

# Optional: select the site to work in, when you have more than one
Get-AppVentiXSite
Set-AppVentiXSite -Name 'Test'
```

## Remove a User Setting

### Step 1: Find the User Setting

```powershell
$settings = Get-AppVentiXUserSettings -FriendlyName 'Test*'
$settings | Select-Object FriendlyName, Type, Id, Enabled
```

Check the list before you continue. Everything in it will be removed.

### Step 2: Preview

```powershell
$settings | Remove-AppVentiXUserSetting -WhatIf
```

### Step 3: Remove

```powershell
$settings | Remove-AppVentiXUserSetting
```

You are asked to confirm each User Setting. Its place in a User Setting folder is removed as well.

### User Settings that are still in use

A User Setting is not removed, and an error tells you why, when it:

- is assigned to one or more user groups
- is linked to a shortcut as prelaunch or postlaunch setting
- is an External Tasks User Setting with inline scripts

```
User Setting 'DemoExternalTasks' [3984aaf4-195c-4b57-89d2-f316cb274f3e] was not removed: assigned to
'Finance'; contains 2 inline script(s). Use -Force to remove it anyway.
```

Use `-Force` to remove it anyway. Its assignments and links are removed too, and inline scripts are deleted with it. Preview this first, the result shows the assignments, links and inline scripts of each User Setting:

```powershell
$settings | Remove-AppVentiXUserSetting -Force -WhatIf
$settings | Remove-AppVentiXUserSetting -Force
```

!!! warning
    `-Force` also skips the confirmation. Add `-Confirm` if you still want to be asked for each User Setting:

    ```powershell
    $settings | Remove-AppVentiXUserSetting -Force -Confirm
    ```

## Only remove an assignment

**Scenario:** the Finance group no longer needs the **P: Projects** drive, but other groups still use it.

```powershell
$projects = Get-AppVentiXUserSettings -Type DriveMapping -FriendlyName 'P: Projects'

Remove-AppVentiXUserSettingsAssignment -Id $projects.Id -ADGroup 'Finance'
```

Remove the assignments to all user groups:

```powershell
Remove-AppVentiXUserSettingsAssignment -Id $projects.Id -All
```

- The group can be an Active Directory group, an Entra ID group or `Everyone`.
- The domain can be left out. When the name matches groups in more than one domain, an error is returned. Include the domain in that case, for example `DOMAIN.LOCAL\Finance`.
- This command does not ask for confirmation by default. Use `-WhatIf` to preview it.

## Remove a folder

Remove an empty folder:

```powershell
Remove-AppVentiXUserSettingFolder -FolderName 'Applications\Browsers'
```

A folder with subfolders or User Settings returns an error. Use `-Force` to remove the folder and its subfolders. The User Settings are kept, and are no longer in a folder:

```powershell
Remove-AppVentiXUserSettingFolder -FolderName 'Applications' -Force -WhatIf
Remove-AppVentiXUserSettingFolder -FolderName 'Applications' -Force
```

## Good to know

- Each change is recorded in the audit trail.
- Assignments, links and the folder placement are removed first, the User Setting last. If a step fails, the User Setting still exists and you can run the command again.
- Do not edit the same User Setting in the Management Console at the same time. Saving it there can create it again.

## Related

- [Organize User Settings in Folders with PowerShell](Organize-user-settings-in-folders.md)
- [Configure Prelaunch and Postlaunch Settings with PowerShell](Configure-prelaunch-and-postlaunch-settings.md)
- [Manage External Tasks with PowerShell](Manage-external-tasks-with-PowerShell.md)
- [User Settings Reference](../admin-guide/user-settings-detailed/index.md)
