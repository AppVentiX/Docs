# Prelaunch and Postlaunch Settings

Managed Shortcuts can execute configurable actions before and after an application is started. These actions can, for example, be used to set registry values or copy files.

Linked user settings run for every user who gets the shortcut. To limit a linked user setting to user groups, give it its own user groups. See [Own user groups](#own-user-groups).

## Prelaunch

Linked user settings are processed before the application is started. Their Filters and Run Once settings are honored. Mapped drives and printers stay connected until no shortcut assigned to the user links them anymore. A linked user setting runs for every user who gets the shortcut.

Click **+ Add** to assign an item to the shortcut. A popup will be displayed with the items eligible to be assigned.

Select the item(s) you want to assign and click **Link selected**.

![Link user settings to this shortcut](user-settings-pre-post-launch.png)

!!! Important
    If an item was previously assigned to, for example, an AD Group, its assignments are removed when you link it to the managed shortcut.

    A popup asks whether to take the user groups over as the own user groups of the linked user setting. Click **Yes** to take them over: the user setting then runs only for users who get the shortcut and are a member of one of these groups. Click **No** to remove the user groups: the user setting then runs for every user who gets the shortcut. Click **Cancel** to not link the user setting.

    ![Click Yes or No](user-settings-pre-post-launch-1.png)

You can also create a new task from this window. Click **Create User Setting** to create a new External Tasks, Files and Folders, Registry Settings, Drive Mapping, Printer Mapping or Environment Variables user setting, place it in the Linked folder, and link it to this shortcut.

![Create User Setting](user-settings-pre-post-launch-2.png)

Create one of the types, enter the details and create when finished.

![Three options](user-settings-pre-post-launch-3.png)

## Postlaunch

Linked user settings are processed when the application has been closed. Their Filters and Run Once settings are honored. Mapped drives and printers stay connected until no shortcut assigned to the user links them anymore. A linked user setting runs for every user who gets the shortcut.

Click **+ Add** to assign an item to the shortcut. A popup will be displayed with the items eligible to be assigned.

Select the item(s) you want to assign and click **Link selected**.

![Link user settings to this shortcut](user-settings-pre-post-launch-4.png)

!!! Important
    If an item was previously assigned to, for example, an AD Group, its assignments are removed when you link it to the managed shortcut.

    A popup asks whether to take the user groups over as the own user groups of the linked user setting. Click **Yes** to take them over: the user setting then runs only for users who get the shortcut and are a member of one of these groups. Click **No** to remove the user groups: the user setting then runs for every user who gets the shortcut. Click **Cancel** to not link the user setting.

    ![Click Yes or No](user-settings-pre-post-launch-1.png)

You can also create a new task from this window. Click **Create User Setting** to create a new External Tasks, Files and Folders, Registry Settings, Drive Mapping, Printer Mapping or Environment Variables user setting, place it in the Linked folder, and link it to this shortcut.

![Create User Setting](user-settings-pre-post-launch-5.png)

Create one of the types, enter the details and create when finished.

![Three options](user-settings-pre-post-launch-3.png)

## Own user groups

A linked user setting can have its own user groups. Open the linked user setting and go to the **Assignments** tab. By default **Run for every user who gets the shortcut** is checked and the user setting runs for every user who gets the shortcut.

To limit it, clear the check box and add the user groups with **Add**. The user setting then runs only for users who get the shortcut and are also a member of one of these user groups. If you clear the check box but add no user group, a warning tells you the user setting would run for nobody.
