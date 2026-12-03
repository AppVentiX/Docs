# Local Installed Apps

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Installation task

### General

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Application name: | Text box | MaxLength 120 |  |
| Change icon... | Button | Pick an .exe, .ico or .png. The icon is shown in App Delivery and on the self-service tile. |  |
| Version: | Text box | The version this installer installs. The agent compares it with the version it finds on the machine. MaxLength 60 |  |
| Publisher: | Text box | MaxLength 120 |  |
| Description: | Text box | Shown to the user on the tile of the application in the self-service window (on-demand installation). MaxLength 400 |  |
| Application ID: | Text box | Identifies the application on the machines. Every version of the same application must have the same application ID: the agent then knows that a newer version replaces the older one. For an MSI this is its upgrade code. MaxLength 80 |  |
| Read the installer again | Button | Reads the installer from the content store again. Use this after the installer file was replaced: the task is only executed for the exact file it was made for. |  |

### Deployment

#### How is the application installed?

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatically on the machine | Radio button |  |  |
| Automatically for user groups | Radio button |  |  |
| On demand, from the self-service window | Radio button |  |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Priority: | Text box | Automatic installations run in this order, the lowest number first (default 100). Give an application that others need a lower number. MaxLength 5 |  |

### Installation

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Silent arguments: | Text box | The arguments that make the installer run without any window. The installation runs in the background as SYSTEM: an installer that asks a question never finishes. |  |
| Success exit codes: | Text box |  |  |
| Timeout (minutes): | Text box | MaxLength 4 |  |
| The installer needs the other files in its folder (the folder belongs to this installer) | Check box |  |  |

### Detection

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Detect by: | Drop-down list |  |  |
| Product code: | Text box | The product code of the MSI, for example {23170F69-40C1-2702-2401-000001000000}. Every version of a product normally has its own product code. |  |
| Program name: | Text box | The name of the application in the list of installed programs of Windows. * and ? are wildcards: Notepad++* also matches 'Notepad++ (64-bit x64)'. |  |
| File or folder: | Text box | For example %ProgramFiles%\7-Zip\7zFM.exe. Environment variables of the machine are allowed. |  |
| Registry key: | Text box | A key below HKEY_LOCAL_MACHINE, for example HKLM\SOFTWARE\Vendor\Product. The 64-bit and the 32-bit view are both checked. |  |
| Value name: | Text box | Empty = the key only has to exist. |  |
| Data: | Text box | Empty = the value only has to exist. A version number is compared as a version (at least this version). |  |
| Detection script: | Drop-down list | The script language |  |
| Version: | Drop-down list |  |  |
| (no label) | Text box | Empty = the version of the General tab. |  |

### Uninstall

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Uninstall the application automatically when it is no longer deployed | Check box |  | On |
| Uninstall command: | Text box | Empty = automatic. Only fill this in when the automatic command does not work for this application. |  |
| Arguments: | Text box |  |  |

### In use

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Processes to check: | Text box | One process name per line, for example notepad++.exe |  |
| The user may postpone the installation | Check box |  | On |
| Maximum number of times: | Text box | MaxLength 3 |  |

### Scripts

#### Before the installation (pre-install script)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Drop-down list | The script language |  |
| Install the application also when this script fails | Check box | Unchecked (default): when the script does not end with exit code 0 the installer is not started and the attempt counts as failed. |  |

#### After a successful installation (post-install script)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Drop-down list | The script language |  |
