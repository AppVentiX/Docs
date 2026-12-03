# Workspace Analyzer

Workspace Analyzer shows all packages and User Settings assigned to a specific user or group. It also shows the App Masking rules and App Protect policies that apply.

You can find the Workspace Analyzer in the following menus:

* Applications
* Packages
* User Settings
* Machines & Inventory

![Workspace Analyzer](workspace-analyzer-01.png)

Select an Active Directory or Entra ID user or group to view its assigned settings.

![Overview](workspace-analyzer-02.png)

## Reading the results

Publishing tasks and user settings are listed in their order of execution. Double-click an item to open it. A user state roaming rule opens its shortcut or global rule set.

Use the **Filter results...** box to filter the list. **Expand all** expands every item in the tree. Click it again to collapse every item.

The results can contain these items:

| Item | What it shows |
|------|---------------|
| AppGo tasks | The [AppGo](../appgo/index.md) publishing tasks that apply. |
| **Available in the self-service window** | Tasks the user can install from the [self-service window](../self-service/index.md). These are on demand: the application is published after the user installs it there, not by itself at logon or at a refresh. An application the user already has is kept. |
| Global tasks | Tasks that apply to the machine group for all users, for example **Global App-V Tasks: apply to the machine group (all users)**. For a task limited to Computer AD groups, the item shows **Only on computers that are a member of:**. |
| **Local Installed Apps** | The [Local Installed Apps](../local-installed-apps/index.md) that apply. |
| User Settings | The user settings that apply. |
| User State Roaming | The user state roaming rules that apply. |
| App Masking | The App Masking rules that apply. |
| **App Control** | The App Protect policies (App Control and AppLocker) that apply. |
