# Workspace Control (user settings)

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## User Setting Editor

### User Setting Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Name: | Text box |  |  |
| Description: | Text box |  |  |
| Type: | Drop-down list |  |  |
| Enabled | Check box | When unchecked the agents skip this user setting and remove what it applied earlier, as if it was not assigned. | On |
| Execution Order: | Text box | Determines the order in which settings run. A LOWER number executes EARLIER (e.g. 1 runs before 100). Range 0-999; default is 100. Mask d3 (Numeric) |  |

### Shortcuts

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Only create a shortcut when its local target exists on the machine | Check box | Applies to every shortcut in this user setting. The agent checks each shortcut at logon and refresh. When the target is not found on a local drive of the machine the shortcut is not created, and an existing one (for example from a logon on another machine) is removed, together with its file type associations. Targets on a network share and targets without a full path, such as notepad.exe or a web address, are not checked and always get their shortcut. |  |

### Prelaunch

#### Linked User Settings (Prelaunch)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Create User Setting | Button | Create a new External Tasks, Files and Folders, Registry Settings, Drive Mapping, Printer Mapping or Environment Variables user setting, place it in the Linked folder and link it to this shortcut |  |

### Postlaunch

#### Linked User Settings (Postlaunch)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Create User Setting | Button | Create a new External Tasks, Files and Folders, Registry Settings, Drive Mapping, Printer Mapping or Environment Variables user setting, place it in the Linked folder and link it to this shortcut |  |

### File Type Associations

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Re-apply the default program at every logon/refresh (overrides a choice the user made under 'Open with') | Check box | Unchecked: the default program is set once, the first time the file type is registered for the user. A later 'Open with' choice of the user is respected; the shortcut stays available under 'Open with'. | On |

### User State Roaming

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable User State Roaming for this shortcut | Check box | Switched on automatically when the first capture rule is added. Unchecked: the rules below are saved but the agent neither captures nor restores them. Use it to pause roaming for this application without losing the rules. |  |

### Drive Mapping

#### Drive Mapping Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Drive Letter: | Drop-down list |  |  |
| Network Path: | Text box |  |  |
| Label: | Text box |  |  |
| Do not execute drive mapping | Check box |  |  |
| Hide drive | Check box |  |  |

### Printer Mapping

#### Printer Mapping Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Printer Path: | Text box |  |  |
| Set as default printer | Check box |  |  |
| Connect printer in the background | Check box | Fast Connect When enabled, the user setting processing does not wait for this printer to connect. The printer is connected in the background, so a slow or unreachable print server does not delay the logon or refresh (other user settings, the refresh finished notification and application starts). The printer can appear a short time after the refresh has completed. 'Set as default printer' is applied once the background connection is done. Printers linked to a shortcut (prelaunch) are always connected before the application starts. |  |

### Registry Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Modify entries using treeview | Button | Create and edit registry keys and values in a RegEdit-style tree view |  |
| Import .reg File | Button | Import registry entries from a .reg file exported from RegEdit |  |
| Add Folder Redirection Keys | Button | Add common folder redirection registry keys |  |
| Run Once | Check box | When enabled, the registry entries of this user setting are applied only once per user: what the user or the application changes afterwards is kept. Needs agent 6.0 or later; older agents apply the entries at every logon. |  |
| Reset Run Once | Button | Clears the 'already run' marker so this setting is applied again on the next agent refresh for every assigned user and machine. Use this after changing a setting that was previously marked Run Once. |  |

### Manage Files and Folders

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Run Once | Check box | When enabled, all file operations in this user setting will only run once per user |  |
| Reset Run Once | Button | Clears the 'already run' marker so this setting executes again on the next agent refresh for every assigned user and machine. Use this after changing a setting that was previously marked Run Once. |  |

