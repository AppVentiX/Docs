# Export and Import User Settings

Starting with version 5.3.x, AppventiX supports exporting and importing user settings, making it easier to migrate configurations between different AppventiX sites.

## Export User Settings

To export one or more User Settings, select the items you want to export. Right-click and select **Export selected User Settings**.

![Export User Settings](user-settings-import-export.png)

Select a folder for the export files and click **Select Folder**.

![Select a target location](user-settings-import-export-1.png)

You can click **Yes** to open the folder location or **No** to close the confirmation popup.

![Click Yes or No](user-settings-import-export-2.png)

The selected items will be stored in a ZIP-file.

![Exported files](user-settings-import-export-3.png)

## Import User Settings

To import one or more User Settings from a previous export, right-click and select **Import User Settings**. You can also use **Import from File** in the **Workspace Control** ribbon. To import into a folder, right-click the folder and select **Import User Settings in this Folder**.

![Import User Settings](user-settings-import-export-4.png)

Select the ZIP-file from a previous export and click **Open**. You can import a ZIP-file of this or another site, made with **Export selected User Settings**, Convert to AppGo or the Capture Tool.

![Open ZIP-file](user-settings-import-export-5.png)

Next, select the items you want to import into the current configuration. The list shows the **Name**, **Description**, **Type**, **Folder**, **Assigned to**, **Policy files** and **Status** of each item. Choose how the Ids are handled:

* **Generate new Ids - every user setting is imported as a new copy, nothing is overwritten** - This is the default. The **Status** column shows **New copy (original is kept)** for items that already exist.
* **Keep the Ids from the export - a user setting that already exists here is overwritten** - The **Status** column shows **Exists - will be overwritten** for items that already exist. Before the import starts you are asked to confirm that the existing user settings are overwritten. This cannot be undone.

Check **Also import the user group assignments from the export** to take the assignments along. It is checked by default. User groups that are not yet known on this site are added to it.

If you started the import on a folder, all imported user settings are placed in that folder.

Group policy ADMX/ADML files are only added when they are missing.

Click **Import selected**.

![Click Import Selected](user-settings-import-export-6.png)

When the import succeeds, click **Close**.

![Click Close](user-settings-import-export-7.png)

## Import from AppventiX Store

AppventiX offers a set of basic settings getting you started with a minimal Windows baseline as well as some helpful configuration options.

Visit [Default User Settings](../user-settings-default/index.md)