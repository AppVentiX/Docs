# Machine Groups

Machine Groups define the scope of your deployment and allow you to segment it by environment or device type, such as Production, Test or by machine collection (AVD\Citrix), or Entra ID laptops.

A Machine Group is built dynamically from an OU or group in Active Directory, or from Entra ID machines. For each Machine Group, you can configure agent settings and content stores.

You can find how to setup and configure machine groups in the [Quickstart - Create Machine Group(s)](../../quickstart/create-machine-groups.md)

## Friendly name

You can change the **Friendly Name** of an existing machine group.

## Changing the first OU of a machine group

Publishing tasks, package options and user settings that are limited to a machine group are linked to its first OU. When you change the first OU of a machine group, the Management Console warns you before you save. The warning lists the items that no longer apply to the machines of the machine group after you save, until you select the machine group in each of them again. Items for all machine groups and the App Masking and App Protect assignments are not affected.

The warning ends with the question **Do you want to use this OU selection?** If you want to keep the former first OU as the first OU, choose **No**. Then, in **Edit OUs...**, clear the other OUs and select them again after the first one.

## Active Directory group machine groups

A machine group that is based on an Active Directory group is matched on the SID of the group. A group is detected also when its name differs from its pre-Windows 2000 name.

## Agent settings of a machine group

When you close the agent settings of a machine group without clicking **Done**, the changes are discarded. When agent settings were changed but the machine group is not saved yet, the Management Console asks what to do: **Yes** saves the machine group now, **No** discards the changed agent settings, and **Cancel** goes back to the window.

See [Agent settings](../agent-settings/index.md) for the agent settings and [Machine groups and agent settings](../settings-machine-groups-agent/index.md) for every setting with its explanation.
