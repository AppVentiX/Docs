# Self-service portal

The self-service portal is a window on the user's machine that lists the applications assigned to the user as tiles. It is new in AppventiX 6.0. Users can mark applications as favorites, search the list, switch to dark mode and see your own logo. The portal is available in English, Dutch, German and French.

You can also offer an application **on demand**. An on-demand application is not published or installed automatically. It is listed under **Available to install**, and it is only published after the user picks it. The choice roams with the user.

![Self-service portal](self-service-01.png)

## What users see

The window is titled **AppventiX - My Applications**. The left side has the navigation, the right side shows the tiles of the selected view.

| Item | What it does |
|------|--------------|
| **My applications** | The tiles of the applications assigned to the user. |
| **Favorites** | The applications the user marked with the star. An empty list shows: "No favorites yet. Select the star on an application to add it here." |
| **Available to install** | The on-demand applications the user can install. |
| **Advanced** | Type, version and repair of the user's applications. |
| Search box | Shows the placeholder **Search applications...** and filters the tiles. |
| Refresh button | Refreshes the workspace (applications and settings) and then updates the lists. |
| Maximize and **Close** | Resize or close the window. |

Each tile shows the name and the version of the application. The star on a tile adds it to the favorites (tooltip **Add to favorites**) or removes it again (tooltip **Remove from favorites**).

When a view has nothing to show, the portal says "No applications found for your account.", "No applications match your search." or, under **Available to install**, "No applications are available to install."

### Advanced view

The **Advanced** view shows more details and options per application:

- **All types**: shows the applications of one type only.
- **Download App-V**: downloads all App-V packages that are not yet completely in the cache.
- **Download** (per application): downloads the complete package into the App-V cache. A percentage shows how much of the package is loaded in the App-V cache.
- **Start**: starts the application.
- **Repair** (per application) and **Repair All**: repair one application or all applications. Before **Repair All** runs, the portal warns that application settings are reset to their defaults and asks whether to continue.

For all of the texts and settings of the portal, see [Self-service window settings](../settings-self-service/index.md).

## Make an application available on demand

You can offer three kinds of applications on demand: App-V, MSIX and AppGo applications through a publishing task, and installers through an installation task of [Local Installed Apps](../local-installed-apps/index.md).

### Publishing task (App-V, MSIX, AppGo)

1. Open the publishing task of the package. For AppGo, see [AppGo](../appgo/index.md).
2. On the **Publishing Task** ribbon tab, select the check box **On demand (self-service)**. It is cleared by default.
3. Save the task.

The tooltip of the option explains the result: the package is offered in the self-service window instead of being published automatically. The members of the user groups of the task find it there under **Available to install**. Once a user installs it from the self-service window, the choice is kept in the user profile, so it follows the user to other machines.

### Installation task (Local Installed Apps)

1. Open the installation task of the installer.
2. Under the deployment options, select **On demand, from the self-service window**. The other options in this group are **Automatically on the machine** and **Automatically for user groups**.
3. Select the user groups below the option. The application is offered as a tile in the self-service window to the members of these groups, and the user installs it with one click.
4. Optional: fill in **Description:**. It is shown to the user on the tile of the application in the self-service window.
5. Optional: select **Change icon...** and pick an .exe, .ico or .png. The icon is shown in App Delivery and on the self-service tile.
6. Save the task.

The shortcut to the self-service window can be managed through Workspace Control.

## What happens when the user installs

An on-demand application is not published at logon or at a refresh. The user opens **Available to install** and installs the application from its tile. The application is then published or installed, and the choice is kept in the user profile so it follows the user to other machines.

During and after the installation the portal can show these texts:

| Text | Meaning |
|------|---------|
| **Install** | The application is ready to be installed. |
| **Installing...** | The installation is running. |
| **Installed** | The application is installed. |
| Waiting for your answer... | The agent waits for an answer of the user. |
| Postponed: the application is in use | The installation is postponed because the application is in use. |
| Not available at the moment | The application cannot be installed right now. |
| This application is not assigned to you | The user is not a member of a user group of the task. |
| Another installation is running. Try again in a moment. | Another installation is in progress. |
| The agent did not answer. Try again in a moment. | The agent did not respond. |
| The application could not be made available. Try again in a moment. | The application could not be published. |
| The installation failed | The installation failed. The button then offers **Try again**. |
| The installation failed. Contact your administrator. | The installation failed and the user has to ask you for help. |

## Turn on-demand applications on or off

The agent setting **Show on-demand applications in the self-service window** controls whether on-demand applications are offered on a machine group. You find it in the agent settings of the machine group.

- Enabled (default): applications with an on-demand installation task are offered to the assigned users in the self-service window of the agent, where the user installs them with one click.
- Disabled: on-demand applications are not offered on the machines of this group.

To manage local installed applications at all, the agent setting **Enable local installed application management** must be on. It is off by default. For the full list of agent settings, see [Machine groups and agent settings](../settings-machine-groups-agent/index.md).

## Check it with Workspace Analyzer

The [Workspace Analyzer](../workspace-analyzer/index.md) shows which applications a user gets. On-demand applications are listed in a separate node, **Available in the self-service window**, with the note that these applications are published after the user installs them there, not by themselves at logon or at a refresh. Each item is marked **On demand**. An application the user already has is kept.

1. Open the Workspace Analyzer.
2. Select the user or group.
3. Expand **Available in the self-service window** under the publishing tasks.

![Workspace Analyzer with on-demand applications](self-service-02.png)
