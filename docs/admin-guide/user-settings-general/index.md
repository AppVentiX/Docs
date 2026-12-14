# Configuring User Settings

User Settings allow you to manage the user workspace, including applying registry keys, drive mappings, printers, external tasks (with an embedded script editor), and group policies.

User Settings can be enabled in the [Agent Settings](../agent-settings/index.md) for the machine group:

![Enable user settings in agent settings](user-settings-general-01.png)

User Settings can be created and assigned to user groups:

![User settings assignment view](user-settings-general-02.png)

The **Everyone** group is a built-in AppventiX group which means the setting is applied to everyone. Just create your user setting and drag it to the treeview to create assignments based on user groups. New user groups can be added with **Add User Group**. Both Active Directory and Entra ID groups are supported.

You can also add and remove user groups in the user setting itself, on its **Assignments** tab. Changes on that tab are saved together with the user setting.

To switch a user setting off without touching its assignments, clear the **Enabled** check box of the user setting, or right-click it and choose **Disable User Setting**. While a user setting is disabled, the agents skip it and remove what it applied earlier, as if it was not assigned. The assignments stay in place. Select **Enable User Setting** (or check **Enabled**) to apply it again.

In each user setting there is a **Filters** tab. In this tab you can narrow the user setting down to a specific machine group, exclude user groups, add [reusable filters](../user-settings-filters/index.md), and configure when the user setting is applied. By default it is applied at login (**Apply at login**). You can also select **Apply at manual refresh** and **Apply at reconnect and unlock**.

---

## Tracked User Settings

The following user setting types are tracked:

- Group policies
- Drive mappings
- Printer mappings

**Tracked** means that when an assignment no longer applies, the setting is automatically reverted. For example, if you remove or unassign a drive mapping from a user group, the drive mapping is automatically removed from the user. This ensures that no manual cleanup is required when changing drive mappings, printer mappings, or policies.

![Tracked settings indicator](user-settings-general-03.png)

---

## RunOnce Setting

Some user settings have a **RunOnce** setting. This includes **Registry Settings**, which can be applied once per user. The registry entries are then applied once and what the user or the application changes afterwards is kept. This needs agent 6.0 or later: older agents apply the entries at every logon.

![RunOnce option](user-settings-general-04.png)

When enabled, the user setting is applied/executed for the user one time, like copying a file or importing a registry key. When the user setting is applied, a registry key is created in the AppventiX registry key:

![RunOnce registry key](user-settings-general-05.png)

All user setting activities are also logged in the AppventiX agent event log:

![User settings event log entries](user-settings-general-06.png)

---

## Managed Shortcuts

A **Shortcuts** user setting creates shortcuts for your users. See [Shortcuts](../user-settings-detailed/index.md#shortcuts) in the reference for the details. In AppventiX 6.0 you can:

- Create a shortcut only when its local target exists on the machine, with **Only create a shortcut when its local target exists on the machine**.
- Choose per shortcut whether it appears in the Start Menu, with the **Start Menu** column.
- Use an `.ico` file as the icon of a shortcut.

To start from a package, right-click the package in App Delivery and choose **Create managed shortcuts**. This gives you a **Shortcuts** user setting that is already filled in. See [Convert and edit packages](../package-editors/index.md).

---

## Creating Shortcuts with MSIX

Leveraging MSIX it is very easy to manage shortcuts. You can even add (script) files to the shortcut package. Just create a new package and select the **Create new shortcut** button. You can start any executable (with or without arguments). These can be executables you add to the package but they can also reside outside the package. For example, you can configure Edge to start a specific website.

![Shortcut package creation](user-settings-general-07.png)

Example of a package containing shortcuts:

![Package with shortcuts](user-settings-general-08.png)

Using the **Manage Content** button you can optionally add files to the package.

It is also possible to configure File Type Associations (FTAs) which point to files inside or outside the package.

Shortcut packages are assigned to user groups in the same way as other applications.

---

## Refresh and Execution Order

The Workspace Refresh shortcut in the Start menu allows users to refresh their workspace:

![Workspace Refresh shortcut](user-settings-general-09.png)

![Refresh shortcut icon](user-settings-general-10.png)

A progress will be displayed during refresh:

![Refresh progress display](user-settings-general-11.jpg)

By default, User Settings are applied only at login. If you want them to also apply when a user clicks **Refresh**, enable this option in the Filters tab for the User Setting:

![Enable refresh for user settings](user-settings-general-12.png)

**Execution Order** lets you control the sequence in which User Settings are applied. Settings with a lower value have a higher priority and are applied earlier.

![Execution order setting](user-settings-general-13.png)

![User settings overview with order](user-settings-general-14.png)
