# App Protect (App Control, AppLocker) and App Masking

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Select Policy Type

| Setting | Type | Explanation | Default |
|---|---|---|---|
| App Control policy | Radio button |  | On |
| AppLocker policy | Radio button |  |  |

## App Control Policy Editor

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Policy Name: | Text box | Enter the policy name |  |

## Select App Control Policy

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box | Type a part of the policy name. Several words: the name must contain all of them. |  |

## Edit Base Policy

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Only allow signed App Control policies | Check box | When enabled, the Management Console blocks assigning unsigned App Control policies to this machine group. Changing this setting is applied to the machine group configuration when you save. |  |

## Add Rule

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Allow | Radio button |  | On |
| Deny | Radio button |  |  |
| User Mode | Check box |  | On |
| Kernel Mode | Check box |  |  |
| Rule Type: | Drop-down list |  |  |
| Reference File: | Text box |  |  |
| File | Radio button |  |  |
| Folder | Radio button |  | On |
| Path is User Writable | Check box | Enable if the file or folder is in a user-writable location. Ensures the policy applies to folders with write permissions. Avoid whitelisting folders with a * wildcard. |  |
| Programs (exe) | Check box |  | On |
| Scripts (ps1, bat, cmd, vbs, js) | Check box |  |  |
| Select a Publisher from the Package Content: | Drop-down list |  |  |
| Issuing CA: | Check box |  | On |
| Publisher: | Check box |  | On |
| Product name: | Check box |  |  |
| File name: | Check box |  |  |
| Min. Version: | Check box |  |  |
| Use custom values (overrides reference file values) | Check box |  |  |
| Original Filename: | Check box |  | On |
| File Description: | Check box |  |  |
| Product Name: | Check box |  |  |
| Internal Name: | Check box |  |  |
| Min Version: | Check box |  |  |
| Use custom values (overrides reference file values) | Check box |  |  |
| Package Family Names: | List |  |  |
| SHA1: | Text box |  |  |
| SHA256: | Text box |  |  |
| Publisher | Check box |  | On |
| File Name | Check box |  | On |
| File Path | Check box |  | On |
| Hash | Check box |  | On |
| Include User Writeable Paths | Check box | Include paths that are writable by users when scanning for files | On |
| Currently Excluded Paths: | List |  |  |

## Select Rule Type

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Publisher (recommended) | Radio button |  | On |
| Scope: | Drop-down list |  |  |
| File name (original file name) | Radio button |  |  |
| File hash | Radio button |  |  |
| File path | Radio button |  |  |
| Folder path | Radio button |  |  |
| Action: | Drop-down list |  |  |

## Select Rule Type

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Publisher (recommended) | Radio button |  | On |
| Scope: | Drop-down list |  |  |
| File hash | Radio button |  |  |
| File path | Radio button |  |  |
| Folder path | Radio button |  |  |
| Any user: replace the user's own folder in the path with * | Check box |  |  |
| Action: | Drop-down list |  |  |

## AppLocker User Groups

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Copy | Button | Copy the selected (or all) user groups |  |
| Paste | Button | Paste user groups copied from a publishing task or another assignment |  |

## App Protect Log

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Select a Time Range: | Ribbon editor |  |  |

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show hidden columns | Ribbon editor |  |  |

## App Protect Log Exclusions

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box | MaxLength 260 |  |

## App Masking rule editor

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Local working folder: | Text box |  |  |
