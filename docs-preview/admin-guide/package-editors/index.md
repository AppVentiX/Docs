# Convert and edit packages

The Management Console converts App-V packages to MSIX and edits MSIX and App-V packages itself. You no longer need the MSIX Packaging Tool for the conversion, and you can change shortcuts, files and registry of an existing package without a separate tool. From a package you can also create a Shortcuts user setting that is already filled in.

All of this is in **App Delivery**. Most actions are in the right-click menu of a package. The entries follow the type of the package and your role: only users with the Admin or Operator role can edit packages.

For the settings of the packages themselves, see [Package settings](../settings-packages/index.md). For how MSIX packages are signed and published, see [MSIX](../msix/index.md) and [MSIX certificates](../msix-certificates/index.md). For the content stores that hold the packages, see [Manage content](../manage-content/index.md).

## Convert App-V to MSIX

The Management Console has its own converter. It makes an MSIX package from an App-V package: its files, registry, shortcuts and file types. Every shortcut starts through the launcher of the Package Support Framework, so shortcut arguments and the working directory are kept. Child processes stay inside the package, as they do with App-V.

The new package is signed and saved on the same content store. The App-V package and its publishing tasks are not changed.

1. In **App Delivery**, select one or more App-V packages.
2. Click **Convert to MSIX** in the **App-V Actions** group of the ribbon, or right-click the package and choose **Convert to MSIX**.
3. Check the name and version in the **New MSIX package** group (see the table below).
4. Read the text under **What the conversion does**. It shows what the conversion does with the package.
5. Click **Convert**.
6. When the conversion is done, click **Publish Now** to assign the MSIX package, or click **Close** to publish it later.

A conversion report is saved next to the new package.

| Setting | Description |
|---|---|
| **Package name:** | The name in the identity of the MSIX package: letters, digits, dots and dashes, 3 to 50 characters. Every version of the same application must have the same name, so a newer version replaces the older one. |
| **Version:** | One to four numbers of at most 65535, separated by dots, for example 3.6.1. The console tells you whether the version was taken from the name of the App-V package (check that it is the version of the application) or is the version of the App-V package (change it to the application version when you know it). |

When you select several App-V packages, each package gets the name and version shown in the window. To choose them yourself, or to see what the conversion does with a package, convert that package on its own.

If the console cannot read the publisher of the selected certificate, it asks you to select another certificate.

### Convert to a MSIX app attach disk

**Expand to AppAttach** in the **MSIX Actions** group of the ribbon turns an MSIX package into an MSIX app attach disk. The **MSIX app attach disk options** window asks for the disk type.

| Setting | Description |
|---|---|
| **VHD** | The MSIX package is extracted into a VHD virtual disk. The disk is attached to the agent so the MSIX package can be published for users. |
| **VHDX** | The MSIX package is extracted into a VHDX virtual disk. The disk is attached to the agent so the MSIX package can be published for users. Selected by default. |
| **CIM** | A CIM disk is a new disk format with very low overhead while mounting and unmounting. The size is always determined automatically. The disk is attached to the agent so the MSIX package can be published for users. |
| **Dynamic disk size** | A virtual disk that at any given time is as large as the actual data written to it. On by default. |
| **Automatically determine disk size** | The disk size is calculated from the MSIX package size. On by default. |
| **Size in MB:** | The disk size when you do not use automatic sizing. The default is 2000. Enter a number only. |
| **Move MSIX package to backup folder after conversion** | By default, the MSIX package is moved to a backup folder after it is converted to the app attach format. This hides it from the inventory and makes the agent skip it when pre-caching is enabled for the content store. On by default. |

## The MSIX editor

To create a package, click **Create Package** in the **Packages** group of the ribbon and choose **MSIX package**. To change an existing package, select it and click **Edit Package**, or use **Edit Package** in the right-click menu.

The editor has navigation on the left and one **Save Package** button.

### Layout

