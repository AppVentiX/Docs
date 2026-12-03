# Import, convert, create and edit packages

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Import from Store

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Microsoft Store Contains: MSIX packages Search the Microsoft Store and import an app as an MSIX package, together with the dependency packages it needs. This is also the place to check for newer versions of the Store packages you imported before, and to import the latest Microsoft Teams package. | Radio button |  |  |
| AppventiX Store Contains: MSIX packages App-V packages AppGo packages Packages made by AppventiX: our own tools, such as PrintMate, and example packages to test your deployment with. They are a starting point: your own applications are easy to capture yourself with Create Package in App Delivery. | Radio button |  |  |
| Application catalogs Contains: MSI and EXE installers (Local Installed Apps) Search the public catalogs winget, Evergreen and Chocolatey for an application and import its installer. An installer is not a package: the agent installs it on the machine itself. This is also the place to see which imported installers have a newer version in their catalog. | Radio button |  |  |
| Content store: | Drop-down list | The content store that gets what you import. Every package or installer is put in a folder of its own. |  |

## AppVentiXStoreImportPage

| Setting | Type | Explanation | Default |
|---|---|---|---|
| MSIX | Check box |  | On |
| App-V | Check box |  | On |
| AppGo | Check box |  | On |
| Refresh | Button | Read the package list of the AppventiX Store again. |  |

## CatalogImportPage

### Search the catalogs

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Application name: | Text box | MaxLength 100 |  |
| winget | Check box | The Windows Package Manager community repository (Microsoft). Gives the download address, a SHA-256 checksum and the silent switches. | On |
| Evergreen | Check box | Evergreen (stealthpuppy.com): the current installers straight from the vendor. Often without a checksum; the silent switches are read from the installer. | On |
| Chocolatey | Check box | The Chocolatey community repository. A Chocolatey package is an installation script; the Management Console never runs it, it only reads the download address, checksum and silent arguments from it. That does not work for every package. | On |

#### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Installer: | Drop-down list |  |  |

### Imported applications

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Get the new version... | Button | Shows the application on the search tab with the installers of its latest version, ready to import. The version that is on the content store stays; its installation tasks are not changed. |  |

## MicrosoftStoreImportPage

| Setting | Type | Explanation | Default |
|---|---|---|---|
| App name: | Text box | MaxLength 100 |  |
| or Microsoft Store product ID: | Text box | The product ID is the last part of the address of the app on apps.microsoft.com, for example 9NTXR16HNW1T. MaxLength 40 |  |

### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Check updates for imported packages | Button | Check if there are newer versions of the Store packages that were imported before to the selected content store. |  |
| Import latest Teams package | Button | Import the latest Microsoft Teams package to the selected content store, with the package option that installs the Office meeting add-in. |  |

## Windows App SDK runtime

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Silent installation (run elevated, for example while building the image): | Text box |  |  |
| Copy | Button | Copy this information including the download links to the clipboard |  |

## Extract MSIX bundle

### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Only show compatible packages | Check box |  | On |

## AppventiX Automated Packaging

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Download | Button | Open the download in the browser |  |

## Convert to AppGo

### New AppGo package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box | MaxLength 80 |  |
| Version: | Text box | The version of the application, for example 3.6.1. A later edit of the AppGo package adds a fourth part. MaxLength 40 |  |
| Application ID: | Text box | Identifies the application on the machines. Every version of the same application must have the same application ID: a newer version then replaces the older one. MaxLength 60 |  |
| Image type: | Drop-down list |  |  |
| Do not create shortcuts | Check box | The agent attaches the application without creating its shortcuts. Manage them with a Shortcuts user setting instead: right-click the package in App Delivery and choose Create managed shortcuts. |  |
| Include the profile files in the package | Check box | The source package has files for the profile of the user. Ticked: they are put in the AppGo package as an extra read-only folder (Program Files\AppGo User Data\<application ID>) and Export user settings adds a user setting that copies them to the user once. Not ticked: they are left out. Most applications create these files themselves the first time they start. |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Export user settings... | Button | Saves the user data of the package (registry of the user and profile files) as user settings in a .zip file. Import it in Workspace Control with Import from File and assign the user settings to the users of the application. Often not needed: most applications create their own user settings the first time they start. |  |

## Convert to MSIX

### New MSIX package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box | The name in the identity of the MSIX package: letters, digits, dots and dashes, 3 to 50 characters. Every version of the same application must have the same name: a newer version then replaces the older one. MaxLength 50 |  |
| Version: | Text box | One to four numbers of at most 65535, separated by dots, for example 3.6.1. MaxLength 23 |  |

