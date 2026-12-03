# AppGo Capture Tool

Settings in the AppventiX Agent and its tools for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## AppventiX AppGo Capture Tool

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Exclusions... | Button | Folders, files and registry keys a capture never looks at |  |
| New package from an installer Run a setup file, or install the application by hand while the tool waits. | Radio button |  | On |
| New package from winget Pick an application from the Windows Package Manager; it is installed silently and the package is created automatically. | Radio button |  |  |
| Update an existing package The package is placed on this machine; run an update or change the application, and a new version of the package is written. | Radio button |  |  |

### Package to update

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box | The .appgo file of the package, or the name_version.appgo.json file of an unpacked package |  |
| Run an installer or do it by hand | Radio button |  | On |
| Install a winget package | Radio button |  |  |

### Installer

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Setup file: | Text box |  |  |
| Arguments: | Text box | Optional, for example /S or /qn |  |

### Application from winget

| Setting | Type | Explanation | Default |
|---|---|---|---|
| (no label) | Text box | Name of the application, for example 7zip |  |

### Package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box | Name of the application, shown in the Management Console |  |
| Output folder: | Text box | The package gets a folder of its own here: name_version\name_version.appgo. Copy that folder to the content store. |  |
| Image format: | Drop-down list |  |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Name: | Text box |  |  |
| Version: | Text box |  |  |
| Application ID: | Text box | The same for every version of this application |  |

### Summary

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Include the profile files in the package | Check box | The files the installation wrote to the user profile are put in the package as an extra read-only folder (Program Files\AppGo User Data\<application ID>). Export user settings (More information) then adds a user setting that copies them to a user once. Not ticked: they are left out. Most applications create these files themselves the first time they start. |  |

### Shortcuts

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Do not create shortcuts | Check box | The agent attaches the application without creating its shortcuts. Manage them with a Shortcuts user setting in the Management Console instead: right-click the package in App Delivery and choose Create managed shortcuts. The shortcuts below stay in the package, the Management Console uses them as the applications of the package. |  |
