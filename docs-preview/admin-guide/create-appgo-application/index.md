# Create an AppGo Application

Starting with version 6.x, every AppventiX Management Console installation includes the AppGo Capture Tool. Use this tool to create and modify AppGo packages.

You can create a new AppGo application with the [Automated Packaging](https://docs.appventix.com/AutomatedPackaging/) tool, or manually with the AppGo Capture Tool. This page describes the manual method.

You can find the AppGo Capture Tool in the following location:

`C:\Program Files\AppVentiX\AppVentiX Central View\Resources\CaptureTool\AppGo Capture Tool.exe`

Copy the tool to a clean packaging machine and run it as an administrator.

![Run as administrator](create-appgo-application.png)

## Prepare your machine

Before you start a capture, stop the background services on the packaging machine. If they keep running, files and registry keys that are not related to your application can end up in the package and make it unnecessarily large.

Click **Stop background services**.

![Stop background services](create-appgo-application-1.png)

If the tool reports that Windows is waiting for a restart, restart the machine first.

![Restart the machine](create-appgo-application-2.png)

After the restart, start the tool again. Some services may be running or enabled again. If so, click **Stop background services**.

![Stop background services after the restart](create-appgo-application-3.png)

When the tool shows **This machine is ready for a capture**, you can continue.

![Ready to continue](create-appgo-application-4.png)

Choose one of these three options:

- [New package from an installer](#new-package-from-an-installer)
- [New package from WinGet](#new-package-from-winget)
- [Update an existing package](#update-an-existing-package)

## New package from an installer

Select **New package from an installer** and click **Next**.

![Start new package from an installer](create-appgo-application-5.png)

Configure the following settings:

- **Setup file**: Click **Browse...** and select the installer. Leave this field empty to install the application by hand.
- **Arguments**: Enter the arguments for a silent installation, or leave this field empty to run the installer interactively.
- **Package name**: Change the pre-filled name if needed.
- **Output folder**: Change the folder where the package is saved, if needed.
- **Image format**: Select **VHDX** or **CIM**.

Click **Start capture** when ready.

![Set values](create-appgo-application-6.png)

If you entered arguments for a silent installation, the application is installed silently. Otherwise, complete the installation yourself.

Some installers continue in the background. When the installation is completely finished, click **Installation finished**.

![Installation finished](create-appgo-application-7.png)

On the **Review the package** screen, you can change the **Name**, **Version**, and **Application ID**.

Check the shortcuts, folders, files, registry items, and services on the tabs. Clear the check box of any item that you don't want in the package.

![Review the package](create-appgo-application-8.png)

If user settings are detected, the tool shows a notification. Click **More information** to view the details.

![User settings](create-appgo-application-9.png)

User settings are not included in the package and are usually not needed, because the application creates them when a user first starts it. If users should start with preconfigured settings, click **Export...** and use the exported data to create an AppventiX user setting. Click **Close** when finished.

![Export user settings](create-appgo-application-10.png)

Click **Create package**.

![Create package](create-appgo-application-11.png)

When the package is ready, the tool shows the package folder and the files that were created.

![The package is ready](create-appgo-application-14.png)

Click **Open the package folder** to open the folder that contains the package in File Explorer.

![Created application](create-appgo-application-13.png)

Click **Open the capture report** to view details about the capture.

![Open the capture report](create-appgo-application-15.png)

Click **Close** when finished.

![Close](create-appgo-application-12.png)

## New package from WinGet

Use this option to select an application from WinGet and convert it to an AppGo package. The application is installed silently.

Select **New package from winget** and click **Next**.

![New package from WinGet](create-appgo-application-16.png)

Enter all or part of the application name in the **Application from winget** field and click **Search**.

![Search WinGet application](create-appgo-application-17.png)

Select the application you want to convert. Change the **Package name**, **Output folder**, and **Image format** if needed.

Click **Start capture** when ready.

![Select application](create-appgo-application-18.png)

On the **Review the package** screen, you can change the **Name**, **Version**, and **Application ID**.

Check the shortcuts, folders, files, registry items, and services on the tabs. Clear the check box of any item that you don't want in the package.

![Review the package](create-appgo-application-19.png)

If user settings are detected, the tool shows a notification. Click **More information** to view the details.

![User settings](create-appgo-application-9.png)

If needed, click **Export...** to export the user settings. Click **Close** when finished.

![Export user settings](create-appgo-application-20.png)

Click **Create package**.

![Create package](create-appgo-application-21.png)

Click **Open the package folder** to open the folder that contains the package in File Explorer.

![Open the package folder](create-appgo-application-23.png)

Click **Open the capture report** to view details about the capture.

Click **Close** when finished.

![Close](create-appgo-application-22.png)

## Update an existing package

Use this option to create a new version of an existing AppGo package. The tool places the package on the machine, and you then run an update or change the application. The new version keeps the same application ID.

Select **Update an existing package** and click **Next**.

![Update an existing package](create-appgo-application-24.png)

Configure the following settings:

- **Package to update**: Click **Browse...** and select the `*.appgo.json` file of the existing package. Then select **Run an installer or do it by hand** or **Install a winget package**.
- **Setup file**: If you run an installer, click **Browse...** and select it. Leave this field empty to make the changes by hand.
- **Arguments**: Enter the arguments for a silent installation, or leave this field empty to run the installer interactively.
- **Output folder**: Click **Browse...** to select a different folder, if needed.

You can't change the **Package name** and **Image format** when you update a package.

Click **Start capture** when ready.

![Start capture](create-appgo-application-25.png)

If you entered arguments for a silent installation, the update is installed silently. Otherwise, complete the installation yourself.

When the installation is completely finished, click **Installation finished**.

![Installation finished](create-appgo-application-26.png)

If user settings are detected, the tool shows a notification. Click **More information** to view the details.

![More information](create-appgo-application-27.png)

Review the package and change the **Version** if needed. The **Name** and **Application ID** can't be changed. When finished, click **Create package**.

![Create package](create-appgo-application-28.png)

Click **Open the package folder** to open the folder that contains the package in File Explorer.

![Open the package folder](create-appgo-application-30.png)

Click **Open the capture report** to view details about the capture.

![Open the capture report](create-appgo-application-29.png)

Click **Close** when finished.

![Close](create-appgo-application-31.png)

## Next steps

After you create or update a package:

1. If the output folder is not on the content store, copy the package folder to the content store.
2. In the Management Console, click **Refresh Content** and publish the package to a user group.
3. Optional: right-click the AppGo package in the Management Console to edit its content, such as the shortcuts, or to create an App Mask rule that hides the application files from users the package is not published to.
4. Before the next capture, restore the packaging machine to its clean state, for example by reverting to a snapshot.