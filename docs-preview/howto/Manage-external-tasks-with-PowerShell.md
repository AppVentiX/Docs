# HowTo: Manage External Tasks with PowerShell

External Tasks run applications and scripts for the user, for example to open an intranet site or run a logon script. This guide shows how to create and change External Tasks User Settings with the AppventiX PowerShell module.

## Overview

| Task | Command |
|------|---------|
| Create External Tasks | `New-AppVentiXExternalTasksUserSetting` |
| Change options, or add, change and remove tasks | `Set-AppVentiXExternalTasksUserSetting` |
| Find a User Setting and its tasks | `Get-AppVentiXUserSettings` |
| Assign it to a user group | `Set-AppVentiXUserSettingsAssignment` |

One External Tasks User Setting holds one or more tasks, which run from top to bottom.

!!! warning "Inline scripts"
    Inline scripts, and the option **Execute as SYSTEM** that belongs to them, can only be managed in the Management Console. You can change the other tasks and options of a User Setting that contains inline scripts. The scripts themselves are kept as they are.

!!! note "About the examples"
    Server names, shares, groups and paths are placeholders. Replace them with the values from your own environment.

## Prerequisites

- AppventiX PowerShell module version 2026.1201.1700 or later
- A valid AppventiX license
- Write access to the AppventiX Configuration Store
- User Settings enabled in the [Agent Settings](../admin-guide/agent-settings/index.md) of the machine groups

```powershell
Import-Module AppVentiX

# Optional: select the site to work in, when you have more than one
Get-AppVentiXSite
Set-AppVentiXSite -Name 'Test'
```

## Task types

| `ScriptType` | Task type in the Management Console |
|--------------|---------------------------|
| `Process` (default) | Execute process |
| `PS1File` | Execute PowerShell Script File |
| `CMDFile` | Execute CMD Script File |

Each task is a hashtable with these keys:

| Key | Purpose | Default for `Process` | Default for script files |
|-----|---------|-----------------------|--------------------------|
| `ExecutablePath` | Executable to run | none | none |
| `Arguments` | Command line arguments | empty | empty |
| `ScriptPath` | Path of the script. Fills in `ExecutablePath` and `Arguments` for you. | not available | none |
| `RunHidden` | Run without a visible window | `$false` | `$true` |
| `WaitForCompletion` | Wait for the task to finish | `$false` | `$true` |
| `TimeoutSeconds` | Timeout in seconds | `0` | `60` |

A script file needs either `ScriptPath`, or `ExecutablePath` with `Arguments`. You cannot combine them.

## Example 1: Open the intranet at login

**Scenario:** the intranet should open in Edge when users log on.

```powershell
$intranet = New-AppVentiXExternalTasksUserSetting -FriendlyName 'Open intranet' `
    -ExternalTasks @(
        @{
            ExecutablePath = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
            Arguments      = 'https://intranet.domain.local'
        }
    )

Set-AppVentiXUserSettingsAssignment -Id $intranet.Id -ADGroup 'Everyone' -Type ExternalTasks
```

By default the tasks only run at login. Use `-ProcessAtRefresh $true` or `-ProcessAtReconnectAndUnlock $true` to run them at those moments too.

## Example 2: Run logon scripts once

**Scenario:** two existing scripts prepare the profile of a new user. They should run hidden, one after the other, and only once per user.

```powershell
$logon = New-AppVentiXExternalTasksUserSetting -FriendlyName 'Profile preparation' -RunOnce $true `
    -ExternalTasks @(
        @{ ScriptType = 'PS1File'; ScriptPath = '\\fileserver.domain.local\Scripts$\prepare.ps1'; TimeoutSeconds = 120 }
        @{ ScriptType = 'CMDFile'; ScriptPath = '\\fileserver.domain.local\Scripts$\prepare.cmd' }
    )
```

`ScriptPath` runs a PowerShell script with Windows PowerShell and `-ExecutionPolicy Bypass`.