## MSIX app attach disk options

### MSIX app attach disk options

| Setting | Type | Explanation | Default |
|---|---|---|---|
| VHD | Radio button | The MSIX package will be extracted into a VHD virtual disk. This disk will be attached to the agent so the MSIX package can be published for users. |  |
| Move MSIX package to backup folder after conversion | Check box | By default, the MSIX package is moved to a backup folder after being converted to the app attach format, hiding it from the inventory and causing the agent to skip it when pre-caching is enabled for the content store. | On |
| VHDX | Radio button | The MSIX package will be extracted into a VHDX virtual disk. This disk will be attached to the agent so the MSIX package can be published for users. | On |
| Dynamic disk size | Check box | Virtual disk that at any given time is as large as the actual data written to it. | On |
| Automatically determine disk size | Check box | The disk size will be automatically calculated based on the MSIX package size. | On |
| CIM | Radio button | A CIM disk is a new disk format which has very low overhead while mounting and unmounting. The size is always automatically determined. This disk will be attached to the agent so the MSIX package can be published for users. |  |
| Size in MB: | Text box |  |  |

## Create package

### Home

#### Package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Save Package | Ribbon button | Builds, signs and saves the package to the content store, including all shortcut changes |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| PACKAGE | List |  |  |
| New ▾ | Button | Add a shortcut to the package |  |

### Context menu

| Setting | Type | Explanation | Default |
|---|---|---|---|
| This package has no shortcuts yet. Click New to add one. | List |  |  |

### Package details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box |  |  |
| Package version: | Text box |  |  |
| Increase version number | Check box |  |  |

### Virtualization ❓

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable Registry Virtualization | Check box |  | On |
| Enable File System Virtualization | Check box |  | On |
| Redirect writes to profile | Check box | For applications that write files (settings, logs) to their own install folder, which is read-only in an MSIX package. Windows redirects these writes to the Packages folder in the users profile (InstalledLocationVirtualization). Requires Windows 10 2004 or later. |  |

### Package content

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Edit Registry | Button | Edits the registry of the package (Registry.dat) |  |
| Env. Variables | Button | Environment variables for all processes in the package (PSF EnvVarFixup) |  |
| File Associations | Button | File type associations of the shortcuts in the package |  |
| Edit Manifest | Button | Edits AppxManifest.xml with validation |  |

### Fixes

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Remove 1.4 Runtime Dependency | Button | Removes the Microsoft.WindowsAppRuntime.1.4 dependency and the desktop shortcut extension(s) that need it |  |

### Presentation

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Shortcut name: | Text box |  |  |
| Hide from start menu | Check box |  |  |
| Start menu folder: | Text box |  |  |

### Configuration

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Executable location: | Text box |  |  |
| Working directory: | Text box |  |  |
| Arguments: | Text box |  |  |
| Start child processes in package context | Check box |  |  |
| Script path: | Text box |  |  |
| Script arguments: | Text box |  |  |
| Run once | Check box |  |  |
| Show window | Check box |  |  |
| Wait for script to finish | Check box |  |  |
| Target package: | Drop-down list |  |  |
| Application entry: | Drop-down list |  |  |

## Edit Manifest

### Home

#### Manifest

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Save | Ribbon button | Validates and saves the manifest, the package window is refreshed when this window closes |  |
| Validate | Ribbon button | Checks the manifest for errors without saving it |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Click Validate to check the manifest. | List |  |  |

## MSIX Registry Editor

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Mark key for removal | Button | Toggle whether the agent removes this entire registry key (and all its subkeys) instead of creating it |  |

## Path for icon retrieval

### Icon Path

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Select icon from package: | Drop-down list |  |  |

## Create App-V package

### Home

#### Package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Save Package | Ribbon button | Writes the package as a new version to the content store, including all shortcut changes |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| PACKAGE | List |  |  |
| New | Button | Add a shortcut to the package |  |
| This package has no shortcuts yet. Click New to add one. | List |  |  |

### Package details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box | Display name of the package, also the name of the package folder and file on the content store |  |
| Package version: | Text box |  |  |
| Increase version number | Check box |  |  |
| Description: | Text box |  |  |
| Package ID: | Text box | The PackageId stays the same for every version of the package |  |

### Virtualization

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Allow writes to the virtual file system (Full VFS write mode) | Check box | For applications that write to their own program folder or to protected VFS locations. Requires App-V 5.1 or later. |  |

