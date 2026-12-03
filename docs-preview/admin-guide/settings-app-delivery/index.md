# App Delivery: publishing tasks, package options and content stores

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## SelectedItemWindow

### Publishing Task

| Setting | Type | Explanation | Default |
|---|---|---|---|
| On demand (self-service) | Ribbon editor | [On demand (self-service)] The package is offered in the self-service window instead of being published automatically. The members of the user groups of this task find it there under 'Available to install'. Once a user installs it from the self-service window, the choice is kept in the user profile, so it follows the user to other machines. |  |

### Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box |  |  |
| Version: | Text box |  | (ImportedCatalogApp) |
| Path: | Text box |  |  |
| Full package name: | Text box |  |  |
| Dependencies: | Text box |  |  |
| Image: | Text box |  |  |
| Application id: | Text box | All versions of an application have the same application id. A machine has one version of the application attached at a time. |  |
| Command line hook switch: | Text box |  |  |

### Description

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box | Links become clickable after saving: http(s)://..., file://... and \\server\share\file paths. Wrap a path that contains spaces in angle brackets, e.g. <\\server\share\my folder\readme.pdf> |  |

### Select publishing type

| Setting | Type | Explanation | Default |
|---|---|---|---|
| User publish task | Radio button |  | On |
| Global publish task | Radio button | Tooltip set in code (expression, SelectedItemWindow.xaml.cs:3904): text |  |

### Publishing details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Select user groups: | List |  |  |

#### Context menu

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Add Everyone | Button | Adds Everyone to the list: the task applies to every user |  |
| Dynamic user configuration file (UNC path): | Text box |  |  |
| Only for computers that are a member of these AD groups: | Check box | Limits this global task to computers that are a member (direct or nested) of at least one of these Active Directory groups. The machine group selection below still applies: the computer must be in a selected machine group AND in one of the AD groups. |  |
| Apply this publishing task only to the following machine groups: | List |  |  |

#### When the user has another version of this application:

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Upgrade only, when the application is closed (default) | Radio button | A newer version becomes active after the user closes the application (at once when the application is not open). A higher version that is already present is kept: this task never replaces it with its own lower version. A newer version becomes active when the application is no longer in use on the machine (at once when it is not open). A higher version that is already attached is kept: this task never replaces it with its own lower version. | On |
| Upgrade or downgrade at once, closes the application | Radio button | The version of this task always becomes the active version, at once. When the user has the application open it is closed. This also replaces a higher version with the lower version of this task: use it to go back to an earlier version (rollback). A newer version becomes active at once, an older version that is open is closed. This also goes back to the lower version of this task (rollback) when a higher version is attached that has no publishing task for the machine anymore: that version is closed and detached for everybody on the machine. |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Always publish this package at login | Check box | Enable this option if you encounter issues with this package when using profile solutions like FSlogix. This will always publish the package at login, even when already published. | Off |
| Execution priority: | Text box | You can change the order of publishing task execution by proving a lower value then other publishing tasks (lower means they will be executed earlier) | 100 (MachineGroup) |
| Publish this package globally for this user group | Check box | Some packages (like Office and Adobe Acrobat Pro packages) only supports global publishing, with this setting you can publish the package globally when the user logs in |  |
| Publish applications from this package as remoteapp | Check box |  |  |
| Auto start applications from this package at login | Check box |  |  |

### Select the AVD application group where you want to publish the applications

| Setting | Type | Explanation | Default |
|---|---|---|---|
| AVD application group: | Drop-down list |  |  |

### Options

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Drain (remove) this package | Check box | The package will be removed from all machines and skipped from future deployments when this option is checked. This makes it's easier to remove the package from the share because it's not kept open anymore. |  |
| Pre-stage the registry of this package | Check box | The registry of this package will be pre-staged, this can speed up launch times for big packages in non-persistent environments |  |
| Cache this application locally before it is attached | Check box | The package is cached on the local disk of the machine and attached from there instead of over the network, also when 'Cache packages locally' is switched off in the agent settings of the machine group. It applies to every version of this application. With pre-cache enabled on the content store the package is cached in advance, otherwise at the first logon of an assigned user. |  |
| Mount this package (load 100%) in the cache | Check box | The package will be loaded 100% in the cache, this automatically applies to new versions of the package |  |
| After stage actions: (Execute a script or run commands after package is staged) | Text box | After the package has been staged you can execute a command or script, use quotes when necessary, multiple commands can be configured, use ; to split |  |
| Apply this options to the following machine groups: | List |  |  |

## Publishing Task Overview

### Home

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show hidden columns | Ribbon editor |  |  |

## Add User Groups

| Setting | Type | Explanation | Default |
|---|---|---|---|
| {DisplayName} | Check box |  |  |

## Select

### PickerRowTemplate

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Check box | Text bound to Detail |  |

## Create Connection Group

### Connection group details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Connection Group Name: | Text box |  |  |
| Connection Group Id: | Text box |  |  |
| Version Id: | Text box |  |  |
| Priority: | Text box |  |  |

## Create Shared Container

### Shared Container details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Name: | Text box |  |  |

## Applications inside Packages

### Home

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show all columns | Ribbon editor |  |  |

## Select Content Store

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Please select the content store where you want to save the package: | Drop-down list |  |  |

## Storage Browser

### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Check box | Tick to mark this row. The Download and Delete buttons operate on every checked row. |  |
