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
title: Set-AppVentiXUserSettingExecution
---

# Set-AppVentiXUserSettingExecution

## SYNOPSIS

Changes when and where one or more User Settings run.

## SYNTAX

### __AllParameterSets

```
Set-AppVentiXUserSettingExecution [-Id] <guid[]> [[-ProcessAtLogin] <bool>]
 [[-ProcessAtRefresh] <bool>] [[-ProcessAtReconnectAndUnlock] <bool>] [[-Filter] <string[]>]
 [[-AddFilter] <string[]>] [[-RemoveFilter] <string[]>] [[-FilterMode] <string>]
 [[-ExcludedUserGroup] <string[]>] [[-ExcludedEntraIDGroup] <string[]>]
 [[-AddExcludedUserGroup] <string[]>] [[-AddExcludedEntraIDGroup] <string[]>]
 [[-RemoveExcludedUserGroup] <string[]>] [[-ConfigShare] <string>] [-WhatIf] [-Confirm]
 [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Changes the options of the Filters tab of a User Setting in AppVentiX Central View, for any type of
User Setting:
- Execution settings: apply at login, at manual refresh, and at reconnect and unlock.
- Reusable filters: the User Setting only runs when one of the filters matches (FilterMode AnyMatch,
  the default) or when none of them match (NoneMatch).
Manage the filters with
  New-AppVentiXUserSettingFilter.
- Excluded user groups: the User Setting does not apply to members of these AD or Entra ID groups.

Only the parameters that are specified are changed.
All filters and groups are resolved before
anything is written.
A User Setting that already has the requested values is not changed.

## EXAMPLES

### EXAMPLE 1

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -ProcessAtRefresh $false -ProcessAtReconnectAndUnlock $true

Applies the User Setting at login (unchanged) and at reconnect and unlock, but no longer at manual refresh.

### EXAMPLE 2

Get-AppVentiXUserSettings -Type DriveMapping, PrinterMapping | Set-AppVentiXUserSettingExecution -ProcessAtReconnectAndUnlock $true

Remaps all drives and printers when a user reconnects to a session or unlocks the machine.

### EXAMPLE 3

Get-AppVentiXUserSettings -Type DriveMapping | Set-AppVentiXUserSettingExecution -AddFilter 'Subnet Filter'

Only runs all Drive Mapping User Settings when the machine is in one of the subnets of the filter.
Filters the
User Settings already have are kept.

### EXAMPLE 4

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -Filter 'Machine Name Test', 'Clientname filter'

Replaces the reusable filters of the User Setting.
It runs when the machine name or the client name matches.

### EXAMPLE 5

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -Filter 'AVD hosts' -FilterMode NoneMatch

Runs the User Setting everywhere except on the machines that match the filter 'AVD hosts'.

### EXAMPLE 6

Get-AppVentiXUserSettings -FriendlyName 'Test*' | Set-AppVentiXUserSettingExecution -RemoveFilter 'Registry' -WhatIf

Shows which User Settings whose name starts with "Test" would no longer use the filter 'Registry'.

### EXAMPLE 7

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -Filter @()

Removes all reusable filters, and the filter mode, from the User Setting.

### EXAMPLE 8

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -AddExcludedUserGroup 'LAB.LOCAL\Admins' -AddExcludedEntraIDGroup 'AppVentiX - Admins'

Adds an AD group and an Entra ID group to the excluded user groups.
Their members do not get the User Setting.

### EXAMPLE 9

Get-AppVentiXUserSettings -Type Shortcuts | Set-AppVentiXUserSettingExecution -ExcludedUserGroup 'LAB\Kiosk Users'

Replaces the excluded user groups of all Shortcuts User Settings with one AD group, given with its NetBIOS domain name.

### EXAMPLE 10

Set-AppVentiXUserSettingExecution -Id '9cb9d495-3792-47b3-abf0-1b5569e617d8' -RemoveExcludedUserGroup 'LAB.LOCAL\Admins', 'S-1-5-21-1111111111-2222222222-3333333333-1105'

Removes excluded user groups by name or by SID.
Entra ID groups can be removed by display name or object ID.

## PARAMETERS

### -AddExcludedEntraIDGroup

Adds Entra ID groups to the excluded user groups.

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

### -AddExcludedUserGroup

Adds AD groups to the excluded user groups.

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

### -AddFilter

Adds reusable filters, by friendly name or Id.

```yaml
Type: System.String[]
DefaultValue: ''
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

### -ConfigShare

Path to the AppVentiX Configuration Store.
Defaults to the configured store.

```yaml
Type: System.String
DefaultValue: $Script:AppVentiX.ConfigShare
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

### -Confirm

Prompts you for confirmation before running the cmdlet.

```yaml
Type: System.Management.Automation.SwitchParameter
DefaultValue: ''
SupportsWildcards: false
Aliases:
- cf
ParameterSets:
- Name: (All)
  Position: Named
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ExcludedEntraIDGroup

Replaces the excluded user groups with these Entra ID groups (display name or object ID), together
with -ExcludedUserGroup.
Requires Entra ID integration to be enabled in AppVentiX.

```yaml
Type: System.String[]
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

### -ExcludedUserGroup

Replaces the excluded user groups with these AD groups ("DOMAIN.FQDN\Name", "NETBIOS\Name" or "Name"),
together with -ExcludedEntraIDGroup.
Use @() to remove all excluded user groups.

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

### -Filter

Replaces the reusable filters, by friendly name or Id.
Use @() to remove all filters.

```yaml
Type: System.String[]
DefaultValue: ''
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

### -FilterMode

AnyMatch: run when one of the filters matches (default).
NoneMatch: run when none of them match.

```yaml
Type: System.String
DefaultValue: ''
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

### -Id

One or more User Setting Ids (GUID).
Accepts the Id property from the pipeline, e.g.
from
Get-AppVentiXUserSettings.

```yaml
Type: System.Guid[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 0
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: true
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -ProcessAtLogin

Apply the User Setting at login.

```yaml
Type: System.Boolean
DefaultValue: False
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

### -ProcessAtReconnectAndUnlock

Apply the User Setting at reconnect and unlock.

```yaml
Type: System.Boolean
DefaultValue: False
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

### -ProcessAtRefresh

Apply the User Setting at manual refresh.

```yaml
Type: System.Boolean
DefaultValue: False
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

### -RemoveExcludedUserGroup

Removes excluded user groups, AD or Entra ID, by name, SID or object ID.

```yaml
Type: System.String[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 12
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -RemoveFilter

Removes reusable filters, by friendly name or Id.

```yaml
Type: System.String[]
DefaultValue: ''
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

### -WhatIf

Runs the command in a mode that only reports what would happen without performing the actions.

```yaml
Type: System.Management.Automation.SwitchParameter
DefaultValue: ''
SupportsWildcards: false
Aliases:
- wi
ParameterSets:
- Name: (All)
  Position: Named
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

### System.Guid[]

## OUTPUTS

## RELATED LINKS

- [Get-AppVentiXUserSettings](Get-AppVentiXUserSettings.md)
- [Get-AppVentiXUserSettingFilter](Get-AppVentiXUserSettingFilter.md)
- [New-AppVentiXUserSettingFilter](New-AppVentiXUserSettingFilter.md)