| Area | Description |
|---|---|
| **PACKAGE** | Two entries: **Package settings** and **Package files**. |
| **SHORTCUTS** | The shortcuts of the package, with their number. The **New** button adds a shortcut. The button next to a shortcut removes it from the package. A dot marks a shortcut that is not saved to the package yet. |
| Right side | The pane of the item you selected. |

Your changes are kept when you select another item. Nothing is written to the package until you click **Save Package**.

### Package settings

The **Package settings** pane holds the name, version, logo and content of the package.

| Setting | Description |
|---|---|
| **Package name:** | The name of the package. |
| **Package version:** | The version of the package. Enter four numbers, for example 1.2.3.4. |
| **Increase version number** | Raises the version number. On by default. |
| **Package logo** | Select a PNG file or an icon for the package logo. |
| **Enable Registry Virtualization** | By default, AppData files and HKCU registry values are redirected to the Packages folder in the user's profile. Clear the check boxes to write the AppData and HKCU registry values to the original location. On by default. |
| **Enable File System Virtualization** | The same, for AppData files. On by default. |
| **Redirect writes to profile** | For applications that write files (settings, logs) to their own install folder, which is read-only in an MSIX package. Windows redirects these writes to the Packages folder in the user's profile (InstalledLocationVirtualization). Requires Windows 10 2004 or later. Off by default. |

The **Package content** group has four buttons:

| Button | Description |
|---|---|
| **Edit Registry** | Edits the registry of the package (Registry.dat). |
| **Env. Variables** | Sets environment variables for all processes in the package (PSF EnvVarFixup). |
| **File Associations** | Edits the file type associations of the shortcuts in the package. |
| **Edit Manifest** | Edits AppxManifest.xml with validation. |

### Package files

The **Package files** pane lists the files of the package.

1. Click **Open in Explorer**. An Explorer window opens where you can change the package's files and folders. Place new files in the VFS folder.
2. Make your changes, return to the editor and click **Refresh** to reload the list.

### Shortcuts

Click **New** and choose the shortcut type: **Executable**, **Website**, **Script**, **Linked** or **Custom**. The shortcut is added to the package when you select another item or click **Save Package**. To discard a new shortcut, use the remove button next to it in the list.

| Setting | Description |
|---|---|
| **Shortcut name:** | The name of the shortcut. Special characters are not allowed, and the name must be unique in the package. |
| **Hide from start menu** | Hides the shortcut from the Start menu. |
| **Shortcut icon** | Select a PNG file or an icon. Selecting an executable also uses its icon. |
| **Start menu folder:** | The Start menu folder of the shortcut. |
| **Executable location:** | A path to an executable in the package VFS or to a locally installed executable. |
| **Working directory:** | The working directory of the executable. |
| **Arguments:** | The arguments of the executable. |
| **Start child processes in package context** | Starts child processes inside the package. |
| **Script path:** | The script of a **Script** shortcut. Copy the script to the VFS folder and select it from there, or select a full path outside the package. |
| **Script arguments:**, **Run once**, **Show window**, **Wait for script to finish** | How the script runs. |
| **Target package:**, **Application entry:** | For a **Linked** shortcut: the package and the application it points to. You can hide shortcuts of the target package and use linked shortcuts to control which shortcuts appear for each user group. |

If a script is not signed, the console asks whether you want to sign it now, because unsigned scripts may not run depending on the execution policy.

### Manifest editor

**Edit Manifest** opens AppxManifest.xml in a text editor. Changes are saved to the manifest of the opened package. The package name, version, logo and publisher are set from the package settings when you click **Save Package**, so change them there.

| Button | Description |
|---|---|
| **Save** | Validates and saves the manifest. The package window is refreshed when the manifest window closes. |
| **Validate** | Checks the manifest for errors without saving it. |

The results list shows the result of a validation: either **No problems found.** or the number of errors and warnings. Double-click a result to go to its line. Press Ctrl+F to search in the manifest. The status bar shows the line and column of the cursor.

The validation checks, among other things:

