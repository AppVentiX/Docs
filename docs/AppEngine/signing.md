# Signing

Every package is signed. The signing certificate decides the publisher of the package. To Windows, a different publisher is a different application.

You can sign with:

- a code signing certificate in the computer store of the host,
- an Azure Artifact Signing profile,
- a test certificate that AppEngine makes.

## The packaging tools of the host

The host unpacks, packs and signs with `makeappx.exe`, `signtool.exe` and `makecat.exe` from the Windows SDK. AppEngine does not ship them.

1. Go to **Settings > Media**, card **Software**.
2. On the row **Windows SDK tools (MakeAppx, SignTool, MakeCat)**, click **Download**.

AppEngine gets the pinned `Microsoft.Windows.SDK.BuildTools` package from Microsoft. It checks that each file is signed by Microsoft, and puts the files in `<workingDir>\Distro\Tools\WindowsSdk`. Nothing goes to the network until you click the button. The row then shows "Ready. Each file is signed by Microsoft." with a green check.

On a host with no internet, install the Windows SDK. AppEngine then uses the tools under `Windows Kits\10\bin`, and tells you.

## Certificates

Only the **computer** store signs a job: `LocalMachine\My`. The AppEngine service runs every job, and it cannot read your own store (`CurrentUser\My`).

=== "GUI"

    Go to **Settings > Signing**.

    - **Signing certificates** lists each certificate in the computer store that has a private key and can sign code. When there is none, the card tells you what to do.
    - **Test** signs a temporary file with the certificate. It shows the subject and the publisher that the certificate gives.
    - **View** opens the Windows certificate dialog for the certificate. It shows the public part only, so the dialog can never offer the private key. **Install Certificate** and **Edit Properties** are off. To export the public certificate, click **Copy to File** on the **Details** tab. It offers DER, Base-64 and PKCS #7 only.
    - Each row shows the thumbprint and the expiry date. Two certificates with the same subject can be told apart.
    - **Remove** deletes a test certificate that this host made, with its private key. See [Remove a test certificate](#remove-a-test-certificate).
    - **In your own certificate store** lists code signing certificates that are only in your own store. **Move to this computer** moves the certificate and its private key to the computer store.

    A key that you cannot export cannot move. Import the certificate again from its PFX file into the computer store.

=== "CLI"

    List the certificates and the Azure profiles that this host can sign with:

    ```
    AppEngine.Cli certificates
    AppEngine.Cli certificates --json
    ```

    Give the thumbprint to `convert` with `--certificate-thumbprint`. When the host has exactly one certificate, `convert` uses it. Give the ID of an Azure profile with `--signing-profile` instead.

    The JSON output is one array. Certificates come first, with `"kind": "Certificate"`, `thumbprint`, `name`, `subject`, `selfSigned`, `expires` and `expired`. Then the Azure profiles, with `"kind": "AzureArtifactSigning"`, `id`, `name`, `subject` and `tested`.

    The command line lists certificates. It does not remove them. Use **Settings > Signing** in the application.

## A test certificate

A test certificate is free, and you have it in one click. It is also a valid choice for packages that go to your users, when their machines trust it. An MSIX package installs only where the certificate is in Trusted People. The AppventiX Agent installs the certificates that are in the `Certificates` folder of the Content Store.

Go to **Settings > Signing** and click **Generate a test certificate**.

- The default subject is `CN=AppEngine Test Signing`. You can change it first. The subject becomes the publisher of each package that it signs.
- The certificate goes into the computer store, with a key that cannot be exported. It is valid for two years.
- It shows as **self-signed** on Settings and on the Build screen.

When it is done, the card shows "Made a test certificate, valid until …", with the **Subject**, **Thumbprint**, **Publisher ID** and **Public certificate**. The public certificate is `%ProgramData%\AppventiX\AppEngine\certificates\<thumbprint>.cer`. Below "To import it by hand on a target machine, as administrator:", the card gives the command with that path filled in.

A package signed this way installs only where the certificate is trusted. **Trust it on this machine…** adds it to Trusted People on the host. The card then shows "This machine trusts it." [Export](export.md) puts the `.cer` file in the `Certificates` folder of the Content Store. The AppventiX Agent automatically installs the certificates that it finds in that folder of the share, so you do nothing on machines with the agent. See [MSIX certificates](../admin-guide/msix-certificates/index.md). On other machines, copy the `.cer` file to each machine, and run this command there as administrator:

```powershell
Import-Certificate -FilePath '<path to the .cer>' -CertStoreLocation Cert:\LocalMachine\TrustedPeople
```

On a machine that does not trust the certificate, the package does not install. The package itself is correct. AppEngine's code for this is `AP-VF-004`.

A certificate that the machines already trust is recommended for production. An AppGo package is not signed, so it needs no certificate.

The smoke test trusts the certificate of the job in the worker. You do not need to do this for the worker.

### Remove a test certificate

Go to **Settings > Signing** and click **Remove** on the row of the certificate. **Remove** is also on the rows under **In your own certificate store**.

- **Only a test certificate that this host made is removed.** For another certificate, AppEngine shows that this host has no record that it made it. It removes nothing. This is also so for a certificate of another program with the same friendly name. The record is the file `certificates\<thumbprint>.cer` in the data folder. Keep that file until the certificate is removed. To remove such a certificate, use `certlm.msc`.
- **A certificate in use is not removed.** AppEngine names each item that uses it:
    - **Settings > AI agents (MCP)**, when AI agents can sign with it. Clear its tick and click **Save**.
    - A **Scheduler** item that signs with it. Give the item a different certificate, or remove the item.
    - Jobs in the queue that sign with it. Wait for them, or cancel them.
    - A job that failed at signing and waits for **Retry signing**, or a test-signed job that waits for **Sign for release**. AppEngine names each job by its application and ID. Sign it, or remove the job on the **Jobs** screen. A job whose package is no longer in its folder does not count.
    - A **Scheduler** item with no certificate of its own, whose earlier job signed with it. Its next version signs as that job did. Give the item a certificate, or remove the item.
- **A question shows the subject, the thumbprint and the expiry date.** You cannot undo the removal. Click **OK** to remove the certificate and its private key.

When the same certificate is in the computer's store and in your own store, one **Remove** removes the computer's copy. The message shows that your copy stays. To remove it too, click **Remove** on its row under **In your own certificate store**. A certificate whose private key is already gone is removed too.

The public certificate (`<thumbprint>.cer`), the Trusted People entries and the packages that it signed stay. A machine that trusts the certificate still installs those packages.

AI agents (MCP) cannot remove a certificate.

## Azure Artifact Signing

An Azure Artifact Signing profile signs with a certificate that stays in Azure. Public Trust and Private Trust profiles are both supported.

1. Go to **Settings > Signing**, card **Azure Artifact Signing**.
2. Click **Add a profile**. The **Add a profile** window opens. Or click **Fill from Azure…** to fill it from your Azure account.
3. Enter **Tenant ID**, **Subscription ID**, **Resource group**, **Signing account**, **Certificate profile**, **Region** and **Trust**. The blue question marks at the right of the window explain the cards and the fields.
4. Enter the **Client ID** and **Client secret** of a service principal. The service signs as this principal.
5. Click **Save profile**. The window closes. **Cancel** or Esc closes it and saves nothing.
6. Click **Test** on the row of the profile.

**Edit** on the row of a profile opens the **Edit profile** window for that profile.

**Remove** asks first. It deletes the client secret of the profile from this host, and you cannot undo it.

**Get the client tools** gets the Artifact Signing client tools from NuGet. **Test** also gets them when they are missing. **Download** on their row of **Settings > Media** does the same, and host preparation gets them when you tick them on its **Media** page.

The service principal needs the *Artifact Signing Certificate Profile Signer* role on the certificate profile. AppEngine keeps the client secret encrypted in the data folder, in `secrets\azure-signing`. Only Administrators and SYSTEM can open that folder, as for the credentials of a share ([Export packages](export.md#credentials-of-the-share)).

A profile must pass **Test** before it can sign a job. The publisher of the package is the subject that the last test signed as. A Private Trust package shows a warning on the host (`AP-VF-004`), because its root is not trusted there. This is not a failure.

## Timestamp servers

Each signature gets a timestamp, so a package stays valid after its certificate ends. AppEngine gets the timestamp from a server on the internet. When one server does not answer, AppEngine uses the next one.

**Settings > Signing**, card **Timestamp servers**, shows the servers in the order that AppEngine tries them. The default list is:

1. `http://timestamp.digicert.com`
2. `http://timestamp.sectigo.com`
3. `http://timestamp.globalsign.com/tsa/r45standard`

![Settings, Signing: the card Timestamp servers with the default list](images/settings-timestamp-servers.png)

An Azure Artifact Signing profile first tries the server of Microsoft, `http://timestamp.acs.microsoft.com`. The AppEngine host must be able to connect to at least one of the servers. Most of them use plain HTTP on port 80.

- To add a server, enter its address and click **Add**. The address begins with `http://` or `https://`, and the server must support RFC 3161. The list can have 10 servers.
- To change the order, click **Up** or **Down**.
- To remove a server, click **Remove**. One server always stays in the list.
- To get the default list again, click **Back to the default**.

Each change is saved immediately. The next job, **Test** and **Retry signing** use it. A server gets only a hash of the signature, never the package.

AppEngine tries each server two times, and stops after four minutes for all servers together. The job log names the server that gave the timestamp, and each server that did not.

## A certificate on a hardware token

A certificate on a hardware token asks for its PIN each time SignTool signs. AppEngine stops SignTool after 2 minutes. If nobody types the PIN in that time, the job fails with `AP-SG-008`. AppEngine checks a timestamp server before it uses the key, so the token does not ask for its PIN for a server that does not answer.

To give more time, go to **Settings > Signing**, card **Time limit for SignTool**. Type a number of minutes from 1 to 30, and click **Save time limit**. The next job, **Test** and **Retry signing** use it.

A job that failed this way keeps its package. Click **Retry signing** on the **Jobs** screen to sign it again without a new capture.

## Change the certificate of an application

The certificate or profile of a job is the publisher of the package. A package with a new publisher installs beside the old package. It does not update it. Remove the old package from the machines that have it. The package name stays the same.

Next: [Convert an installer](convert.md).
