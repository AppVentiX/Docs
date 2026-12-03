# Agent GUI

Settings in the AppventiX Agent and its tools for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## AppventiX Agent GUI

### App-V

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Currently deployed Packages: | Text box |  |  |

#### App-V Client details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Repair App-V client | Button | {isElevated ?} Reset the App-V client of this machine: all App-V packages and connection groups are removed, the agent adds and publishes them again with the next refresh cycle  \|  Start the Agent GUI as administrator to repair the App-V client |  |

### MSIX

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Currently deployed Packages: | Text box |  |  |

#### MSIX Client details

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show unmanaged | Button | Also list the MSIX packages on this machine that are not deployed by AppventiX Only list the MSIX packages deployed by AppventiX Also list the MSIX packages on this machine that are not deployed by AppventiX |  |

### App Mask

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Currently deployed App Masking rules and assignments: | Text box |  |  |

### App Protect

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Currently deployed App Protect Policies: | Text box |  |  |

#### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Remove Selected | Button | {isElevated ?} Remove the selected App Control or AppLocker policies from this machine (for testing, the agent restores assigned policies with the next refresh)  \|  Start the Agent GUI as administrator to remove App Control or AppLocker policies |  |
| Setting | Type | Explanation | Default |
|---|---|---|---|
| Invoke refresh for | Button | Refresh publishing tasks for the current user |  |
| Invoke refresh cycle on this machine | Button | Pre-cache new packages and invoke refresh for all users on this machine Pre-cache new packages and invoke refresh for all users on this machine Pre-cache new packages and invoke refresh for all users on this machine. Requires administrator permissions: Windows asks for consent or credentials |  |
| Start Agent GUI as admin | Button | {isAdmin ?} Restart the Agent GUI with administrator permissions  \|  Restart the Agent GUI with administrator permissions (Windows asks for administrator credentials) |  |

## AppventiX Agent Configuration

### Currently configured configuration store

| Setting | Type | Explanation | Default |
|---|---|---|---|
| New connection string: | Text box | The connection string is generated in the Management Console (agent ribbon). It is encrypted and contains everything the agent needs to reach its configuration store. It replaces the former configuration-share and service-account settings. Paste the encrypted connection string here. Leave empty to keep the current configuration unchanged. |  |
| Enable Debug mode | Check box | When enabled, the service writes more information to the eventlog. Please make sure to disable after finished troubleshooting. |  |

## PackageDetailWindow

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Command Line Hook Switch : | Text box |  |  |
| Select Virtual Application Extension category : | Drop-down list |  |  |

## PendingTasksWindow

| Setting | Type | Explanation | Default |
|---|---|---|---|
| The following packages are pending to be published : | List |  |  |

## Repair App-V client

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Also reset the App-V data of the users that are logged on. Their own settings and files inside App-V applications are lost. | Check box |  |  |

## MSIXPackageDetailWindow

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Publisher: | Text box |  |  |
| Package Name: | Text box |  |  |
| Version: | Text box |  |  |
| Package Family Name: | Text box |  |  |
| Package installed for: | List |  |  |

## SelectAppID

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Select application to start the process in | List |  |  |
| You can provide an argument below (please use quotes) | Text box |  |  |
| Prevent Break Away (stay in context of package) | Check box |  | On |

## RefreshProgress

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh status for: | Text box |  |  |

## AppventiX Agent

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Warning : | Text box (multi-line) |  |  |