### Package content

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Edit Registry | Button | Edits the virtual registry of the package (Registry.dat) |  |
| Edit Manifest | Button | Edits AppxManifest.xml with validation |  |

### Presentation

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Shortcut name: | Text box |  |  |
| Location: | Drop-down list |  |  |
| Folder: | Text box | Folder in the location, for example the application name in the start menu (empty = directly in the location) |  |

### Configuration

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Target: | Text box | Executable in the package as token path ([{ProgramFilesX64}]\App\app.exe), or a path outside the package |  |
| Arguments: | Text box |  |  |
| Working directory: | Text box |  |  |
| Window: | Drop-down list |  |  |

## Deployment Configuration Editor

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enabled: | Check box |  |  |

### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enabled: | Check box |  |  |

## Edit AppGo package

### Home

#### Package

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Save Package | Ribbon button | Writes the package as a new version to the content store, including all shortcut changes |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| PACKAGE | List |  |  |
| New | Button | Add a shortcut to the package |  |
| This package has no shortcuts yet. Click New to add one. | List |  |  |

### Package details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Package name: | Text box |  |  |
| Current version: | Text box |  |  |
| New version: | Text box | The version is increased automatically: the fourth part counts the changes made to this package, the first parts stay the version of the application |  |
| Application ID: | Text box | The application ID stays the same for every version of the package |  |
| Image: | Text box |  |  |

### Shortcuts

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Do not create shortcuts | Check box | The agent attaches the application without creating its shortcuts. Manage them with a Shortcuts user setting instead: right-click the package in App Delivery and choose Create managed shortcuts. The shortcuts stay in the package, the Management Console uses them as the applications of the package. |  |

### Package content

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Edit Registry | Button | Edits the machine registry (HKEY_LOCAL_MACHINE) the package brings to a machine |  |

### Presentation

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Shortcut name: | Text box |  |  |
| Start menu folder: | Text box | Folder in the Start Menu, for example the application name (empty = directly in Programs). Use a backslash for a subfolder. |  |
| Also place the shortcut on the desktop | Check box |  |  |

### Configuration

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Target: | Text box | The path of the executable on the machine, for example C:\Program Files\Application\app.exe |  |
| Arguments: | Text box |  |  |
| Working directory: | Text box |  |  |

## Script Editor

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Script Type: | Drop-down list |  |  |
| Sign | Button | Sign this PowerShell script with a code-signing certificate (Authenticode). Required when the endpoint enforces the AllSigned execution policy or App Control constrained language mode. A signed script is re-signed automatically after it is edited and saved. |  |

## Select certificate

### Signing details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Select from installed certificates, a PFX or use Azure Artifact signing | Drop-down list |  |  |
| Timestamp Server: | Text box | Provide the url of the timestamp server from your certificate provider. With a timestamp the package will continue to work after the certificate has expired. |  |
| Selected PFX: | Text box |  |  |
| PFX Password: | Password box |  |  |

## Create Private Certificate

### New Certificate Details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Friendly Publisher name: | Text box |  |  |
| Publisher name: | Text box |  |  |
| Validity period: | Drop-down list |  |  |
| Select the content store to store the certificate (the certificate will be deployed to the machines automatically): | Drop-down list |  |  |
| Select the location to store the PFX file: | Text box |  |  |
| Install the certificate in the personal certificate store | Check box |  | On |

## Azure Artifact Signing Setup Wizard

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatic — sign in to Azure and create / select the signing account, certificate profile(s) and role assignment. | Radio button |  | On |
| Manual — I will enter the endpoint, account and certificate profile names from resources I already created in the Azure portal. | Radio button |  |  |
| Endpoint (region URL, e.g. https://weu.codesigning.azure.net/): | Text box |  |  |
| Code signing account name: | Text box |  |  |
| Certificate profile: | Text box |  |  |
| Subscription: | Drop-down list |  |  |
| Resource group: | Drop-down list |  |  |
| Code signing account (pick an existing one, or type a new name to create): | Drop-down list |  |  |
| Certificate profile (pick an existing profile, or type a new name to create): | Drop-down list |  |  |
| Assign me the signer and identity-verifier roles (so I can sign and create identity validations) | Check box | The selected account and certificate profile already exist — the roles were assigned when they were set up. Pick or type a new name to change this. | On |
| Content store to deploy the Private Trust root certificate to: | Drop-down list |  |  |
| Identity validation ID: | Text box |  |  |
