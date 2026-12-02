# Export packages

A job that succeeds can copy its package to the **Content Store** that AppVentiX uses. The Content Store is a share, a folder, or a container in Azure Blob. Use it for AppVentiX Central View, or for each tool that gets packages from a folder.

## Set the Content Store

Set the Content Store in the application. The command line uses it, but cannot set it.

=== "GUI"

    1. Go to **Settings > Export**.
    2. Enter the **Content Store**: a full path, for example `\\server\share\packages` or `D:\Packages`. For Azure Blob, see [A Content Store in Azure Blob](#a-content-store-in-azure-blob).
    3. Set **Export every successful package**:
        - On: each job exports, unless its **Advanced** setting is off.
        - Off: a job exports only when its **Advanced** setting is on.
    4. Optional: tick **Remove a package and its notes from the output folder after the export**. This does not remove an App Attach folder. Remove it by hand when you no longer need it.
    5. Click **Save export**. The next job uses the settings. No restart is necessary.

    ![Settings, Export: the Content Store, Every package and Output folder, with Save export and Check location](images/settings-export.png)

    **Save export** also checks the Content Store. **Check location** does the same check alone. The service makes a test folder, writes a file, replaces it and removes both. It says that the Content Store can be written, or which step failed. A Content Store that fails is still saved, and Settings shows a warning.

    An empty Content Store turns export off.

=== "CLI"

    No command sets the Content Store or the credentials. Use the window. Two commands show what is set:

    ```
    AutomatedPackaging.Cli export show
    AutomatedPackaging.Cli export check
    ```

    - `export show` shows the Content Store of **Settings > Export**, whether each package is exported, and whether credentials of the share are saved. For Azure Blob, it shows the connection and when its certificate ends. It shows no user name and no password.
    - `export check` has the service do at the Content Store what an export does, as **Check location** does. The exit code is 0 when the service can write there.

    Both take `--json`.

## Safe by design

- A reader never sees a part of a package. Each file is written with a temporary name, and gets its name when it is complete.
- A package that did not arrive whole shows **Built, not exported** on the **Jobs** screen. **Export again** sends it.
- An AI agent can export a job again with `export_job`, to the Content Store that is saved. No AI agent can change the Content Store, or read or change its credentials.

## Permissions

**The service writes every export, as its own account.** On a share, that is the computer account, `<computer name>$`, not your account.

- In a domain, give the computer account, or a group such as **Domain Computers**, **Change** on the share and **Modify** on the folder.
- The account must be able to **create folders**. Each export first makes a folder for the package.
- In a workgroup, no other computer knows this computer account. Save credentials for the share (below), or use a local folder.

!!! warning "A share has two sets of permissions"
    An export through `\\server\share` must pass the folder permissions (NTFS) and the share permissions. The default share permission is **Everyone: Read**. With Read on the share, nobody can make a file through the share path, also not an elevated program.

    To test, make a folder in `\\server\share` in Explorer. Or run `Get-SmbShareAccess -Name <share>` on the machine with the share. For a share on the host itself, use the local path as the Content Store.

## Credentials of the share

Some shares do not know the account of this host. Examples are an Azure file share that is not in a domain, and a NAS in a workgroup. For such a share, save a user name and a password, or a key. The host uses them only for exports to that share.

1. On **Settings > Export**, enter the Content Store, for example `\\account.file.core.windows.net\content`. Click **Save export**. The check can fail at this point.
2. In the card **CREDENTIALS OF THE SHARE**, enter the **User name**:
    - an Azure file share with a key: `localhost\<storage account>`, and the key as the password;
    - an account of the NAS: `<NAS name>\<user>`, or only `<user>`;
    - an account of another domain: `DOMAIN\user` or `user@domain`.
3. Enter the **Password or key**. Click **Save credentials**.
4. Click **Check location**. The service does there what an export does, with these credentials.

<!-- PICTURE export-share-credentials.png: Settings > Export with a share as the Content Store, and the card CREDENTIALS OF THE SHARE -->

Where the credentials are used:

- The product uses them for an export, **Export again**, **Retry signing**, **Sign for release**, **Check location** and **Free up space**. It uses them only for the share that they were saved for.
- The connection is the export's own. Other jobs and other parts of the service cannot use it.
- Each job uses them, whoever started it: the window, the command line, the Scheduler or an AI agent. No command and no AI agent can read them or change them.
- The product refuses them on a DFS path, because Windows would send them to the server that the DFS link names. Enter the path of the share on its own server, `\\server\share`.
- Windows ignores such credentials for a share of this host itself. For that share, the computer account counts. Use the local path instead.

Where the credentials are kept:

- The product encrypts them for this computer, in the folder `secrets\export` of the data folder. Only Administrators and SYSTEM can open that folder and the file in it. Hyper-V Administrators cannot.
- After an update, the service closes the folder of an older version when it starts. Nothing is lost. **Prepare this host** checks the folder as **Password folder**.
- They are not in `host.json`, a backup, the support information or a log. The window does not show them again.
- A restore does not bring them back. Enter them again on the new host.
- If this host cannot read them, an export fails with `AP-PK-010`. It does not use the computer account instead. Enter the credentials again, or click **Remove credentials**.
- After **Remove credentials**, the service writes as the computer account again.

Use an account that has write access to this one share and nothing more. It must not be an administrator, and must not be able to sign in to other computers.

## A Content Store in Azure Blob

AppVentiX Central View and its agents can read packages from a container of a storage account. The host signs in as an App Registration of its own, with a certificate that stays on this host. The product keeps no secret. Do not use the App Registration of the AppVentiX agents. Its certificate is on each managed computer, so each of them could then replace packages.

You need a storage account and a container that exists, for example `content`. On **Settings > Export**, click **Connect to Azure Blob...**. Use an App Registration that exists, or let the window make one. The App Registration gets one role on one container.

### Use an App Registration that exists

1. Enter the storage account, the container, and a folder if you use one.
2. Enter the **Directory (tenant) ID** and the **Application (client) ID** of the App Registration.
3. Click **Make a certificate**. Its key is in the Personal store of this computer and cannot be exported. Or select a certificate that is there.
4. Click **Save .cer...**. In the Azure portal, open the App Registration. Then open **Certificates & secrets > Certificates**, and upload the file.
5. In the Azure portal, open the container, then **Access Control (IAM)**. Give the App Registration the role **Storage Blob Data Contributor**.
6. Click **Connect**.

<!-- PICTURE export-azure-existing.png: Connect to Azure Blob with an App Registration that exists, and a certificate that was made (account name contosostore) -->

### Make an App Registration

1. Select **Make an App Registration**. Click **Sign in**, and sign in with your own account in the browser. You need the right to make App Registrations. You also need the right to give roles on the storage account: Owner, or Contributor with User Access Administrator.
2. Select the storage account and the container. Change the name if you want.
3. Click **Make it**. The window shows the tenant, the subscription, the account, the container and what it would make. Click **Yes, make it**. It makes a certificate and the App Registration, and gives it the role on that one container. It gives no other right and makes no client secret.
4. The window then lists what it made, and how to remove each item. If a step fails, it removes the App Registration again and says so.
5. Click **Connect**. Azure can need some minutes to know a new role. So the window checks again until three checks in a row pass.

<!-- PICTURE export-azure-make.png: Connect to Azure Blob with Make an App Registration, signed in (account name contosostore) -->

<!-- PICTURE export-azure-make-question.png: the question that Make it asks, with the tenant, subscription, storage account and container -->

<!-- PICTURE export-azure-made.png: the list of what the window made, and how to remove each item -->

Your own sign-in stays in the memory of the window, and goes when you close it. If your tenant blocks the sign-in, the window shows what Entra says. Then click **Save script...**:

- Save the script in a folder that only administrators can write.
- Run it on this host, in an elevated PowerShell 7, after `az login`. It does the same as the window, and shows the IDs to enter in the window.
- It keeps what it made in `export-app.json` beside it. The script refuses that file when somebody else can write it.
- `-Remove` removes only a certificate and an App Registration that the script made. If you gave a `-DisplayName`, give it again with `-Remove`.

**Connect** does in the container what an export does: it writes, replaces, reads, lists and removes a file of its own. Only when this works, it saves the connection, and the address becomes the Content Store. **Check location** does the same later, as the service.

<!-- PICTURE export-azure-connected.png: Settings > Export connected to Azure Blob, with the date until which the certificate is valid -->

### What an export to Azure Blob does

- The folders and files are the same as on a share. Each folder also gets the empty file `.appventix-folder-marker`, as AppVentiX makes it. The export does not change `ContentCache.json`: Central View updates it.
- A certificate goes into the folder that the store has, also when it is named `certificates`. The export makes `Certificates` only when there is none.
- If the answer to the last step is lost, the host reads what the store has and decides from that. If it cannot read it, the job says so: "not known", or "exported, but not read back". Then click **Export again**.
- A reader never sees a part of a package. Azure checks each part as it arrives. The package gets its name in one step, after the host compared its bytes with the job.
- An App Attach folder gets its image and its `.appattach` file last. An AppGo folder gets its image, and then its `.appgo.json` file last. If a step fails, the files that were there come back.
- Two exports of one package at the same time never make a mix. One of them fails, and says so.
- **Free up space** removes a package from the output folder only when the bytes in the Content Store are the exported ones. It reads the whole package there to know this.

Limits and requirements:

- The public Azure cloud only.
- The host reaches `login.microsoftonline.com` and `<account>.blob.core.windows.net` over HTTPS. The service uses the proxy settings that Windows has for its own account, not yours. It follows no redirect.
- When the storage account has a firewall, allow the address of this host there.

### Renew the certificate

The bell and **Settings > Status** warn from 30 days before the certificate ends.

1. On **Settings > Export**, click **Change or renew...**.
2. Click **Make a certificate**.
3. Click **Sign in and upload**, or upload the `.cer` file yourself.
4. Click **Connect**.

The host uses the old certificate until the new one works. Remove the old one from the App Registration when you do not need it.

<!-- PICTURE settings-status-content-store.png: Settings > Status with the line Content Store certificate -->

**Another host, a restore, an import.** The connection is in `host.json`, so a backup has it. The key of the certificate cannot move. On another host, click **Change or renew...** and make a certificate there. **Disconnect** forgets the connection. It removes neither the certificate nor the App Registration.

When it fails, the message has `AP-PK-039` (the sign-in or the rights) or `AP-PK-040` (the store or the network) and the reason. See [Error codes](error-codes.md).

## Export one job

=== "GUI"

    In **Advanced…**, under **More** on the Build screen, set **Export the package** on or off for this job. It is not available while no Content Store is set. Below it, you can give this job its own time limit for the export: see [How long an export may take](#how-long-an-export-may-take).

    <!-- PICTURE build-advanced-export.png: Advanced on the Build screen, Export the package with its time, for a job that exports -->

    <!-- PICTURE build-advanced-no-export.png: Advanced on the Build screen, Export the package off, for a job that does not export -->

=== "CLI"

    Add `--export` or `--no-export` to `convert`. They override the Settings default for this job. `--export-idle-minutes <n>` gives this job its own time limit for the export.

    ```
    AutomatedPackaging.Cli convert D:\installers\7z2408-x64.msi --certificate-thumbprint <thumbprint> --export
    ```

    `--export` takes no path. With no Content Store set, the run is refused. Exit code 4 means that the package is built, and did not reach the Content Store.

## What an export writes

```
<Content Store>\<Name>_<Version>_<Architecture>\<Name>_<Version>_<Architecture>.msix
<Content Store>\<Name>_<Version>_<Architecture>\dependencies.txt     only with dependencies or prerequisites
<Content Store>\Certificates\<certificate name>_<thumbprint>.cer     only for a self-signed certificate
```

- The name, version and architecture come from the manifest of the package. For example, `7-Zip_26.3.0.0_x64`.
- A file with the same name is replaced. Nothing else in the folder changes.
- Each file is written with a temporary `.partial` name, then renamed. A reader never sees half a package.
- `dependencies.txt` lists what the target needs first: the dependencies of the package and the prerequisites of the job.
- The AppVentiX Agent automatically installs the certificates that it finds in the `Certificates` folder of the share.
- The certificate file holds only the public key. A certificate from a certificate authority is not exported.
- A folder under the Content Store that is a junction or a symbolic link is refused.

An AppGo package is exported as the files that are in the `.appgo` file. A folder or a share needs free space for these unpacked files, and 64 MB more. Automated Packaging asks for that space first. See [The export of an AppGo package](convert.md#the-export-of-an-appgo-package).

## When the copy fails

The job still ends as succeeded. The package is in the output folder. The job log ends with the warning `AP-PK-010` and the reason.

- The **Jobs** screen shows **Built, not exported**, with the reason under the facts of the job.
- The command line ends with exit code 4.

<!-- PICTURE jobs-not-exported.png: the Jobs screen with a job that shows Built, not exported, and the reason of AP-PK-039 -->

To try again:

1. Correct the Content Store. **Check location** on **Settings > Export** says if it works now.
2. Select the job on the **Jobs** screen.
3. Click **Export again**.

**Export again** copies the package that the job built, with no worker and no new build. It works only while the package is still in the output folder. An App Attach folder stays in the output folder after **Export again**. Remove it by hand when you no longer need it.

Two jobs with the same name and version write the same file in the output folder. Each job records the SHA-256 of its package. Each export compares it first. If the file is another package, the reason is "is not the package this job built". Then build the job again.

## How long an export may take

A job waits for its export as long as data arrives at the Content Store. When no data moves for 30 minutes, the job gives up on the export and shows **Built, not exported**. This counts for a share, a folder and Azure Blob. A part that is sent again is not progress.

- The time is on **Settings > Advanced**, card **EXPORT**: 1 to 1440 minutes. Click **Save export limit**. A job reads the time when its export begins.
- One job can have its own time: **Advanced…** on the Build screen, below **Export the package**. On the command line, use `--export-idle-minutes`. The value goes with a new version, a scheduled item and a recipe made from the job.
- An AI agent can make a job give up sooner than the host does, and not later.
- An export that moves ends after 24 hours at most. A cancel, or a stop of the service, ends it too.
- The job log shows the time and where it comes from. While the export moves, the log shows the amount and the percentage each minute.
- **Export again** and a re-sign have no such limit.

<!-- PICTURE settings-advanced-export.png: Settings > Advanced, the card EXPORT with Give up after and Save export limit -->
