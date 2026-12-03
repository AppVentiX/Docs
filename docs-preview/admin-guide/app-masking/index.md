# FSLogix App Masking Management

Software compatibility with App-V and MSIX is very high. However, there are scenarios where applications must be installed directly on machines without using App-V or MSIX.

With FSLogix App Masking, you can control which user groups can see specific applications by hiding files and registry items. AppventiX makes it easy to centrally manage App Masking rules and assignments.

Open the **App Masking** tab. Click **Browse to Rule location** and place your rules and assignments in that folder. Then click **Refresh Rules** and drag the rules to a machine group to deploy them to all machines in that group. When a rule is unassigned, it is automatically removed from the machines.

You can also modify App Masking rules and assignments directly from the Management Console. Changes are automatically updated on the machines. The **Last Updated** time in the machine inventory clearly shows which rule set and assignments are currently active.

To enable App Masking management, enable the feature in the [Agent Settings](../agent-settings/index.md) for the machine group: under **General settings**, in the **Enable Features** group, check **Enable App Masking management**. This requires the FSLogix agent to be installed on the agent machine. You can also right-click a machine group on the **App Masking** tab and select **Enable AppMask Feature**.

## Managing rules

The **App Masking** tab has the buttons **Refresh Rules**, **Create new Rule**, **Edit Rule**, **Delete Rule** and **Browse to Rule location**. In **Available App Masking Rules** you drag rules to the machine groups on the right to create assignments. To unassign a rule, right-click it under the machine group and select **Unassign Rule**.

After you create a rule, assign it to the machine groups where the application is attached. The rule only works on machines with FSLogix Apps installed and App Masking management enabled.

When the rules are stored on Azure Blob storage, the FSLogix Rule Editor cannot save to it directly. The **App Masking rule editor** window downloads the rule to a local working folder. Edit the rule in the editor and use **Save As** to save the rule (`.fxr`) and its assignments (`.fxa`) together in that folder. Then click **Upload to store** to publish the files back to the store.

## AppGo

A hiding rule for App Masking is created from the console: right-click the AppGo package. See [AppGo](../appgo/index.md).

## Audit trail

Changes to App Masking rules are recorded in the [Audit Trail](../audit-trail/index.md).

For the settings in the App Masking rule editor, see [App Protect and App Masking settings](../settings-app-protect-masking/index.md).
