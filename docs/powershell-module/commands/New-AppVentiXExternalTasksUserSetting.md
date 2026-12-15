---
category: user-settings
category_title: User Settings Commands
document type: cmdlet
external help file: AppVentiX-Help.xml
HelpUri: ''
Locale: en-US
Module Name: AppVentiX
module_version: 2026.1215.1700
ms.date: 12-15-2026
PlatyPS schema version: 2024-05-01
title: New-AppVentiXExternalTasksUserSetting
---

# New-AppVentiXExternalTasksUserSetting

## SYNOPSIS

Creates an AppVentiX External Tasks UserSetting.

## SYNTAX

### __AllParameterSets

```
New-AppVentiXExternalTasksUserSetting [-FriendlyName] <string> [[-Description] <string>]
 [[-ExecutionOrder] <int>] [[-Enabled] <bool>] [[-ProcessAtLogin] <bool>]
 [[-ProcessAtRefresh] <bool>] [[-ProcessAtReconnectAndUnlock] <bool>]
 [[-MachineGroupFriendlyName] <string[]>] [[-Filter] <string[]>] [[-FilterMode] <string>]
 [[-ExcludedUserGroup] <string[]>] [[-ExcludedEntraIDGroup] <string[]>]
 [-ExternalTasks] <hashtable[]> [[-RunOnce] <bool>] [[-ConfigShare] <string>] [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Builds and saves an AppVentiX UserSetting XML file of type ExternalTasks with one or more tasks:
a process, a PowerShell script file or a CMD script file.
Tasks are written in the given order.
Inline scripts, and the option to execute them as SYSTEM, can only be managed in AppVentiX Central View.

## EXAMPLES

### EXAMPLE 1

New-AppVentiXExternalTasksUserSetting -FriendlyName "Start Edge" -ExternalTasks @(
    @{ ExecutablePath = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"; Arguments = "www.appventix.com" }
)

### EXAMPLE 2

New-AppVentiXExternalTasksUserSetting -FriendlyName "Logon scripts" -RunOnce $true -ExternalTasks @(
    @{ ScriptType = "PS1File"; ScriptPath = "\\fileserver.domain.local\Scripts\logon.ps1"; TimeoutSeconds = 120 }
    @{ ScriptType = "CMDFile"; ScriptPath = "\\fileserver.domain.local\Scripts\logon.cmd" }
)

## PARAMETERS

### -ConfigShare

Path to the AppVentiX Configuration Store.
Defaults to the module variable.

```yaml
Type: System.String
DefaultValue: $Script:AppVentix.ConfigShare
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 14
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Description

Optional description for the UserSetting.

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 1
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Enabled

Whether the User Setting is enabled.
Defaults to $true.
Use Disable-AppVentiXUserSetting or Enable-AppVentiXUserSetting to change it later.

```yaml
Type: System.Boolean
DefaultValue: True
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 3
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ExcludedEntraIDGroup

Entra ID groups (display name or object ID) whose members do not get the User Setting.
Requires Entra ID integration to be enabled in AppVentiX.

```yaml
Type: System.String[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 11
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ExcludedUserGroup

AD groups whose members do not get the User Setting, as "DOMAIN.FQDN\Name", "NETBIOS\Name" or "Name".

```yaml
Type: System.String[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 10
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ExecutionOrder

Execution order for the UserSetting.
Defaults to 100, like AppVentiX Central View.

```yaml
Type: System.Int32
DefaultValue: 100
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 2
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ExternalTasks

Array of hashtables describing the tasks.
Keys:
- ScriptType: Process (default), PS1File or CMDFile.
- ExecutablePath and Arguments: the command line to run.
- ScriptPath: path of the script, PS1File and CMDFile only.
Builds ExecutablePath and Arguments for
  powershell.exe or cmd.exe.
Cannot be combined with ExecutablePath or Arguments.
- RunHidden (bool).
Defaults to $false for Process and $true for script files.
- WaitForCompletion (bool).
Defaults to $false for Process and $true for script files.
- TimeoutSeconds.
Defaults to 0 for Process and 60 for script files.

```yaml
Type: System.Collections.Hashtable[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 12
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Filter

Reusable filters (friendly name or Id) that must match before the User Setting runs.
See New-AppVentiXUserSettingFilter.

```yaml
Type: System.String[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 8
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -FilterMode

AnyMatch: the User Setting runs when one of the filters matches (default).
NoneMatch: it runs when none of them match.

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 9
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -FriendlyName

Display name for the AppVentiX UserSetting.

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 0
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -MachineGroupFriendlyName

One or more machine group friendly names to apply the setting to.
Defaults to 'All Machine Groups'.

```yaml
Type: System.String[]
DefaultValue: '@("All Machine Groups")'
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 7
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ProcessAtLogin

Whether the setting is applied at login.
Defaults to $true.

```yaml
Type: System.Boolean
DefaultValue: True
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 4
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ProcessAtReconnectAndUnlock

Whether the setting is applied at reconnect and unlock.
Defaults to $false.

```yaml
Type: System.Boolean
DefaultValue: False
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 6
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ProcessAtRefresh

Whether the setting is applied at refresh.
Defaults to $false.

```yaml
Type: System.Boolean
DefaultValue: False
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 5
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -RunOnce

Whether the tasks are executed only once per user.
Defaults to $false.

```yaml
Type: System.Boolean
DefaultValue: False
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 13
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### CommonParameters

This cmdlet supports the common parameters: -Debug, -ErrorAction, -ErrorVariable,
-InformationAction, -InformationVariable, -OutBuffer, -OutVariable, -PipelineVariable,
-ProgressAction, -Verbose, -WarningAction, and -WarningVariable. For more information, see
[about_CommonParameters](https://go.microsoft.com/fwlink/?LinkID=113216).

## INPUTS

## OUTPUTS

### System.Management.Automation.PSObject

## RELATED LINKS

- [Get-AppVentiXUserSettings](Get-AppVentiXUserSettings.md)
- [Set-AppVentiXExternalTasksUserSetting](Set-AppVentiXExternalTasksUserSetting.md)
- [Set-AppVentiXUserSettingsAssignment](Set-AppVentiXUserSettingsAssignment.md)
