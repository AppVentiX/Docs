# Management Console settings, Azure storage and branding

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Management Console Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Site name: | Text box | Provide a friendly name for this site to help identify different environments. Use the Create Site button to spin up a new blank site configuration alongside this one — the Management Console will prompt you to choose which site to manage at startup when more than one exists. |  |

### Page view: Management Console settings

#### Configuration Store

| Setting | Type | Explanation | Default |
|---|---|---|---|
| File share | Radio button |  | On |
| Azure Blob storage | Radio button | File share (UNC) uses a Windows / SMB / Azure File share accessible by UNC path. Azure Blob storage stores configuration and content directly in blob containers, authenticated via client certificate. |  |
| Please enter the configuration store location (UNC): | Text box | The configuration store cannot be changed after initial setup. To use a different configuration store, create a new site with the Create Site button. |  |
| The Management Console uses integrated authentication to access the share (using the logged in user) | Check box | When checked, the Management Console accesses the configuration and content stores as the currently logged-in user. Uncheck to provide an explicit service account for the Management Console. | On |
| Agent uses integrated authentication to access the share (using the machine account) | Check box | When checked, agents access the configuration and content stores using their own machine account (the typical pattern in domain-joined scenarios). Uncheck to configure a service account that the Agent uses instead. | On |

##### The Management Console access

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Username: | Text box |  |  |
| Password: | Password box |  |  |

##### Agent access

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Use the same account as the Management Console | Check box | When checked, the Agent connects to the share with the same account configured for the Management Console. Uncheck to assign the Agent a separate service account that you can rotate by editing the credentials and clicking Save Settings. Please consult the admin guide for permission configuration. The Management Console is using integrated authentication — there is no shared service account for the Agent to reuse. Configure a separate Agent account below. | On |
| Username: | Text box |  |  |
| Password: | Password box |  |  |

#### Settings

##### The Management Console access

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable role-based access control (RBAC) for Management Console | Check box | Configure access groups with different permission levels. Admin group (full access) is MANDATORY. Operator (limited access) and Helpdesk (read-only) are optional. Only one group per role is supported. |  |
| Admin Group: | Text box |  |  |
| Operator Group: | Text box |  |  |
| (no label) | Text box | Maximum machines an Operator can inventory at the same time. 0 = unlimited. MaxLength 6 |  |
| Helpdesk Group: | Text box |  |  |
| (no label) | Text box | Maximum machines a Helpdesk user can inventory at the same time. 0 = unlimited. MaxLength 6 |  |

##### Integrations

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Enable Entra ID (Azure AD) integration | Check box | When enabled you can select Entra ID groups in the publishing tasks, this applies only to Entra ID joined machines |  |
| Use AppventiX Azure Application Registration | Check box | You can use the AppventiX application registration or create your own application registration in your tenant, please find more information in the admin guide |  |
| Use browser based authentication instead of embedded sign-in (Management Console) | Check box | When enabled, Azure sign-in in the Management Console opens in your default browser instead of the built-in dialog. This can help on systems where the embedded sign-in window does not work correctly. This setting only applies to the Management Console, the authentication method of the agent is configured on the Advanced tab |  |
| Enable Azure Virtual Desktop (AVD) integration | Check box | When enabled you can publish applications directly in AVD |  |
| Select the active subscription for AVD: | Drop-down list |  |  |

#### Advanced

##### General

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Display machines in full FQDN format instead of just the machine name | Check box | When this option is enabled, the Management Console will show the machines with their full FQDN name in the machine inventory instead of only the machine name |  |
| Disable audit logging | Check box | By default, audit logging is enabled to track configuration changes. You can disable it, if desired, using this setting |  |
| Refresh content automatically when the Management Console starts | Check box | When this option is enabled, the Management Console will refresh the content automatically at startup so the cache is always up to date. When disabled you can refresh manually. |  |
| Report retention (days): | Text box | Only in effect when report is enabled for one of the machine groups. Report data older than this number of days is removed automatically (default 90 days). MaxLength 5 |  |
| Default connection groups and shared containers save folder: | Text box | By default, Connection Groups and Shared Containers are created in the root of the content store for the selected packages. You can optionally specify a folder where they should be placed, only provide folder name not full path, because the connection group or shared container is always created on the same content store as the selected packages. |  |

##### Active Directory settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Retrieve new group membership without logoff (uses LDAP) | Check box | When enabled (default) the agent queries Active Directory (tokengroups via LDAP) on top of the logon token groups, so group membership changes are picked up without the user logging off. When disabled only the logon token is used: no LDAP traffic and fastest, but new group memberships require a logoff/logon. |  |
| Use LDAPS when communicating with the domain (only used for the realtime group lookup above) | Check box | Applies to the LDAP queries done by the setting above: when enabled the agents (and the Management Console for its AD lookups) use LDAPS instead of LDAP, make sure the domain controllers have certificates installed. When the setting above is disabled the agents don't use LDAP at all and this setting has no effect on them. |  |

