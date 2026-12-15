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
title: New-AppVentiXUserSettingFilter
---

# New-AppVentiXUserSettingFilter

## SYNOPSIS

Creates a reusable User Setting filter.

## SYNTAX

### Value (Default)

```
New-AppVentiXUserSettingFilter -FriendlyName <string> -Type <string> -Value <string[]>
 [-Description <string>] [-ConfigShare <string>] [-WhatIf] [-Confirm] [<CommonParameters>]
```

### RegistryKey

```
New-AppVentiXUserSettingFilter -FriendlyName <string> -RegistryKey <Object[]>
 [-Description <string>] [-ConfigShare <string>] [-WhatIf] [-Confirm] [<CommonParameters>]
```

## ALIASES

This cmdlet has the following aliases,

## DESCRIPTION

Adds a filter to the reusable filters of the Configuration Store, like "Manage Reusable Filters" in
AppVentiX Central View.
A filter has one type and one or more values; it matches when one of the
values matches.
Link it to User Settings with -Filter of the New-AppVentiX*UserSetting functions or
with Set-AppVentiXUserSettingExecution.

Types:
- MachineName  : the computer name of the machine.
Wildcards supported, e.g.
PC-* or AVD-???
- Subnet       : the local IPv4 addresses of the machine.
Wildcards supported, e.g.
192.168.1.*
- ClientName   : the endpoint (client) name in a VDI/RDS session (%CLIENTNAME%).
Wildcards supported
- ClientADGroup: the computer the user works on (the client in a VDI/RDS session, else the machine
                 itself) is a member of one of these AD groups.
Nested membership is supported
- RegistryKey  : the key (and value, if set) exists.
Value data is matched as text (wildcards supported)

## EXAMPLES

### EXAMPLE 1

New-AppVentiXUserSettingFilter -FriendlyName 'AVD hosts' -Type MachineName -Value 'AVD-*', 'WVD-*'

Matches session hosts whose computer name starts with AVD- or WVD-.

### EXAMPLE 2

New-AppVentiXUserSettingFilter -FriendlyName 'Kiosk PCs' -Type MachineName -Value 'KIOSK-???', 'LOBBY01'

Matches KIOSK- followed by exactly three characters (e.g.
KIOSK-001), and the computer LOBBY01.

### EXAMPLE 3

New-AppVentiXUserSettingFilter -FriendlyName 'Head office' -Type Subnet -Value '192.168.1.*', '192.168.2.*'

Matches machines with a local IPv4 address in one of the two office subnets.

### EXAMPLE 4

New-AppVentiXUserSettingFilter -FriendlyName 'Datacenter' -Type Subnet -Value '10.250.*.*'

Matches machines with a local IPv4 address in 10.250.0.0/16.

### EXAMPLE 5

New-AppVentiXUserSettingFilter -FriendlyName 'Thin clients' -Type ClientName -Value 'TC*', 'THINCLIENT-*'

Matches VDI/RDS sessions started from an endpoint whose name (%CLIENTNAME%) starts with TC or THINCLIENT-.

### EXAMPLE 6

New-AppVentiXUserSettingFilter -FriendlyName 'Meeting rooms' -Type ClientName -Value 'MR-AMS-??', 'MR-RTM-??'

Matches VDI/RDS sessions started from the meeting room endpoints in two locations.

### EXAMPLE 7

New-AppVentiXUserSettingFilter -FriendlyName '7-Zip installed' -RegistryKey @(
    @{ RootKey = 'HKLM'; KeyPath = 'Software\7-Zip' }
    @{ RootKey = 'HKCU'; KeyPath = 'Software\7-Zip' }
)

Matches when the 7-Zip key exists for the machine or for the user.
Without ValueName only the key is checked.

### EXAMPLE 8

New-AppVentiXUserSettingFilter -FriendlyName 'Office 64-bit' -RegistryKey @{
    RootKey   = 'HKEY_LOCAL_MACHINE'
    KeyPath   = 'Software\Microsoft\Office\ClickToRun\Configuration'
    ValueName = 'Platform'
    ValueData = 'x64'
}

Matches when the value Platform exists with the data x64.
Value data is compared as text and supports wildcards.

### EXAMPLE 9

New-AppVentiXUserSettingFilter -FriendlyName 'Thin client computers' -Type ClientADGroup -Value 'LAB.LOCAL\Thin Clients'

Matches when the computer the user works on (the endpoint in a VDI/RDS session, otherwise the machine itself) is a
member of the AD group, also through nested groups.
The SID of the group is looked up and stored.

### EXAMPLE 10

New-AppVentiXUserSettingFilter -FriendlyName 'Managed laptops' -Type ClientADGroup -Value 'LAB\Laptops', 'Kiosk Computers'

Accepts the NetBIOS domain name, or only the group name for the domain of the current user.
Both are stored as
DOMAIN.FQDN\Name.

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
  Position: Named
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

### -Description

Optional description.

```yaml
Type: System.String
DefaultValue: ''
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

### -FriendlyName

Name of the filter.
Must be unique.

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: (All)
  Position: Named
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -RegistryKey

One or more hashtables with RootKey (HKEY_LOCAL_MACHINE/HKLM or HKEY_CURRENT_USER/HKCU, defaults to
HKEY_LOCAL_MACHINE), KeyPath and optional ValueName and ValueData.
Without ValueName the filter only
checks that the key exists.

```yaml
Type: System.Object[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: RegistryKey
  Position: Named
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Type

MachineName, Subnet, ClientName or ClientADGroup.
Use -RegistryKey for a RegistryKey filter.

```yaml
Type: System.String
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: Value
  Position: Named
  IsRequired: true
  ValueFromPipeline: false
  ValueFromPipelineByPropertyName: false
  ValueFromRemainingArguments: false
DontShow: false
AcceptedValues: []
HelpMessage: ''
```

### -Value

The machine names, subnets, client names or AD groups.
AD groups as "DOMAIN.FQDN\Name", "NETBIOS\Name"
or "Name" (domain of the current user).

```yaml
Type: System.String[]
DefaultValue: ''
SupportsWildcards: false
Aliases: []
ParameterSets:
- Name: Value
  Position: Named
  IsRequired: true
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

## OUTPUTS

### System.Management.Automation.PSObject

## RELATED LINKS

- [Get-AppVentiXUserSettingFilter](Get-AppVentiXUserSettingFilter.md)
- [Set-AppVentiXUserSettingFilter](Set-AppVentiXUserSettingFilter.md)
- [Remove-AppVentiXUserSettingFilter](Remove-AppVentiXUserSettingFilter.md)
- [Set-AppVentiXUserSettingExecution](Set-AppVentiXUserSettingExecution.md)
