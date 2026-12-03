# App Protect Setup and Best Practices

AppventiX makes it easy to set up and manage Microsoft App Control for Business (formerly known as Windows Defender Application Control, or WDAC) or AppLocker. In AppventiX 6.0 both are shown together under one name, App Protect, and are managed from the **App&nbsp;Protect** tab in the Management Console. App Control for Business controls which applications are allowed to run on your devices, while AppLocker controls which applications are allowed to run for your users. Only explicitly trusted applications can execute, which results in a very secure workspace because users cannot run processes that are not covered by an allow policy.

From a single interface you can create and manage policies, collect triggered application events from your clients, and build new policies based on those events. Changes to App Control policies are recorded in the [Audit Trail](../audit-trail/index.md).

---

## Before You Start

Make sure both the Management Console and the Agent are updated to version 5.0.26 or later to use App Control and 5.4.32 or later to (also) use AppLocker. You can download the latest version from [https://download.appventix.com/latest](https://download.appventix.com/latest).

Start with a test environment rather than your entire production environment. Each AppventiX Agent reports back triggered events, and a large environment can quickly generate an overwhelming amount of data. Start small, create your initial policies, and test thoroughly before rolling out to production.

!!! warning
    The machine on which AppventiX Management Console is installed must be Server 2022 or higher if you want to enable and configure App Control. It will not work on a lower version due to the lack of support by Microsoft.

---

## Enabling App Protect

You have two options to enable App Control and AppLocker: directly from the App Protect pane, or through the Machine Group settings. Make sure you have permission to edit and change Machine Groups.

### Option 1: From the App Protect Pane

Click the **App Protect** tab in the Management Console. On the left, in **Available App Protect Policies**, you will see your policies (once created). On the right, in **AppProtect-enabled machine groups and their assigned policies**, you will see the Machine Groups configured in AppventiX.

Right-click a Machine Group and select **Enable AppControl Feature**.

The **Select App Control type** window asks how you want to manage application control for this Machine Group:

- **Microsoft App Locker**: rules per user group (Active Directory or Entra ID). Standard users are restricted, administrators keep full access. You start from a default policy that allows Microsoft applications and processes, and add your own rules per user group.
- **Microsoft App Control for Business**: machine-wide policies that Windows enforces in the kernel (Code Integrity). They apply to every user, including administrators, and also to services and drivers. You start from a base policy that allows Microsoft applications and processes, and add your own supplemental policies. This gives strong machine-based protection, but takes a bit more work to implement than AppLocker.

You can change this later in the App Protect settings. Both types can be enabled at the same time, but then you have two sets of policies to manage.

![Enable App Control from the App Protect pane](app-control-01.png)

### Option 2: From Machine Group Settings

Go to the **Machines & Inventory** tab and click the **Machine Group** button in the toolbar. Select your environment (preferably a test environment) and click **Configure Agent for selected Machine Group**. Under **General settings**, in the **Enable Features** group, check **Enable App Protect management**. By default the Machine Group operates in Learning Mode, so you can create policies based on the audit events collected centrally.

![Enable App Control in Machine Group settings](app-control-02.png)

Repeat this step for each Machine Group you want to enable.

On the **App Protect** tab, in the **General App Protect settings** group, you can fine-tune the history and event collection settings:

1. **Number of days to retain App Protect block and audit history (days)**: 7 by default. Older data is purged.
2. **Interval to check for new App Protect block and audit events (seconds)**: 1800 (30 minutes) by default. Only new events triggered since the last retrieval are added to the log.
3. **Inventory App Protect events**: on by default. When you turn it off, no audit or block events are inventoried and they are not visible in the App Protect Log.
4. **Enable App Control (machine wide policies)**: App Control for Business policies, a base policy per Machine Group plus the assigned supplemental policies, applied to the whole machine (all users).
5. **Enable App Locker (user group based rules)**: AppLocker policies. The rules apply to the user groups you select when you assign the policy to the Machine Group.
6. **Only allow signed App Control policies**: when enabled, the Management Console blocks assigning unsigned App Control policies to this Machine Group. Use this if you sign your policies.

![App Protect history and event collection settings](app-control-03.png)

If you enable both AppLocker and App Control for Business, a message appears. We recommend choosing only one of the two. Read the message and click **Close**.

![Enable App Control for Business and AppLocker](app-control.png)

The text after the Machine Group name shows which option is enabled. You can enable App Control for Business for one Machine Group and AppLocker for another, but we do not recommend this because of the extra administrative work.

![App Control or AppLocker](app-control-1.png)

After enabling the feature, restart the agent service or the machine to activate it.

### Learning Mode and Enforced Mode

When a Machine Group is initially enabled for App Protect, it starts in **Learning Mode**. Nothing is blocked, everything is allowed to run, and events are written to the event log so you can build your policies.

When you have configured all your policies, switch a Machine Group to **Enforced Mode**. In this mode all applications that are not allowed to run are blocked.

You can switch between Learning Mode and Enforced Mode at any time by right-clicking the Machine Group and selecting **Enable Learning mode** or **Enable Enforced mode**. For a Machine Group with AppLocker enabled, the menu shows **Enable Learning mode (AppLocker)** and **Enable Enforced mode (AppLocker)**. For App Control for Business, **Edit Base Policy** opens the base policy of the Machine Group.

![Switch between Learning Mode and Enforced Mode](app-control-04.png)

---

## Understanding the Default Behavior

With App Protect enabled, nothing is blocked by default. The agent starts collecting events from the Windows event log and reports them back to the Management Console for review.

### Generating Events

Log into a machine as a user and start several applications, open files, and perform normal work. Alternatively, enable the feature and let it run in the background during daily use.

### Speeding Up the Sync

Events are synced automatically in the background. To investigate a specific event in the Management Console right away, you can trigger a manual sync. On the client, open the Start Menu and select **Refresh Workspace**.

![Refresh Workspace in the Start Menu](app-control-05.png)

A popup shows the sync progress. Click **Show progress** for more detail.

![Refresh Workspace progress](app-control-06.png)

!!! note
    This sync happens automatically. The manual method only speeds it up.

### Reviewing Events in the Management Console

After some time has passed, open the **App Protect Log** in the Management Console to see the events triggered by your users. Click **Refresh Log** to load the latest data, or use **Select a Time Range** to filter by a specific period. The **Type** column will show you if the rule was detected by App Control for Business or AppLocker. Use **Show hidden columns** to see more columns, and **Export to PDF** or **Export to Excel** to export the log.

![App Protect Log](app-control-07.png)

The log also shows:

- The scripts and installers that App Control stopped through script enforcement.
- The AppLocker events for packaged apps.

For AppLocker events on a mapped network drive, the log reports the UNC path (`\\server\share\...`) of the file. If the UNC path is unknown, because the user had logged off before the agent collected the event, you get a warning when you create a rule from the event (see [AppLocker path rules and network drives](#applocker-path-rules-and-network-drives)).

### Keeping Known Noise Out of the Log

Use excluded keywords to keep events you cannot solve with a rule out of the log, for example the AMSI provider of an antivirus product that App Control always logs as blocked.

- To exclude from an event, select it in the log and click **Exclude from future logs**. The file name of the event is added as an excluded keyword. If the event has no file name that can be used, add the keyword by hand.
- To manage the list, click **Manage Exclusions** in the **Exclusions** group of the **App Protect Log** ribbon. In the **App Protect Log Exclusions** window, type a file name or part of a file path in the text box (for example `SentinelAmsi64.dll`) and click **Add Keyword**. The list shows who added each keyword and when. Select a keyword and click **Remove Selected** to remove it.

How exclusions work:

- An event is excluded when the path of the blocked file contains the keyword (not case sensitive). The process that loaded the file is not checked.
- The list applies to App Control and AppLocker events of all Machine Groups. Agents no longer collect the matching events, and the events are hidden from the log.
- The Management Console hides the events at once. Agents apply a change after their next refresh cycle and App Control inventory. After you remove a keyword, its events return as far as Windows still has them.
- A keyword also hides real blocks of matching files, so keep keywords specific.
- Only users with the Admin role can manage the exclusions.

---

## User Mode vs Kernel Mode

This option only applies to App Control for Business, not to AppLocker.

Windows runs software on two separate levels:

- **User Mode** is where everyday applications run: browsers, Office, business applications, and essentially everything you deploy through an installer or package. These programs have limited privileges and cannot directly access hardware or critical system components.
- **Kernel Mode** is the domain of drivers and system components that have direct access to hardware and the Windows core, such as printer drivers, network drivers, antivirus kernel components, or storage controllers. Software at this level runs with the highest privileges, which makes strict control through policies especially valuable.

When you create a policy, checkboxes determine where the rule applies. Standard applications (`.exe`, `.msi`, `.msix`) fall under User Mode; drivers (`.sys`) and kernel components fall under Kernel Mode. In most cases you can leave both checked and Windows applies the rule at the appropriate level. To deliberately limit the scope, for example to manage only applications while managing drivers through a separate policy or other tooling, uncheck one of the two.

![User Mode and Kernel Mode options](app-control-08.png)

---

## Rule Types

When creating a policy you decide how to identify the application you want to allow or block. Each rule type has its own trade-off between security and flexibility.

- **Publisher** rules trust applications based on their digital signature. This is the most flexible option: as long as the software is signed by the same publisher, updates are automatically allowed without policy changes. Ideal for commercial software that is regularly updated. Can be combined with product name, filename, and version for a more restrictive rule.
- **File or Path** rules allow anything running from a specific file or directory, such as `C:\Program Files\YourApp\`. Wildcards are supported. This is convenient but less secure: a malicious file dropped into that folder would also be trusted. Use sparingly and only for well-protected directories.
- **File Attributes** rules match on metadata such as the original filename, product name, or internal name embedded in the executable. Useful when publisher signing is not available but the file has consistent attributes across versions. Only works in User Mode (not for kernel drivers).
- **File Hash** rules trust a specific file based on its cryptographic hash (SHA1/SHA256). This is the most restrictive option: if the file changes even slightly, for example after an update, the hash no longer matches and the application is blocked. Best for files that rarely change or when you need absolute certainty about what is running.

!!! warning
    Wildcards in paths are only supported on clients with Server 2022 or up and Windows 11 and up.

Two additional options are available when creating a policy manually:

- **Certificate** lets you select a certificate file (`.cer`, `.crt`, `.p7b`) and create a Publisher rule based on that certificate.
- **Folder Scan** creates policies automatically. It tries to create a Publisher rule first and falls back to File Attributes, then Path, and finally File Hash. Use this to scan network shares for applications and files you want to allow.

In practice you will often combine rule types: Publisher rules for mainstream software, and File Attributes or Hash for unsigned or in-house applications.

---

## Creating Policies

Policies can be created in two ways: manually, or from the App Protect (learned) logs.

### Creating Policies Manually

Open the **App Protect** tab and click **Create new Policy**.

![Create a policy manually](app-control-09.png)

Choose whether the policy is an App Control for Business or an AppLocker policy in the **Select Policy Type** window:

- **App Control policy** applies to the whole machine (all users of the machines in the Machine Group).
- **AppLocker policy** applies to the user groups selected when the policy is assigned to a Machine Group. It is only deployed to Machine Groups with AppLocker enabled in the App Protect settings.

![App Control or AppLocker](app-control-2.png)

There are two policy types, which you can tell apart by their icon:

- Blue shield: App Control for Business policy.
- Green shield: AppLocker policy.

![Icon identification](app-control-3.png)

Choose a **Rule Type** (Publisher, File or Path, File Attributes, File Hash, Certificate, or Folder Scan).

For a packaged app (for example an MSIX application) it is easiest to add it with the Publisher method. Select **Publisher** from the **Rule Type** list, then select a reference file (`.exe`, `.dll`, or `.sys`). For a packaged app, select **Select a Publisher from the Package Content**. This list shows all unique publishers extracted from signed packages on the content stores.

![Select a Publisher from the package content](app-control-10.png)

When you select a publisher from the list, the rule is filled in with the data from the signed package. When finished, click **Create Rule**.

![Create the Publisher rule](app-control-11.png)

A name is generated based on the rule you created. You can change it if needed.

![Save the Publisher rule](app-control-12.png)

!!! note
    Some rules take a while to create. Wait until they are finished.

### Creating a Policy from the Logs (Learning Mode)

You can also create rules from the logs (learned rules). On the **App Protect** tab, click the **App Protect Log** button in the toolbar.

Select an entry you want to add. In this example "Notepad++" has a publisher named "NOTEPAD++", so a publisher rule can be created from this single entry. Click **Create New Policy from event(s)** in the toolbar, or right-click the selected entry and choose **Create New Policy from event(s)**.

![Create a Publisher policy from an event](app-control-13.png)

In the next step you can further configure the rule. By default only the Issuing CA and Publisher are checked, which is sufficient for this rule. To make the rule more restrictive, for example to allow only one of two applications signed with the same certificate, also check **Product name**, **File name**, or **Min. Version**. In most cases Publisher (and sometimes Product name) is enough. When finished, click **Create Rule**.

![Configure the Publisher rule](app-control-14.png)

A default name is generated based on the rule type and publisher name. Change it if needed, then click **Save Policy**.

![Save the Publisher policy](app-control-15.png)

### Creating a File Path Policy from the Logs

Sometimes a Publisher rule is not possible because a file is not signed and there is no publisher information to base a rule on. One example is 7-Zip, which ships unsigned executables.

As before, select an item in the log and click **Create New Policy from event(s)**.

![Create a policy from an unsigned event](app-control-16.png)

On the next page, verify that everything is correct and click **Create Rule**.

![Create the File Path rule](app-control-17.png)

A default name is generated. With file rules there may be additional files for the same application. You can create a separate rule per file, or combine them into one policy. If you plan to combine rules, give the policy a helpful name. In this example the rule set is renamed to **Allow_FilePath_7zip** so other 7-Zip rules can be added to the same policy.

![Name the combined File Path policy](app-control-18.png)

To add rules to an existing policy, select the items you want to add and click **Add Rule(s) to Existing Policy**.

![Add rules to an existing policy](app-control-19.png)

Select the policy you want to add the rules to and click **OK** to continue.

![Select the existing policy](app-control-20.png)

Verify the rule to add and click **Create Rule**.

![Verify the rule to add](app-control-21.png)

When you are finished adding rules, click **Save Policy**.

![Save the policy](app-control-22.png)

### Creating Rules from Script and Installer Events

When you create a rule from events that are scripts or installers stopped by script enforcement, the rule type window explains the options:

- A signed script or installer gets a Publisher rule without product, file name or version. It allows everything signed by that publisher, also after the file changes.
- An unsigned script or installer gets a File Hash rule that allows exactly the current content of the file. Every change of the script, or a new version of the installer, needs a new rule.
- File name rules do not exist for scripts.
- Recommended for scripts: sign your scripts with a code signing certificate and allow that publisher in a policy. Inline PowerShell scripts of External Tasks can be signed in the script editor of the Management Console.

A PowerShell script that is not allowed still runs, in Constrained Language mode. Windows Script Host scripts (`.vbs`, `.js`, `.wsf`) are not started.

### AppLocker Rules

For AppLocker policies the rule options differ slightly from App Control for Business:

- The **Select Rule Type** window offers **Publisher (recommended)**, **File hash**, **File path** and **Folder path**.
- **File path** allows the file at that location, whatever its content. **Folder path** allows everything in the folder of the file and its subfolders. Both are only safe when standard users cannot write to the folder.
- Packaged apps only support Publisher rules. If an event has no data for the chosen rule type, the rule is created as a publisher, hash or file path rule instead. Check these rules in the policy before you save.
- For a **Folder path** rule you can check **Any user: replace the user's own folder in the path with \***. Users can write to their own home folder, so a path rule there allows whatever a user saves under that name. A publisher rule is safer.
- When you add a folder manually, choose what to allow in it under **Allow in this folder:** with **Programs (exe)** and **Scripts (ps1, bat, cmd, vbs, js)**. Only allow scripts in folders standard users cannot write to: in a user-writable folder users could run their own scripts, and PowerShell no longer runs them in Constrained Language mode.
- With the **Folder Scan** rule type, AppLocker scans a folder and creates publisher rules (hash rules for unsigned files) for all programs, scripts and installers found. You can exclude specific subdirectories.

#### AppLocker path rules and network drives

You can enter a UNC path as the reference path or folder path. AppLocker path rules only match the UNC path (`\\server\share\...`) of a file on a network share, so a rule for a drive letter does not work. If you select a path on a mapped network drive, you are asked whether to use the UNC path of that drive on this computer instead. For events on a mapped network drive whose UNC path is unknown, use a publisher or hash rule, or change the path to the UNC path in the policy.

---

## Assign and Activate Policies

Assigning a policy determines where it is applied, for example to **All Machine Groups** or to one or more specific Machine Groups. Select the policies you want to assign and drag them onto a group to make them active there, or drag them onto **All Machine Groups** to activate them everywhere. To remove an assignment, right-click the policy under the Machine Group and select **Unassign Policy**.

![Assign and activate policies](app-control-23.gif)

The policies become available immediately and are applied when the agent next checks for updates.

!!! note
    Applications or processes that are allowed are no longer logged in the App Protect Log.

### AppLocker User Groups

For AppLocker, you select the user groups the rules apply to. Right-click the Machine Group and select **Edit User Groups**. The **AppLocker User Groups** window lists the groups with their type and SID. Use **Add Everyone** and **Remove** to change the list. **Copy** copies the selected (or all) user groups, and **Paste** pastes user groups copied from a publishing task or another assignment.

Entra ID groups only match on Entra ID joined devices where the user signs in with an Entra ID account (the group SIDs are then part of the logon token). On hybrid joined devices with an Active Directory sign-in, use Active Directory groups.

### AppGo Applications

For AppGo packages, one automatically created policy allows all AppGo applications. See [AppGo](../appgo/index.md). A hiding rule for [App Masking](../app-masking/index.md) is created from the console by right-clicking the AppGo package.

---

## Enabling Enforced Mode

When you have reviewed the logs and created the necessary policies, disable Learning Mode and enable Enforced Mode. Allowed applications start without a blocked message. You can switch back to Learning Mode at any time to troubleshoot.

![Enable Enforced Mode](app-control-24.gif)

In the example below Notepad++ starts because it was allowed and its policy was activated, while 7-Zip is blocked because its policy was not yet activated.

![Notepad++ allowed and 7-Zip blocked](app-control-25.png)

When an application is blocked, an administrator can review the event in the App Protect Log and create an allow policy in the same way as a learned event. After the new policy is created, the user can click **Refresh Workspace** and start the application immediately, without needing to log off and back on.

---

## Policy Management and Best Practices

- Applications or processes that are allowed are no longer logged in the App Protect Log.
- Creating App Control for Business policies that allow files or paths on UNC locations is supported only on Windows 11 and Windows Server 2025.
- Publisher policies may not apply to service executables (processes launched by background services). In these cases, use folder path-based allow policies instead.
- Policies that allow files in user-writable locations (for example, the user profile) require the **Path is writable** checkbox. This option is automatically enabled for profile paths. For other locations, verify that users have write permissions and enable this setting if necessary.
- Folder path rules (`C:\Program Files\MyApp\*`) apply to all files in the directory.
- With the **Folder Scan** rule type, you can connect to a remote UNC share to scan a whole folder at once. It extracts publisher information and falls back to file path or hash when files are not signed.
- Creating policies from events is the easiest and most effective way to manage your App Control implementation.
- Changes to App Control policies are recorded in the [Audit Trail](../audit-trail/index.md).
- For the settings of this feature, see [App Protect and App Masking settings](../settings-app-protect-masking/index.md).
