---
category: user-settings
category_title: User Settings Commands
document type: cmdlet
external help file: AppVentiX-Help.xml
HelpUri: ''
Locale: en-US
Module Name: AppVentiX
module_version: 2026.1201.1700
ms.date: 12-01-2026
PlatyPS schema version: 2024-05-01
title: Remove-AppVentiXUserSetting
---

# Remove-AppVentiXUserSetting

## SYNOPSIS

Removes one or more AppVentiX User Settings.

## SYNTAX

### __AllParameterSets

```
Remove-AppVentiXUserSetting [-Id] <guid[]> [[-ConfigShare] <string>] [-Force] [-WhatIf] [-Confirm]
 [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Remove-AppVentiXUserSetting deletes a User Setting of any type from the Configuration Store.
Its
place in a User Setting folder is removed too.
An error is returned, and nothing is changed, when the User Setting is assigned to user groups, is
linked to a shortcut (prelaunch or postlaunch), or is an External Tasks User Setting with inline
scripts.
Use -Force to remove it anyway, including its assignments and links.

## EXAMPLES

### EXAMPLE 1

Remove-AppVentiXUserSetting -Id '37db88b4-f9f1-47bb-b913-f0538d94158c'

Removes one User Setting, after confirmation.

### EXAMPLE 2

Get-AppVentiXUserSettings -FriendlyName 'Test*' | Remove-AppVentiXUserSetting -Force -WhatIf

Shows which User Settings whose name starts with "Test" would be removed.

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

Removes a User Setting that is assigned, linked or contains inline scripts, and does not ask for
confirmation.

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
- [Disable-AppVentiXUserSetting](Disable-AppVentiXUserSetting.md)
- [Remove-AppVentiXUserSettingsAssignment](Remove-AppVentiXUserSettingsAssignment.md)
- [Remove-AppVentiXUserSettingFolder](Remove-AppVentiXUserSettingFolder.md)
