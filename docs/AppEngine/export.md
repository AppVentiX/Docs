# Export packages

A job that succeeds can copy its package to one or more **export locations**. An export location is a share, a folder, or a container in Azure Blob. Use them for AppventiX Management Console, or for each tool that gets packages from a folder.

## The list of export locations

**Settings > Export** has the list. It starts empty: then no job exports. Add a location with the wizard. One or more locations can be a **default**: a job that selects no location exports to each default.

=== "GUI"

    1. Go to **Settings > Export**.
    2. Click **Add…**. The wizard asks one thing on each step, and shows the result before **Next**. Its first step asks for an **SMB share** (or a local folder) or **Azure Blob Storage**. See [Add a share](#add-a-share) and [Add a container in Azure Blob](#add-a-container-in-azure-blob).
    3. On the last step, give the location a **name**, for example `Packages` or `Management Console`. Jobs, the command line, the Scheduler and AI agents select a location by this name. A name has 1 to 40 letters, digits, spaces and `. _ ( ) -`, and two locations cannot have the same name. The wizard suggests the last folder of a share, and `<container> on <account>` for Azure, or `<container>-<folder> on <account>` with a folder.
    4. Tick **Default** on each location that a job exports to when it selects no location. A change is saved at once. When no location is a default, a job exports only to the locations selected for it.
    5. Optional: under **After an export**, tick **Remove from the output folder**, and click **Save export**. AppEngine then removes a package and its notes after the export, but only when each location of the job has the whole package. This does not remove an App Attach folder.

    <!-- PICTURE settings-export-list.png: Settings, Export: the list with two locations, one a default, and Add, Check location, Edit and Remove -->

    - **Check location** has the service do there what an export does. The service makes a test folder, writes a file, replaces it and removes both. It shows that the location can be written, or which step failed.
    - **Edit** opens the wizard for that location. **Remove** asks first. The packages that are there stay.

    An upgrade from a version with one export location keeps it: it becomes the first item of the list. It is a default when **Export every successful package** was on.

=== "CLI"

    No command adds a location or sets credentials. Use the window. Two commands show what is set:

    ```
    AppEngine.Cli export show
    AppEngine.Cli export check
    ```

    - `export show` shows each location: its name, its address, whether it is a default, and whether credentials of its share are saved. For Azure Blob, it shows when the certificate of its connection ends. It shows no user name and no password.
    - `export check` has the service do at each location what an export does, as **Check location** does. The exit code is 0 when the service can write to each location.

    Both take `--json`.

## Safe by design

- A reader never sees a part of a package. Each file is written with a temporary name, and gets its name when it is complete.
- A package that did not reach each of its locations shows **Built, not exported** on the **Jobs** screen. The reason shows the location. **Export again** sends it.
- The wizard saves a location only after its test passed. A change after the test takes the test away.
- An AI agent can select locations of the list by name. No AI agent can add, change or remove a location, or read or change credentials.

## Permissions

**The service writes every export, as its own account.** On a share, that is the computer account, `<computer name>$`, not your account.

- In a domain, give the computer account, or a group such as **Domain Computers**, **Change** on the share and **Modify** on the folder.
- The account must be able to **create folders**. Each export first makes a folder for the package.
- In a workgroup, no other computer knows this computer account. Save credentials for the share (below), or use a local folder.

!!! warning "A share has two sets of permissions"
    An export through `\\server\share` must pass the folder permissions (NTFS) and the share permissions. The default share permission is **Everyone: Read**. With Read on the share, nobody can make a file through the share path, also not an elevated program.

    To test, make a folder in `\\server\share` in Explorer. Or run `Get-SmbShareAccess -Name <share>` on the machine with the share. For a share on the host itself, use the local path as the Content Store.

## Add a share

1. On **Settings > Export**, click **Add…**. Select **SMB share**, and click **Next**.
2. Enter the full path, for example `\\server\share\packages` or `D:\Packages`. Click **Next**.
3. By default, the service writes as the computer account. When the share does not know that account, select **Use another account on this share** (see [Credentials of the share](#credentials-of-the-share)). Click **Next**.
4. Click **Test**. The service does there what an export does. Click **Next**.
5. Give the location a name, tick **Default** if you want, and click **Save**.

<!-- PICTURE export-wizard-share.png: the wizard on the Path step of a share, with the step bar, the result and Back, Next and Cancel -->

## Credentials of the share

Some shares do not know the account of this host. Examples are an Azure file share that is not in a domain, and a NAS in a workgroup. For such a share, save a user name and a password, or a key, in the wizard. The host uses them only for exports to that share.

On the **Account** step of the wizard, select **Use another account on this share**, and enter the **User name**:

- an Azure file share with a key: `localhost\<storage account>`, and the key as the password;
- an account of the NAS: `<NAS name>\<user>`, or only `<user>`;
- an account of another domain: `DOMAIN\user` or `user@domain`.

Enter the **Password**. The **Test** step saves the credentials for this share, and the service tests with them. If you click **Cancel** after that, the credentials go again. Locations on the same share use the same credentials. They go when you remove the last location on that share.

Where the credentials are used:

- AppEngine uses them for an export, **Export again**, **Retry signing**, **Sign for release**, **Check location** and **Free up space**. It uses them only for the share that they were saved for.
- Windows connects to the share with them for the time of the export, and keeps that sign-in for some minutes after it. In that time, all programs in the same Windows session reach that server with this account: the service's own account, or your elevated programs. Other shares of that server count too.
- Windows allows one account for each server in a session. When this host is already connected to that server with another account, the export stops and tells you (error 1219). Wait some minutes, or close the other connection, then try again.
- Each job uses them, whoever started it: the window, the command line, the Scheduler or an AI agent. No command and no AI agent can read them or change them.
- AppEngine refuses them on a DFS path, because Windows would send them to the server that the DFS link names. Enter the path of the share on its own server, `\\server\share`.
- Windows ignores such credentials for a share of this host itself. For that share, the computer account counts. Use the local path instead.

Where the credentials are kept:

- AppEngine encrypts them for this computer, in the folder `secrets\export` of the data folder. Only Administrators and SYSTEM can open that folder and the file in it. Hyper-V Administrators cannot.
- After an update, the service closes the folder of an older version when it starts. Nothing is lost. **Prepare this host** checks the folder as **Password folder**.
- They are not in `host.json`, a backup, the support information or a log. The window does not show them again.
- A restore does not bring them back. Enter them again on the new host.
- If this host cannot read them, an export fails with `AP-PK-010`. It does not use the computer account instead. Enter the credentials again, or click **Edit** on the location and enter them again.

Use an account that has write access to this one share and nothing more. It must not be an administrator, and must not be able to sign in to other computers.

## Add a container in Azure Blob

AppventiX Management Console and its agents can read packages from a container of a storage account. The host signs in as an App Registration of its own, with a certificate that stays on this host. AppEngine keeps no secret. Do not use the App Registration of the AppventiX agents. Its certificate is on each managed computer, so each of them could then replace packages.

On **Settings > Export**, click **Add…**, select **Azure Blob Storage**, and click **Next**. The first step has a link to this section.

1. **Sign in**: click **Sign in**, and sign in with your own account in the browser. The wizard then goes on to **Directory** by itself. If your tenant blocks the sign-in, or you do not have the rights, select **No sign-in, I type the details**. Then you type each step.
2. **Directory**: the step reads the subscriptions of the directory when it opens, and again when you select another directory. One subscription is selected; select another if you need it. Or type the **Directory (tenant) ID**.
3. **Storage account**: **Existing storage account** is the default, and the step reads the list when it opens. Select one. Or select **New storage account**, and enter a name, a resource group and a region. Read what **Make new** makes, and click **Make new**. A new account is private: no anonymous read, HTTPS and TLS 1.2 only.
4. **Container**: the step reads the containers when it opens. Select one, or enter a name, read what **Make new** makes, and click **Make new**. Enter a folder in the container if you use one.
5. **App Registration**: select one of the directory, or click **Make new**. Before the click, the step shows what **Make new** makes. It makes the App Registration and its service principal in the directory. It makes a certificate with the same name in `LocalMachine\My` on this computer. The App Registration gets the public part of the certificate. It gets no client secret and no API permission.
6. **Certificate**: after **Make new** on step 5, the certificate made with it is selected, and the step tells you. Click **Next**. Otherwise, **Make a certificate**, or select one. For an App Registration that you selected, read what **Upload to the App Registration** adds, and click it. Or click **Save the public part (.cer)** and upload it in the Azure portal. The list leaves out the channel authorities of the workers: a certificate that signs the workers' channel does not sign in to Azure.
7. **Role**: the step reads whether the App Registration has **Storage Blob Data Contributor** on the container when it opens. **Check** reads it again and changes nothing. When the role is missing, **Give the role** shows, with what it gives. Click it.
8. **Test**: click **Test**. It writes, replaces, reads, lists and removes a file of its own. Azure can need some minutes to know a new role, so the test tries again until three tests in a row pass.
9. **Summary**: give the location a name, tick **Default** if you want, and click **Save**. The summary lists what the wizard made in Azure.

<!-- PICTURE export-wizard-azure-account.png: the wizard on the Storage account step, signed in, New storage account selected, with what Make new makes (BL-603: take again) -->

<!-- PICTURE export-wizard-azure-summary.png: the Summary step with the name, Default and what the wizard made -->

A moving bar shows at the bottom of the window while Azure works or the test runs.

Your own sign-in stays in the memory of the window, and goes when you close it. A certificate that the wizard made and did not save goes when you click **Cancel**.

**No sign-in.** Each step then has a box to type in. The **Role** step cannot check the role: give it yourself in the portal (**Access Control (IAM)** of the container), or with the script. Click **Save script**:

- Save the script in a folder that only administrators can write.
- Run it on this host, in an elevated PowerShell 7, after `az login`. It makes the App Registration, the certificate and the role, and shows the IDs to type in the wizard.
- It keeps what it made in `export-app.json` beside it. The script refuses that file when somebody else can write it.
- `-Remove` removes only a certificate and an App Registration that the script made.

Each Azure Blob location has its own connection, for its storage account and its container only. **Check location** does the test again later, as the service.

### Rights for each step

The blue question mark beside the title of a step shows what the step asks. A step that changes Azure shows what it makes, and its question mark shows the right it needs, before you click. For steps 3, 4 and 7 the wizard asks Azure for the rights of your account at that place, and warns when one is missing. It does not stop the click: a deny assignment and the condition of a role assignment are not in that answer. When Azure refuses (HTTP 403), the message shows the right, and the way without it.

| Step | Change | The right you need |
|---|---|---|
| 3 Storage account | **Make new** | Contributor or Storage Account Contributor on the resource group. A new resource group: Contributor on the subscription |
| 4 Container | **Make new** | Contributor or Storage Account Contributor on the storage account |
| 5 App Registration | **Make new** | The directory lets users register applications, or Application Developer or Application Administrator |
| 6 Certificate | **Upload to the App Registration** | Owner of the App Registration, or Application Administrator or Cloud Application Administrator |
| 7 Role | **Give the role** | Owner, User Access Administrator or Role Based Access Control Administrator on the container or above it |
| 2, 3, 4 | The lists | Reader on the subscription or on the storage account |

Without a right, ask an administrator. Steps 5 to 7 are also in the script (above). An administrator makes a storage account or a container in the Azure portal; then you select **No sign-in** and type its name.

### What an export to Azure Blob does

- The folders and files are the same as on a share. Each folder also gets the empty file `.appventix-folder-marker`, as AppventiX makes it. The export does not change `ContentCache.json`: Management Console updates it.
- A certificate goes into the folder that the store has, also when it is named `certificates`. The export makes `Certificates` only when there is none.
- If the answer to the last step is lost, the host reads what the store has and decides from that. If it cannot read it, the job tells you that the state is not known, or that the file could not be read back in the Content Store. Then click **Export again**.
- A reader never sees a part of a package. Azure checks each part as it arrives. The package gets its name in one step, after the host compared its bytes with the job.
- An App Attach folder gets its image and its `.appattach` file last. An AppGo folder gets its `.appgo` file in one step. If a step fails, the files that were there come back.
- Two exports of one package at the same time never make a mix. One of them fails, and tells you.
- **Free up space** removes a package from the output folder only when the bytes in the Content Store are the exported ones. It reads the whole package there to know this.

Limits and requirements:

- The public Azure cloud only.
- The host reaches `login.microsoftonline.com` and `<account>.blob.core.windows.net` over HTTPS. The service uses the proxy settings that Windows has for its own account, not yours. It follows no redirect.
- When the storage account has a firewall, allow the address of this host there.

### Renew the certificate

**Notifications** (the bell at the right of the top bar) and **Settings > Status** warn from 30 days before a certificate ends.

1. On **Settings > Export**, click **Edit** on the location.
2. On the **Certificate** step, click **Make a certificate**, then **Upload to the App Registration**, or upload the `.cer` file yourself.
3. On the **Test** step, click **Test**. Then click **Save**.

The host uses the old certificate until the new one passed the test. Remove the old one from the App Registration when you do not need it.

**Another host, a restore, an import.** The list is in `host.json`, so a backup has it. The key of a certificate cannot move. On another host, click **Edit** on each Azure Blob location and make a certificate there. **Remove** forgets a location. It removes neither the certificate nor the App Registration.

When it fails, the message has `AP-PK-039` (the sign-in or the rights) or `AP-PK-040` (the store or the network) and the reason. See [Error codes](error-codes.md).

## Export one job

A job exports to the defaults of the list, unless you select other locations for it.

=== "GUI"

    On the Build screen, click **Advanced…** under **More**, and set **Export the package** on or off for this job. With more than one location, a tick box for each location shows below it. The defaults are ticked. Tick the locations for this job. It is not available while the list is empty. Below it, you can give this job its own time limit for the export: see [How long an export may take](#how-long-an-export-may-take).

    <!-- PICTURE build-advanced-export-locations.png: Advanced on the Build screen, Export the package with a tick box for each location -->

=== "CLI"

    Add `--export-to <name>` to `convert`, one time for each location, or with names separated by commas. `--export` exports to the defaults. `--no-export` exports nothing. `--export-idle-minutes <n>` gives this job its own time limit for the export.

    ```
    AppEngine.Cli convert D:\installers\7z2408-x64.msi --certificate-thumbprint <thumbprint> --export-to "Management Console" --export-to Archive
    ```

    `--export-to` takes a name of the list, not a path. A name that is not in the list is refused, and the message shows the list. `--export` is refused when the list has no default. Exit code 4 means that the package is built, and did not reach each of its locations.

A scheduled item keeps the choice of its form. When a location that it chose is removed from the list, that export fails and the others go on. An AI agent uses `exportTo`: see [MCP](mcp.md).

## What an export writes

```
<export location>\<Name>_<Version>_<Architecture>\<Name>_<Version>_<Architecture>.msix
<export location>\<Name>_<Version>_<Architecture>\dependencies.txt     only with dependencies or prerequisites
<export location>\Certificates\<certificate name>_<thumbprint>.cer     only for a self-signed certificate
```

- The name, version and architecture come from the manifest of the package. For example, `7-Zip_26.3.0.0_x64`.
- A file with the same name is replaced. Nothing else in the folder changes.
- Each file is written with a temporary `.partial` name, then renamed. A reader never sees half a package.
- `dependencies.txt` lists what the target needs first: the dependencies of the package and the prerequisites of the job.
- The AppventiX Agent automatically installs the certificates that it finds in the `Certificates` folder of the share.
- The certificate file contains only the public key. A certificate from a certificate authority is not exported.
- A folder under the Content Store that is a junction or a symbolic link is refused.

An AppGo package is exported as the `.appgo` file. See [The export of an AppGo package](convert.md#the-export-of-an-appgo-package).

## When the copy fails

The job still ends as succeeded. The package is in the output folder. The job log ends with the warning `AP-PK-010` and the reason. A failure at one location does not stop the export to the next.

- The **Jobs** screen shows **Built, not exported**, with the reason under the facts of the job. With more than one location, the reason shows the location.
- The command line ends with exit code 4.

<!-- PICTURE jobs-not-exported.png: the Jobs screen with a job that shows Built, not exported, and the reason of AP-PK-039 -->

To try again:

1. Correct the location. **Check location** on **Settings > Export** shows if it works now.
2. Select the job on the **Jobs** screen.
3. Click **Export again**. A window shows the list. The locations of the job that do not have the package are ticked. You can tick other locations too. A location that has the package gets it again only after you agree.

<!-- PICTURE export-again-window.png: Export again, with a location that has the package and one that does not -->

**Export again** copies the package that the job built, with no worker and no new build. It works only while the package is still in the output folder. An App Attach folder stays in the output folder after **Export again**. Remove it by hand when you no longer need it.

Two jobs with the same name and version write the same file in the output folder. Each job records the SHA-256 of its package. Each export compares it first. If the file is another package, the reason is "is not the package this job built". Then build the job again.

## Free up space

**Free up space** on the **Jobs** screen offers exported packages in two groups:

- **Exported packages**: each location of the job has the whole package.
- **Packages that only some export locations have**: the window shows the locations that do not have them. After the removal, you cannot export them there again.

It never offers a package that no location has. Each copy is read back just before the removal.

## How long an export may take

A job waits for its export as long as data arrives at the Content Store. When no data moves for 30 minutes, the job gives up on the export and shows **Built, not exported**. This counts for a share, a folder and Azure Blob. A part that is sent again is not progress.

- The time is on **Settings > Export**, card **Time limit for an export**: 1 to 1440 minutes. Click **Save export limit**. A job reads the time when its export begins.
- One job can have its own time: **Advanced…** on the Build screen, below **Export the package**. On the command line, use `--export-idle-minutes`. The value goes with a new version, a scheduled item and a recipe made from the job.
- An AI agent can make a job give up sooner than the host does, and not later.
- An export that moves ends after 24 hours at most. A cancel, or a stop of the service, ends it too.
- The job log shows the time and where it comes from. While the export moves, the log shows the amount and the percentage each minute.
- **Export again** and a re-sign have no such limit.

![Settings, Export: the card Time limit for an export](images/settings-export-time-limit.png)
