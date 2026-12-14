# Manage Machines

The Manage Machines page in the Management Console allows you to inventory machines and easily check which packages are deployed on a machine. You can compare machines with each other (check if they have similar packages deployed) and search packages by name.

![Manage Machines page overview](manage-machines-01.png)

You can right-click on a column header and set a filter to easily find the packages you are looking for.

You can select multiple packages and then click **Remove Package** to remove a package from the machine(s) in real-time (in the selected items ribbon menu). You can also filter machines to only see machines that are online. You will find this filter underneath the select machine group dropdown box.

Actions can be performed per machine (for example inventory or refresh) or per machine group (using the machine group actions ribbon menu).

If you have enabled more than one feature for a specific machine group, you will be asked which feature you want to inventory: App-V, MSIX, App Masking, App Protect, AppGo or Local Apps. You can switch the active feature at any time with the **Select active feature** dropdown box in the **Active Feature** group of the ribbon menu. You can manage the features side by side.

The inventory shows what AppventiX installed where. For AppGo and Local Installed Apps, see [AppGo](../appgo/index.md) and [Local Installed Apps](../local-installed-apps/index.md). In AppventiX 6.0 the inventory is faster in large environments.

With the **Process Inventory** button, you can inventory the processes on machines and close them with **End process** if needed (for example if you want to remove a package that is in use).

With the **User Inventory** button you can see in real-time which users are logged in and which packages they have published. You can also invoke a repair from there.

The **Event Inventory** will allow you to see all the latest events from the agent. You can select the time range: events from the past 24 hours, 7 days or 14 days.
