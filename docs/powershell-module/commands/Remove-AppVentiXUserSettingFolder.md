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
title: Remove-AppVentiXUserSettingFolder
---

# Remove-AppVentiXUserSettingFolder

## SYNOPSIS

Removes a User Setting folder.

## SYNTAX

### __AllParameterSets

```
Remove-AppVentiXUserSettingFolder [-FolderName] <string> [[-ConfigShare] <string>] [-Force]
 [-WhatIf] [-Confirm] [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Remove-AppVentiXUserSettingFolder removes a folder from the User Setting folders.
User Settings
are never deleted.
An error is returned when the folder has subfolders or contains User Settings.
Use -Force to remove the folder and its subfolders anyway.
The User Settings in them are kept and
are no longer placed in a folder.

## EXAMPLES

### EXAMPLE 1

Remove-AppVentiXUserSettingFolder -FolderName 'Applications\Office'

Removes the empty subfolder Office.

### EXAMPLE 2

Remove-AppVentiXUserSettingFolder -FolderName 'Applications' -Force

Removes the folder and its subfolders.
The User Settings in them are kept.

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

### -FolderName

Name of the folder.
Use a backslash for a subfolder, e.g.
"Applications\Office".

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: 0
  IsRequired: true
  ValueFromPipeline: true
  ValueFromPipelineByPropertyName: true
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Force

Removes a folder that is not empty, and does not ask for confirmation.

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

### System.String

## OUTPUTS

## RELATED LINKS

- [New-AppVentiXUserSettingFolder](New-AppVentiXUserSettingFolder.md)
- [Set-AppVentiXUserSettingFolder](Set-AppVentiXUserSettingFolder.md)
- [Remove-AppVentiXUserSetting](Remove-AppVentiXUserSetting.md)