##### Entra ID settings (only modify when needed)

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Do not try to perform SSO when retrieving machines and user groups (Management Console) | Check box | When this checkbox is selected, you can select a different account for machine and user group retrieval in the Management Console, SSO with your current logged in account will not be used. |  |
| Disable Windows token broker integration (Management Console and Agent) | Check box | When this checkbox is selected, the authentication library will not use the operating system account. Only enable when machine is not Azure AD joined. This setting applies to both the Management Console and the agent. |  |
| Use browser based authentication instead of Windows token broker sign-in (Agent) | Check box | By default the agent logon handler signs in the user with the authentication library and the Windows token broker. When this checkbox is selected, the agent uses a built-in browser window instead. Only enable when the default sign-in does not work. With your own (single-tenant) application registration the configured Tenant ID is used. |  |
| Show authentication progress to user (Agent) | Check box | By default the authentication progress of the agent logon handler is only shown when user attention is needed. Normally the process runs hidden. This setting will always show the progress. |  |

## Configure Branding

### Logo

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show the logo on a white circle | Check box |  |  |

### Colors

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Background color: | Color picker |  |  |
| Text color: | Color picker |  |  |
| Accent color: | Color picker | Progress bar, logo glow and close button |  |

## Azure Storage Setup Wizard

### Home

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatic — sign in to Azure | Radio button |  | On |
| Manual — I'll provide the values | Radio button |  |  |
| Storage account name: | Text box | Lowercase letters and digits only, 3–24 characters. |  |
| Machinegroups container: | Text box |  |  |
| Publishing container: | Text box |  |  |
| Content container: | Text box |  |  |
| Inventory container: | Text box |  |  |
| CentralView container: | Text box |  |  |
| Subscription: | Drop-down list |  |  |
| Resource group: | Drop-down list |  |  |
| Storage account: | Drop-down list |  |  |
| Certificate (Recommended) | Radio button |  | On |
| Shared Access Signature (SAS) tokens | Radio button |  |  |
| Use an existing app registration | Radio button |  |  |
| App registration: | Drop-down list |  |  |
| Create a new app registration (also grants its storage roles per container) | Radio button |  | On |
| Display name: | Text box |  |  |
| Tenant ID: | Text box |  |  |
| Client ID (app id): | Text box |  |  |
| Tenant ID: | Text box | GUID, e.g. 11111111-2222-3333-4444-555555555555 |  |
| Client ID (app id): | Text box | GUID, e.g. 11111111-2222-3333-4444-555555555555 |  |
| Generate a new certificate | Radio button |  | On |
| Import certificate from an existing PFX file | Radio button |  |  |
| Subject: | Text box |  |  |
| Validity: | Drop-down list |  |  |
| PFX file: | Text box |  |  |
| PFX password: | Password box |  |  |
| Export public key (.cer) to: | Text box | The wizard writes the certificate's public part (DER-encoded .cer) to this path. Upload it to your Entra ID app registration to authorise the agent. |  |
| Token lifetime: | Drop-down list |  |  |
| Config SAS: | Text box |  |  |
| Content SAS: | Text box |  |  |
| Inventory SAS: | Text box |  |  |
| Config SAS: | Text box |  |  |
| Content SAS: | Text box |  |  |
| Inventory SAS: | Text box |  |  |

## New Resource Group

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Name: | Text box |  |  |
| Region: | Drop-down list |  |  |

## New Storage Account

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Account name: | Text box |  |  |
| Region: | Drop-down list |  |  |

## Renew SAS tokens

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Automatic — sign in to Azure and generate new tokens | Radio button |  | On |
| Manual — I'll paste SAS strings I generated outside the Management Console | Radio button |  |  |
| Token lifetime: | Drop-down list |  |  |
| Config SAS: | Text box |  |  |
| Content SAS: | Text box |  |  |
| Inventory SAS: | Text box |  |  |
| Config SAS: | Text box |  |  |
| Content SAS: | Text box |  |  |
| Inventory SAS: | Text box |  |  |

## Azure Settings

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Authentication mode: | Text box |  |  |
| Storage account: | Text box |  |  |
| Tenant ID: | Text box |  |  |
| Client ID (app id): | Text box |  |  |
| Config container: | Text box |  |  |
| Content container: | Text box |  |  |
| Inventory container: | Text box |  |  |

## Connect to existing site

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Storage account name: | Text box |  |  |

## Connect to existing site

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Configuration store location (UNC): | Text box |  |  |
| The Management Console uses integrated authentication to access the share (using the logged in user) | Check box | When checked, the Management Console accesses the configuration and content stores as the currently logged-in user. Uncheck to provide an explicit service account for the Management Console. | On |

### The Management Console access

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Username: | Text box |  |  |
| Password: | Password box |  |  |
