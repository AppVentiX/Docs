# AppventiX PowerShell Module

The AppventiX PowerShell module provides command-line tooling for managing and publishing packages (App-V, MSIX, App Attach) and user settings (drive mappings, shortcuts, registry keys, environment variables, and more), and for integrating AppventiX into automated workflows.

## Prerequisites

- Windows PowerShell 5.1 or later
- Valid AppventiX license

## Installing the Module

```powershell
# Install the latest module from the PowerShell Gallery
Install-Module -Name AppVentiX -Force

# Import the module
Import-Module AppVentiX
```

## Connecting to the Configuration Store

Before using the module, a connection must be made to the configuration store. When the AppventiX PowerShell module is installed on the same machine as the AppventiX Management Console, it will automatically detect the configuration store when configured correctly.

You can also configure the share manually if auto-detection does not succeed, or when running from a different machine:

```powershell
# Set the configuration store path (not needed if detected automatically)
Set-AppVentiXConfigShare -ConfigShare "\\fileserver.domain.com\config$"
```

If credentials are required to connect to the configuration store:

```powershell
$Credential = Get-Credential -Message "Enter AppVentiX Configuration Store credentials"
$ConfigShare = "\\fileserver.domain.local\config$"
Set-AppVentiXConfigShare -ConfigShare $ConfigShare -Credential $Credential
```

### Azure Blob Configuration Store