- The root element is `Package` in the right namespace, and every namespace in IgnorableNamespaces is declared.
- The `Identity` element exists. Its Name is 3 to 50 characters (letters, digits, dots and dashes), its Version has four numbers from 0 to 65535, and its ProcessorArchitecture is x86, x64, arm, arm64 or neutral.
- The `Properties` element exists.
- The package has at least one application (shortcut), and every Application Id starts with a letter, contains only letters, digits and dots (at most 64 characters) and is used once.
- The executables and images that the manifest refers to are in the package.

If the manifest is not valid XML, you cannot save it. If it has validation errors, the console warns that the package cannot be built until they are fixed and asks whether to save anyway.

### Registry

**Edit Registry** opens the **MSIX Registry Editor** with the registry of the package (Registry.dat). If the package has no Registry.dat yet, the console tells you to create registry entries through your package to generate the file.

- The tree shows the keys, the list shows the values with their **Name**, **Type** and **Data**.
- Use **Add Key**, **Add Value**, **Edit Value** and **Delete**, or the right-click menus. A key name cannot contain a backslash: add nested keys one level at a time.
- **Mark key for removal** makes the agent remove the entire key and all its subkeys instead of creating it. If the key still has values or subkeys configured, the agent removes the key first and then applies those values and subkeys again.
- Click **Save Changes** to apply your changes and close the editor.

Data is checked by type: REG_DWORD must be a whole decimal number between -2147483648 and 2147483647, REG_QWORD a whole decimal number, and REG_BINARY hexadecimal byte pairs, for example 01 0A FF.

### Environment variables

**Env. Variables** opens **Package Environment Variables**. The variables apply to all processes in the package and are set by the PSF EnvVarFixup. Use **Add Variable** and **Remove Variable**, then **Save**.

| Column | Description |
|---|---|
| **Variable Name** | The variable name, matched as a regular expression. A plain name works as is. |
| **Value** | The value returned to the application. `%variables%` in it are not expanded. When reading from the package registry, this is the fallback value. |
| **Read from package registry** | Reads the value from the package registry (HKCU\Environment first, then HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment). The value is used when it is not found. |

Keep these limits in mind:

- The variables only apply to applications started through the PSF (PsfLauncher), for example the shortcuts created in the Management Console. The window lists the applications that are not started through the PSF.
- The fixup answers the application's GetEnvironmentVariable calls. `%VARIABLE%` in cmd or batch files, and applications that read the complete environment block, do not see these values.
- The application cannot change a configured variable, unless it is read from the package registry.

### Remove the Windows App Runtime 1.4 dependency

The **Fixes** group appears when the package depends on the Microsoft.WindowsAppRuntime.1.4 framework. The MSIX Packaging Tool adds this dependency for desktop shortcuts. When the application itself does not use the Windows App SDK, you can remove it.

1. Click **Remove 1.4 Runtime Dependency**. This removes the dependency and the desktop shortcut extension(s) that need it. Start menu shortcuts are not affected.
2. Confirm the question. Only continue when the application itself does not use the Windows App SDK.
3. Click **Save Package** to apply the change.

### Save the package

Click **Save Package**. The console builds the package, signs it and saves it to the content store, including all shortcut changes. After the save, click **Publish Now** to assign the package immediately, or **Close** to publish it later. If you close the editor with unsaved changes, the console asks whether to close without saving.

## The App-V package editor

To create a package, click **Create Package** in the **Packages** group of the ribbon and choose **App-V package**. To change an existing package, select it and click **Edit Package**. The layout is the same as in the MSIX editor: **PACKAGE** with **Package settings** and **Package files**, and a **SHORTCUTS** list with a **New** button.

**Save Package** writes the package as a new version to the content store, including all shortcut changes. The new version has a new VersionId and the same PackageId. If the package has no shortcuts, or if folders under Root\VFS are not known to App-V, the console warns you before it saves.

### Package settings

