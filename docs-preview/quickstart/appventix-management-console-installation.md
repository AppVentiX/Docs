# AppventiX Management Console Installation

## Requirements

Before installing, ensure the following requirements are met:

- The machine must have a 64-bit OS (Server OS or Client OS)
- The configuration and content store must be accessible and configured correctly
- The machine may not be a Domain Controller

## Download

Download the latest version directly from [https://download.appventix.com/latest](http://download.appventix.com/latest),
or click the **Download** button in the top-right corner of the [AppventiX website](https://appventix.com).

![Download AppventiX](images/appventix-management-console-installation/appventix-management-console-installation-01.png)

## Install AppventiX Management Console

Extract `AppventiX Management Console.msi` from the downloaded zip file, then open it to start the installer.

Click **Next** to begin.

![Begin with the installation](images/appventix-management-console-installation/appventix-management-console-installation-02.png)

Read the End-User License and click **Next** to continue.

![Accept Terms and Install](images/appventix-management-console-installation/appventix-management-console-installation-03.png)

Click **Install** to start the installation.

![Start the actual installation](images/appventix-management-console-installation/appventix-management-console-installation-04.png)

Approve the UAC prompt if it appears.

![Approve UAC prompt](images/appventix-management-console-installation/appventix-management-console-installation-05.png)

Click **Finish** to complete the installation.

![Finalize the installation](images/appventix-management-console-installation/appventix-management-console-installation-06.png)

## Start the Management Console

Launch AppventiX Management Console from the shortcut added to your Start Menu.

![Open AppventiX Management Console in the Start Menu](images/appventix-management-console-installation/appventix-management-console-installation-07.png)

On first launch (no existing configuration), the Management Console settings window will open.

![Management Console settings window](images/appventix-management-console-installation/appventix-management-console-installation-08.png)

Choose the configuration store type that matches your setup:

* [Azure Blob Storage](../admin-guide/azure-blob-storage/index.md) - no Active Directory dependency, accessible outside your network
* [SMB Share](../admin-guide/smb-share/index.md) - standard Windows file share, DFS, or storage vendor share

!!! note
    Make sure you have configured either one of the above configuration stores before continuing with the next steps.

You can optionally enter a site name. When all details are complete, click **Save**.

![Save the Management Console settings](images/appventix-management-console-installation/appventix-management-console-installation-09.png)

AppventiX Management Console is now ready to use.

![AppventiX Management Console](images/appventix-management-console-installation/appventix-management-console-installation-10.png)

> [QuickStart: Continue with the Machine Group](create-machine-groups.md)