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
title: Remove-AppVentiXUserSettingFilter
---

# Remove-AppVentiXUserSettingFilter

## SYNOPSIS

Removes one or more reusable User Setting filters.

## SYNTAX

### __AllParameterSets

```
Remove-AppVentiXUserSettingFilter [-Id] <guid[]> [[-ConfigShare] <string>] [-Force] [-WhatIf]
 [-Confirm] [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Remove-AppVentiXUserSettingFilter deletes a reusable filter from the Configuration Store.
An error is
returned, and nothing is changed, when User Settings or User State Roaming rule sets still use the
filter.
Use -Force to remove it anyway; the filter is then also removed from those User Settings and
rule sets.
A User Setting without reusable filters runs without that condition.

## EXAMPLES

### EXAMPLE 1

Remove-AppVentiXUserSettingFilter -Id '641302b5-c96c-4408-b86d-5b079f1300ac'

Removes a filter, after confirmation.

### EXAMPLE 2

Get-AppVentiXUserSettingFilter -FriendlyName 'Test*' | Remove-AppVentiXUserSettingFilter -Force -WhatIf

Shows which filters whose name starts with "Test" would be removed, and where they are used.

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
  Position: 1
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

### -Force

Removes a filter that is in use, and does not ask for confirmation.

```yaml
Type: System.Management.Automation.SwitchParameter
DefaultValue: False
SupportsWildcards: false
Aliases: []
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

### -Id

One or more filter Ids (GUID).
Accepts the Id property from the pipeline, e.g.
from
Get-AppVentiXUserSettingFilter.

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

- [Get-AppVentiXUserSettingFilter](Get-AppVentiXUserSettingFilter.md)
- [New-AppVentiXUserSettingFilter](New-AppVentiXUserSettingFilter.md)
- [Set-AppVentiXUserSettingExecution](Set-AppVentiXUserSettingExecution.md)