### External Tasks

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Create External Task: | Drop-down list |  |  |
| Run Once | Check box | When enabled, all external tasks in this user setting will only run once per user |  |
| Reset Run Once | Button | Clears the 'already run' marker so this setting executes again on the next agent refresh for every assigned user and machine. Use this after changing a setting that was previously marked Run Once. |  |
| Execute as SYSTEM | Check box | When enabled, all tasks in this user setting are executed at the machine level. External tasks executed under system cannot interact with the user's desktop and run hidden. Variables (e.g %APPVENTIX_USERNAME%) can be used in scripts and commands and translates to the user the task is executed for, please consult the AppventiX docs for more information. |  |

### Group Policy Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Browse | Button | Browse for ADMX file |  |
| or select existing: | Drop-down list |  |  |
| Language: | Drop-down list | Select the display language for policy names and descriptions |  |
| Search: | Text box |  |  |
| Show only configured settings | Check box |  |  |
| Show: | Drop-down list |  |  |

#### State

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Not Configured | Radio button |  | On |
| Enabled | Radio button |  |  |
| Disabled | Radio button |  |  |

### Assignments

#### Assigned User Groups

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Run for every user who gets the shortcut | Check box |  | On |

### Filters

#### Reusable Filters

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Execute this usersetting when: | Drop-down list | Choose whether this usersetting executes when one of the reusable filters below matches, or only when none of them match (for example everywhere except on the machines of a filter). |  |

#### Execution Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Apply at login | Check box | Apply this user setting when the user logs in | On |
| Apply at manual refresh | Check box | Apply this user setting during manual refresh |  |
| Apply at reconnect and unlock | Check box | Apply this user setting during manual refresh |  |

## File Type Association Editor

### File Type Associations

#### FTA Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Association Name: | Text box |  |  |
| Display Name: | Text box |  |  |
| Parameters: | Text box |  |  |
| Executable: | Text box |  |  |
| Logo Path: | Text box |  |  |
| Supported File Types (one per line): | Text box |  |  |

## Link User Settings

### CandidateCardTemplate

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Check box | Text bound to AssignmentText |  |

## Configure Reusable Filters

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box with button | Search on filter name or on a value of the filter |  |

### Filter Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Filter name: | Text box |  |  |
| Condition type: | Drop-down list |  |  |
| Value: | Text box |  |  |
| Add value | Button | Add another value; the filter matches when any value matches |  |
| AD groups: | Text box |  |  |
| Browse AD | Button | Select one or more AD groups; the filter matches when the client computer is a member of any of them |  |
| Root key: | Drop-down list |  |  |
| Key path: | Text box |  |  |
| Value name: | Text box |  |  |
| Value data: | Text box |  |  |
| Add registry key | Button | Add another registry key; the filter matches when any of them matches |  |

## Import User Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Generate new Ids - every user setting is imported as a new copy, nothing is overwritten | Radio button |  | On |
| Keep the Ids from the export - a user setting that already exists here is overwritten | Radio button |  |  |
| Also import the user group assignments from the export | Check box |  | On |

## User State Roaming

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Rotate Encryption Key | Ribbon button | Generates a new encryption key for the user state files (Admin only). Previous keys are kept so state saved earlier stays readable; agents pick the new key up at their next user settings cache refresh. |  |

## UserStateRuleGridControl

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Add Registry Key | Button | Add a rule for a key below HKCU (HKEY_CURRENT_USER), for example HKCU\Software\Vendor\App |  |
| Add Folder | Button | Add a rule for a profile folder, for example %APPDATA%\Vendor\App (optionally excluding caches and logs) |  |
| Add File | Button | Add a rule for a single profile file, for example %APPDATA%\Vendor\App\settings.ini (wildcards * and ? are allowed) |  |
| ✕ Remove | Button | Remove the selected rule |  |
| Import Tracker Output... | Button | Import the rules suggested by the AppventiX User State Tracker (AppVentiX Agent GUI.exe -tracker, saved as *.usertrack.xml) |  |

## Global User State Rule Set

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Name: | Text box |  |  |
| Description: | Text box |  |  |
| Enabled | Check box | When unchecked the agent skips this rule set at logon and logoff (the rules are kept). | On |

### Reusable Filters

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Apply this rule set when: | Drop-down list | Choose whether this rule set applies when one of the reusable filters below matches, or only when none of them match. |  |