!!! note
    **Reset Run Once** is only available in the Management Console.

## Example 3: Use PowerShell 7 or script parameters

**Scenario:** a script needs PowerShell 7 and a parameter. Use `ExecutablePath` and `Arguments` instead of `ScriptPath`:

```powershell
$ps7 = New-AppVentiXExternalTasksUserSetting -FriendlyName 'Logon script (PowerShell 7)' `
    -ExternalTasks @(
        @{
            ScriptType     = 'PS1File'
            ExecutablePath = 'C:\Program Files\PowerShell\7\pwsh.exe'
            Arguments      = '-File "\\fileserver.domain.local\Scripts$\logon.ps1" -Department Finance'
        }
    )
```

## Change existing tasks

### Step 1: Show the tasks and their position

Tasks are selected by their position in the list. The first task is 1.

```powershell
$setting = Get-AppVentiXUserSettings -Type ExternalTasks -FriendlyName 'DemoExternalTasks'

$index = 0
$setting.Settings.ExternalTasks.ExternalTask | ForEach-Object {
    $index++
    [PSCustomObject]@{
        Index          = $index
        ScriptType     = $_.ScriptType
        ExecutablePath = $_.ExecutablePath
        TimeoutSeconds = $_.TimeoutSeconds
    }
} | Format-Table -AutoSize
```

```
Index ScriptType ExecutablePath                                               TimeoutSeconds
----- ---------- --------------                                               --------------
    1 Process    C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe 0
    2 PS1File    C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe    60
    3 CMDFile    c:\windows\system32\cmd.exe                                  60
    4 PS1        Click edit to modify the script                              60
    5 CMD        Click edit to modify the script                              60
```

Tasks 4 and 5 (`PS1` and `CMD`) are inline scripts.

### Step 2: Preview the change

Add `-WhatIf` to check a change without saving it:

```powershell
$setting | Set-AppVentiXExternalTasksUserSetting -UpdateTasks @{ Index = 2; TimeoutSeconds = 120 } -WhatIf
```

### Step 3: Make the change

Change a task. Only the keys you specify are changed:

```powershell
$setting | Set-AppVentiXExternalTasksUserSetting -UpdateTasks @{ Index = 2; TimeoutSeconds = 120 }
```

Remove a task and add another one to the end of the list:

```powershell
$setting | Set-AppVentiXExternalTasksUserSetting -RemoveTaskIndex 1 -AddTasks @(
    @{ ScriptType = 'PS1File'; ScriptPath = '\\fileserver.domain.local\Scripts$\logon.ps1' }
)
```

Change the options of the User Setting:

```powershell
$setting | Set-AppVentiXExternalTasksUserSetting -Description 'Logon tasks' -ExecutionOrder 200 -RunOnce $true
```

## Good to know

- Positions refer to the list before the change. After you remove a task, show the list again before the next change.
- Nothing is saved when one of the changes in a command is invalid.
- At least one task must remain.
- New tasks are added to the end. To change the order, use the Management Console.
- A machine group name that does not exist returns an error.
- Use `Enable-AppVentiXUserSetting` and `Disable-AppVentiXUserSetting` to enable or disable the User Setting.

## Troubleshooting

| Message | Solution |
|---------|----------|
| `Task 4 is an inline script. Inline scripts can only be managed in AppVentiX Central View.` | Change the inline script in the Management Console, or select another position. |
| `Specify ScriptPath, or ExecutablePath and Arguments, not both.` | Remove `ScriptPath`, or remove the other two keys. |
| `ScriptPath can only be used with ScriptType PS1File or CMDFile.` | Add the `ScriptType`, or use `ExecutablePath` for a process. |

## Related

- [Create Common User Settings with PowerShell](Create-user-settings-with-PowerShell.md)
- [Remove User Settings with PowerShell](Remove-user-settings-with-PowerShell.md)
- [External Tasks in the User Settings Reference](../admin-guide/user-settings-detailed/index.md#external-tasks)
