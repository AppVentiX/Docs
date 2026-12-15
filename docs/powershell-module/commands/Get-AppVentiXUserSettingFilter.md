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
title: Get-AppVentiXUserSettingFilter
---

# Get-AppVentiXUserSettingFilter

## SYNOPSIS

Gets the reusable User Setting filters.

## SYNTAX

### __AllParameterSets

```
Get-AppVentiXUserSettingFilter [[-Id] <guid[]>] [[-FriendlyName] <string>] [[-Type] <string>]
 [[-ConfigShare] <string>] [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Returns the reusable filters of the Configuration Store, as defined with "Manage Reusable Filters"
in AppVentiX Central View.
A User Setting that references one or more filters only runs when one
of them matches (or, with filter mode NoneMatch, when none of them match).

Value contains the machine names, subnets, client names or AD group names of the filter.
For a
RegistryKey filter it contains objects with RootKey, KeyPath, ValueName and ValueData.

## EXAMPLES

### EXAMPLE 1

Get-AppVentiXUserSettingFilter

Returns all reusable filters.

### EXAMPLE 2

Get-AppVentiXUserSettingFilter -Type RegistryKey | Select-Object -ExpandProperty Value

Shows the registry keys of all registry filters.

## PARAMETERS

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
  Position: 3
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -FriendlyName

Name of the filter.
Wildcards are supported.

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

### -Id

One or more filter Ids (GUID).

```yaml
Type: System.Guid[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 0
  IsRequired: false
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Type

Only return filters of this type: MachineName, Subnet, ClientName, RegistryKey or ClientADGroup.

```yaml
Type: System.String
DefaultValue: ''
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

### CommonParameters

This cmdlet supports the common parameters: -Debug, -ErrorAction, -ErrorVariable,
-InformationAction, -InformationVariable, -OutBuffer, -OutVariable, -PipelineVariable,
-ProgressAction, -Verbose, -WarningAction, and -WarningVariable. For more information, see
[about_CommonParameters](https://go.microsoft.com/fwlink/?LinkID=113216).

## INPUTS

## OUTPUTS

### System.Management.Automation.PSObject

## RELATED LINKS

- [New-AppVentiXUserSettingFilter](New-AppVentiXUserSettingFilter.md)
- [Set-AppVentiXUserSettingFilter](Set-AppVentiXUserSettingFilter.md)
- [Remove-AppVentiXUserSettingFilter](Remove-AppVentiXUserSettingFilter.md)
- [Set-AppVentiXUserSettingExecution](Set-AppVentiXUserSettingExecution.md)