| Setting | Description |
|---|---|
| **Package name:** | The display name of the package. It is also the name of the package folder and file on the content store. Do not use the characters `\ / : * ? " < > |`. |
| **Package version:** | The version of the package. |
| **Increase version number** | Raises the version number. |
| **Description:** | The description of the package. |
| **Package ID:** | The PackageId. It stays the same for every version of the package and cannot be changed. |
| **Allow writes to the virtual file system (Full VFS write mode)** | For applications that write to their own program folder or to protected VFS locations. Requires App-V 5.1 or later. |

The **Package content** group has **Edit Registry**, which edits the virtual registry of the package (Registry.dat) in the same registry editor as above, and **Edit Manifest**, which edits AppxManifest.xml with validation.

### Package files

Files under Root\VFS\\<known folder\> appear in that Windows folder: ProgramFilesX64 is C:\Program Files, ProgramFilesX86 is C:\Program Files (x86), and Common AppData is C:\ProgramData. AppData, Windows, System and Fonts are also known folders. Other folder names under Root\VFS do not work.

1. Click **Open in Explorer**. It shows Root\VFS with the most used folders prepared. Unused ones are left out of the package.
2. Put the application in a subfolder, for example ProgramFilesX64\\<application\>.
3. Return to the editor and click **Refresh**.

### Shortcuts

| Setting | Description |
|---|---|
| **Shortcut name:** | The name of the shortcut. Do not use the characters `\ / : * ? " < > |`. |
| **Shortcut icon** | Select an .ico, .png or executable file. Selecting the target executable also uses its icon. |
| **Location:** | Where the shortcut is created, for example **Start menu (current user)**. |
| **Folder:** | The folder in the location, for example the application name in the Start menu. Leave it empty to put the shortcut directly in the location. |
| **Target:** | The executable in the package as a token path (`[{ProgramFilesX64}]\App\app.exe`), or a path outside the package (a UNC path or a local path). |
| **Arguments:** | The arguments of the executable. |
| **Working directory:** | The working directory of the executable. |
| **Window:** | **Normal**, **Maximized** or **Minimized**. |

A shortcut needs a target, and a package cannot contain two shortcuts with the same file name in the same folder.

### Deployment Configuration Editor

The **Deployment Configuration Editor** edits the deployment configuration file of an App-V package.

| Area | Description |
|---|---|
| **Shortcuts** | Turn shortcuts on or off with **Enabled:**. Use **Add**, **Edit** and **Delete** on the list of shortcuts (**Shortcut Path** and **Target**). |
| **File Type Associations** | Turn file type associations on or off with **Enabled:**. Use **Add**, **Edit** and **Delete** on the list (**Extension**, **ProgId** and **Description**). |
| **XML Source** | The XML of the file, which you can edit directly. Press Ctrl+F to search. |

Use **Save** to save the file and **External Editor** to open it in an external editor. The external editor is not available for files stored on Azure blob storage.

If a file has no shortcut list, the package's own shortcuts are used, and a shortcut you add replaces all of them. The same applies to the file type association list. If the list is empty, no shortcuts (or file types) are created for the package.

The editor checks the file before it saves. The App-V client does not accept a file with problems, and a package with a file the client does not accept is not added to the machines. The editor offers to repair a broken layout, and asks for confirmation if you save a file the client does not accept.

## Create managed shortcuts from a package

A managed shortcut is a shortcut you control with a **Shortcuts** user setting instead of the shortcuts the agent creates from the package. The setting is filled in from the package, so you do not enter each application by hand.

1. In **App Delivery**, right-click the package.
2. Choose **Create managed shortcuts**.

For an AppGo package, select **Do not create shortcuts** when you convert or edit the package. The agent then attaches the application without creating its shortcuts, and you manage them with this **Shortcuts** user setting instead.

You need a machine group first: user settings are part of Workspace Control, which is available once a machine group exists. Only users with the Admin or Operator role can create user settings. If the package has no applications with a target that can be worked out, the console cannot make shortcuts and tells you which ones it skipped.

For more on user settings, see [User settings in detail](../user-settings-detailed/index.md). For AppGo packages, see [AppGo](../appgo/index.md).