When the configuration store is hosted in an Azure Storage account, the path has the format `azure://<storage account>/<container>`. Instead of a credential, you sign in once with `Connect-AppVentiXAzure` (see [Signing in to Azure](#signing-in-to-azure)):

```powershell
# Sign in to the Azure Blob configuration store
Connect-AppVentiXAzure -ConfigShare "azure://appventix/publishing"

# Use the store for this and later sessions
Set-AppVentiXConfigShare -ConfigShare "azure://appventix/publishing"
```

The account or app registration you sign in with needs data access to the storage account, for example the **Storage Blob Data Contributor** role. The `-Credential` parameter of `Set-AppVentiXConfigShare` is ignored for an Azure Blob store.

### Management Console Sites

AppventiX Management Console can manage multiple sites, each with its own configuration store. On the machine where the Management Console is installed, the module reads the Management Console settings and can switch between these sites.

```powershell
# List all sites configured in the Management Console
Get-AppVentiXSite

# Get one site by name or GUID
Get-AppVentiXSite -Name "Customer B"
Get-AppVentiXSite -SiteGuid "684552ee-7c5c-4e4a-b2b6-6597a6e24bda"
```

Each site shows its `SiteName`, `Configurationshare` (the configuration store path), `SiteGuid`, `StorageMode` and `ShareAuthenticationmode`.

To work with a specific site, select it with `Set-AppVentiXSite`:

```powershell
# Select a site by name
Set-AppVentiXSite -Name "Customer B"

# Select a site from the pipeline
Get-AppVentiXSite | Where-Object SiteName -EQ "Azure" | Set-AppVentiXSite

# Select the default site
Set-AppVentiXSite
```

`Set-AppVentiXSite` sets the configuration store of that site with `Set-AppVentiXConfigShare`, so the choice is also remembered for later sessions. When the site uses an Azure Blob configuration store, sign in first with `Connect-AppVentiXAzure`.

The default site is the site without a `SiteGuid`. If there is no such site, the module uses the oldest Management Console settings file.

To check which configuration store is active:

```powershell
Get-AppVentiXConfigShare
```

### How the Configuration Store is Selected

When the module is imported, it picks the configuration store in this order:

1. `$Env:AppVentiXConfigShare`, when set.
2. `$Env:AppVentiXSiteName`, the Management Console site with that name. An unknown name shows a warning and the module continues with the next step.
3. The store saved earlier with `Set-AppVentiXConfigShare` or `Set-AppVentiXSite`.
4. The default Management Console site. When the Management Console has more than one site, the module shows a warning that it selected the default site.

## Signing in to Azure

The module signs in to Azure with Entra ID for two things: an Azure Blob configuration store, and looking up Entra ID groups (also when your configuration store is on a file share). Sign in once with `Connect-AppVentiXAzure`. The sign-in is cached per Windows user (encrypted with Windows DPAPI) in `%LOCALAPPDATA%\AppVentiX\TokenCache`, so later sessions connect silently.

This sign-in is separate from AppventiX Management Console. Signing in to the Management Console does not sign in the module, and the other way around. The earlier name of this command, `Connect-AppVentiXAzureBlobStore`, still works.

`Connect-AppVentiXAzure` supports these sign-in methods:

- **Device code**, the default. Works for most interactive use.
- **Azure CLI or Azure PowerShell**, reusing `az login` or `Connect-AzAccount`. Use this when your organization blocks device code sign-in, or when you need to choose the tenant.
- **App registration** with a client secret, for scheduled tasks and other scripts that run without a user.

### Device code

```powershell
# Sign in with a device code
Connect-AppVentiXAzure

# Sign in again, for example with a different account
Connect-AppVentiXAzure -ForceLogin
```

`Connect-AppVentiXAzure` shows a code and a URL. Open the URL in a browser, enter the code and sign in. You only need to sign in again when the cached sign-in can no longer be refreshed.

The first device code sign-in uses the home tenant of your account. The module learns the tenant of a storage account the first time that storage account rejects the sign-in, and then requests a token for that tenant. If this does not work, run `Connect-AppVentiXAzure -ForceLogin` with the `-ConfigShare` of that store, which signs in to the tenant of the store. If you are a guest in the tenant that holds the groups, use the Azure CLI or Azure PowerShell and choose the tenant there.

### Azure CLI or Azure PowerShell

Many organizations block device code sign-in with Conditional Access. In that case, sign in with the Azure CLI or the Az PowerShell module, and let the module reuse that sign-in:

```powershell
# Reuse an Azure CLI sign-in
az login --tenant contoso.onmicrosoft.com
Connect-AppVentiXAzure -UseAzureCli

# Reuse an Azure PowerShell sign-in (requires the Az.Accounts module)
Connect-AzAccount -Tenant contoso.onmicrosoft.com
Connect-AppVentiXAzure -UseAzPowerShell
```

Things to know:

- The module remembers which tool you used and asks that tool for a new token when needed. Your Azure CLI or Azure PowerShell credentials are not stored by the module.
- The tool must stay signed in. After `az logout` or `Disconnect-AzAccount`, the module shows a warning. Sign in to the tool again and run `Connect-AppVentiXAzure` with the same parameter.
- When Azure PowerShell context autosave is disabled (`Disable-AzContextAutosave`), the Az sign-in only lasts for the current PowerShell session.

### App registration

For scheduled tasks and other unattended scripts, sign in with the client ID and a client secret of an app registration:

```powershell
# Sign in with an app registration
$ClientSecret = Read-Host -Prompt "Enter the client secret" -AsSecureString
Connect-AppVentiXAzure -TenantId "contoso.onmicrosoft.com" -ClientId "00000000-0000-0000-0000-000000000000" -ClientSecret $ClientSecret
```

The app registration needs the **Storage Blob Data Contributor** role on the storage account for an Azure Blob configuration store, and the Microsoft Graph application permission **Group.Read.All** (with admin consent) for Entra ID groups.

The client ID and secret are cached for the Windows user that runs the command, so for a scheduled task, run `Connect-AppVentiXAzure` once as the account that runs the task. When the secret expires, the module shows a warning. Create a new secret and run `Connect-AppVentiXAzure` again.

### Switching sign-in methods

Running `Connect-AppVentiXAzure` without parameters keeps the current cached sign-in, whatever method it was made with. To switch, run it with the parameters of the new method, or with `-ForceLogin` for a new device code sign-in. The new sign-in replaces the cached one.

### When the sign-in does not work

- **"Access blocked" or `AADSTS53003` during the device code sign-in.** Conditional Access blocks device code sign-in. Use the Azure CLI, Azure PowerShell or an app registration instead.
- **403 `AuthorizationPermissionMismatch` on the configuration store.** The sign-in worked, but the account or app registration has no data access to the storage account. The Owner or Contributor role alone is not enough, assign **Storage Blob Data Contributor**.
- **403 `AuthorizationFailure` on the configuration store.** The storage account firewall or a private endpoint blocks the machine you run the module on. Run the module from a machine with access to the storage account, or allow its network.
- **Groups cannot be found.** You are signed in to a different tenant, for example the home tenant of a guest account. Sign in to the right tenant with `az login --tenant` or `Connect-AzAccount -Tenant`, and run `Connect-AppVentiXAzure` again with `-UseAzureCli` or `-UseAzPowerShell`.
- **"Azure Storage rejected the access token".** The sign-in belongs to a different tenant than the storage account, and the module could not get a token for the right tenant. The message contains that tenant and the cause. Sign in to that tenant with `az login --tenant` or `Connect-AzAccount -Tenant`, and run `Connect-AppVentiXAzure` again with `-UseAzureCli` or `-UseAzPowerShell`. An app registration must be from that tenant.

## Environment Variables

In some situations it may be necessary to provide credentials and connection details before importing the module. You can do this by setting environment variables:

```powershell
# Config share details
$Env:AppVentiXConfigShare         = "\\domain.local\AppVentiX\Config" # Override automatic detection
$Env:AppVentiXConfigShareUsername = "DOMAIN\AppVentiXUser"            # Username if required (e.g. "DOMAIN\User" or "user@domain.local")
$Env:AppVentiXConfigSharePassword = "P@ssw0rd"                        # Password for the specified username

#Optional when there are multiple sites and run on Machine where AppventiX Management Console is installed.
#The $Env:AppVentiXConfigShare takes precedence over this variable if configured.
$Env:AppVentiXSiteName = "Site A"                                     # Name of the Site configured in AppventiX Management Console

# Active Directory details
$Env:AppVentiXADDomainServer      = "lab-dc-001.lab.local"            # Domain controller hostname
$Env:AppVentiXADDomainPort        = 389                               # Port if not the default (389)
$Env:AppVentiXADDomainUsername    = "DOMAIN\AppVentiXUser"            # Username if required
$Env:AppVentiXADDomainPassword    = "P@ssw0rd"                        # Password for the specified username
```

The username and password variables do not apply to an Azure Blob configuration store. Use `Connect-AppVentiXAzure` instead.

## Verifying the License

```powershell
Test-AppVentiXIsLicensed
```

## Using Entra ID Groups

Publishing tasks can be assigned to Entra ID groups, to Active Directory groups, or to a mix of both.

### Requirements

- Entra ID integration must be enabled in AppventiX Management Console ("Enable Entra ID (Azure AD) integration"). Without it, the commands return an error and no task is created or changed.
- The account you sign in with must be able to read groups in Entra ID. An app registration needs the Microsoft Graph application permission **Group.Read.All**.

### Signing in

Entra ID groups are looked up in Microsoft Graph to find their object ID. This uses the same sign-in as the Azure Blob configuration store, and also works when your configuration store is on a file share. Sign in once before you start, with any of the methods in [Signing in to Azure](#signing-in-to-azure):

```powershell
Connect-AppVentiXAzure
```

If you have not signed in at all, the first command that uses an Entra ID group shows a device code and waits until you have signed in. Signing in beforehand is the better choice for scripts. When you signed in with the Azure CLI, Azure PowerShell or an app registration and that sign-in no longer works, the command shows a warning instead of a device code.

The groups are looked up in the tenant you signed in to: the home tenant of your account for a device code sign-in, or the tenant you chose with the Azure CLI, Azure PowerShell or the app registration.

### Creating and changing publishing tasks

Use `-EntraIDGroup` for Entra ID groups and `-ADGroup` for Active Directory groups. `-Group` still works as an alias for `-ADGroup`, so existing scripts keep working.

```powershell
# Entra ID group only
New-AppVentiXPublishingTask -MachineGroupFriendlyName "Entra machines" `
    -EntraIDGroup "AppVentiX - Apps" `
    -Path "azure://appventix/content/Package_1.0.0.0_x64/Package_1.0.0.0_x64.msix"

# Active Directory and Entra ID groups in one task
New-AppVentiXPublishingTask -ADGroup "LAB.LOCAL\AppVentiX Test Machines" `
    -EntraIDGroup "AppVentiX - Apps", "AppVentiX Entra Operators" `
    -Path "\\fileserver.domain.local\content\Package_1.0.0.0_x64\Package_1.0.0.0_x64.msix"

# Replace the groups of an existing task
Set-AppVentiXPublishingTask -Id "bbcd6e36-dbeb-4fc3-9ffd-44388819722e" -EntraIDGroup "AppVentiX - Apps"

# Copy tasks to another machine group and assign them to an Entra ID group
Copy-AppVentiXPublishingTask -MachineGroupFriendlyname "Development" -NewMachineGroupFriendlyname "Entra machines" `
    -NewEntraIDGroup "AppVentiX - Apps"
```

Things to know:

- An Entra ID group can be specified by display name or by object ID. Entra ID allows several groups with the same display name. When that happens the command returns an error, and you can use the object ID instead.
- `Set-AppVentiXPublishingTask` and `Copy-AppVentiXPublishingTask` replace all groups of the task when you specify a new AD or Entra ID group. Specify both parameters to keep a mix.
- When `New-AppVentiXPublishingTask` gets only `-EntraIDGroup`, the default `Everyone` group is not added. Without any group parameter, the task is assigned to `Everyone`.
- With Entra ID integration enabled, the `Everyone` group applies to both AD and Entra ID users.

## Troubleshooting

For Azure sign-in errors, first see [When the sign-in does not work](#when-the-sign-in-does-not-work). If the problem remains, record it in a debug log and send the log to AppventiX support.

### Recording a problem

1. Enable debug logging. The folder is created if it does not exist:

    ```powershell
    Enable-AppVentiXDebugLogging -Path "C:\Temp\AppVentiX"
    ```

2. Run the command that fails.

3. Disable debug logging:

    ```powershell
    Disable-AppVentiXDebugLogging
    ```

The log is written to `AppVentiX-PS-Debug.jsonl` in the folder you chose. Debug logging only applies to the current PowerShell session, and new entries are added to an existing file.

### Recording the module import

If the problem occurs while the module is imported, set these environment variables in a new PowerShell session, before the import:

```powershell
$Env:AppVentiXEnableDebugLogging = $true                  # "1" or "true" enables the log
$Env:AppVentiXDebugLoggingPath   = "C:\Temp\AppVentiX"    # Optional, the default is $Env:TEMP

Import-Module AppVentiX
```

The module shows a warning with the location of the log. Logging stays on after the import, so you can also run the command that fails. When you are done, disable it and remove the variables:

```powershell
Disable-AppVentiXDebugLogging
Remove-Item Env:AppVentiXEnableDebugLogging, Env:AppVentiXDebugLoggingPath -ErrorAction SilentlyContinue
```

If the log cannot be written, the module shows a warning and the import continues without logging. Errors that occur before the module code starts, for example when the execution policy blocks the module, are not in the log. Send the error message itself in that case.

Do not set these variables permanently. The log has no size limit.

### Viewing the log

```powershell
Show-AppVentiXLog -Path "C:\Temp\AppVentiX"
```

Each line of the file is a separate JSON entry, so you can also open it in a text editor.

### Sending the log to support

Send `AppVentiX-PS-Debug.jsonl` to [support@appventix.com](mailto:support@appventix.com), together with the command you ran, the error message, and the approximate time of the problem.

Review the file before you send it:

- **Masked:** Entra ID access tokens and email addresses.
- **Can be included:** computer name, local paths (which can contain your Windows user name), user names of supplied credentials, configuration store paths, names of storage accounts, containers, files, sites and groups, and tenant and application IDs.

The module does not write the passwords, client secrets and refresh tokens it uses to sign in to the log.

## Next Steps

See the [Command Reference](commands/index.md) for a full overview of all available commands, organized by category.

---

*Copyright (c) AppventiX*
