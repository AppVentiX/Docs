# Troubleshooting

Many failures do not look like their cause. A missing licence file looks like a broken image. A firewall rule looks like a job that did nothing. Find the symptom here before you change things.

`<workingDir>` is the working directory, by default `C:\AppEngine`. `<dataFolder>` is `%ProgramData%\AppventiX\AppEngine`.

## Where to look

| You want to know | Look here |
|---|---|
| Why a job failed | `<workingDir>\jobs\<job id>\job.log`, or select the job on the **Jobs** screen. The last lines give the `AP-` code |
| What the installer did in the worker | `<workingDir>\jobs\<job id>\Collected files\`. The conversion log of the packaging tool contains the command and the exit code |
| Why an image build or update failed | `<workingDir>\Logs\prep-<worker>-<run id>.log` |
| What hardening changed in a worker | `<workingDir>\Logs\<run id>\image-prep-manifest.json` |
| What host preparation changed | `<workingDir>\Logs\host-preparation-<date>-<time>.json` |
| What the application did | `<workingDir>\Logs\app-<date>.log` |
| What the service did | `<workingDir>\Logs\service-<date>.log` |
| What the command line did | `<workingDir>\Logs\cli-<date>.log` |
| Which PowerShell commands AppEngine sent to a worker | `<workingDir>\Logs\diagnostics-<yyyyMMdd>.log`. One line for each command. It is on by default |

=== "GUI"

    Select a failed job on the **Jobs** screen. The detail of the job shows the failure under the step bar: the code, a headline, what to try and **Copy diagnostic**. Where a step tells you to read the detail, the failure shows the detail too. A job that the queue refused when it was to start (`AP-IM-035`) shows the code of its cause in the **State** column, for example `AP-LC-010`. When the cause has no code, the column shows **Refused**. With a code, the failure starts with the cause: its code, its title and what to try. The refusal and `AP-IM-035` follow. The step bar shows the step that failed, with the number of each step in its segment. A failed image build shows the code under the step list in the **Build a worker** window.

=== "CLI"

    A failed `convert` exits with code 2, and shows the `AP-` code and the detail. With `--json`, the code is in `failureCode`. Exit code 1 lists what stopped the job before it started.

The failure quotes what the worker or the tool reported, after "Observed:". A stack trace is not quoted there. The job log has it, in a line that starts with "Left out of the failure text".

### Turn off the diagnostic trace

The diagnostic trace is on by default. To turn it off, set this registry value on the host:

| Key | Value | Type | Data |
|---|---|---|---|
| `HKEY_LOCAL_MACHINE\Software\AppventiX\AppEngine` | `DiagnosticLogging` | DWORD | `0` turns the trace off. `1`, or no value, keeps it on |

The application, the host service and the command line read the value when they start. After a change, restart the application and the service `AppEngineService`. If AppEngine cannot read the value, the trace stays on. Support can ask you for this file, so turn it on again before you reproduce a problem.

## Installation and host preparation

| Symptom | Cause | What to do |
|---|---|---|
| The service shows **Problem**: "The AppEngine service cannot run jobs: the worker listener is not set up correctly." Host preparation is done | The channel configuration is incomplete, its certificate is missing, or this host does not have the address of the listener. The log of the service shows which | Run host preparation. If it did not restart the service, restart **AppventiX AppEngine** in **Services** |
| The service shows **Problem**: "The AppEngine service cannot run jobs, because it cannot listen on port …" | Another program uses the port of the worker listener, or Windows keeps the port for another use. The message gives what Windows said | Stop that program, then restart the service |
| "No image can build for … This host has no worker yet." | Host preparation is done. The first worker is next | Build a worker on **Workers**. A restart is not necessary |
| Host preparation opens each time that the application starts | Host preparation did not apply its changes on this host yet. The application keeps a record after **Apply the changes**, or after a host check that finds nothing that needs action. A host prepared by an earlier version opens host preparation one time only | Go to the **Apply** page of host preparation, and click **Apply the changes** |
| `hyperv.edition` (**Windows edition**) fails on Windows Server: "… is a Server Core installation." | Server Core has no desktop. The application needs one | Use a host with Windows Server with Desktop Experience. Windows cannot change a Server Core installation into one |
| `hyperv.role` (**Hyper-V role**) fails: "The state of … could not be read." | Windows did not give the state. The text has the reason | Start host preparation as an administrator. If the reason stays, run the command of the remedy by hand |
| `hyperv.module` (**Hyper-V PowerShell module**) fails on Windows Server, and **Hyper-V role** passes | The role was installed without its management tools | Click **Apply the changes** in host preparation: it installs the module. By hand, run `Install-WindowsFeature -Name RSAT-Hyper-V-Tools -IncludeAllSubFeature`, then run host preparation again |
| `hyperv.switch` (**Virtual switch**) fails at Apply with `0x800700B7` after the restart | Not known. The next Apply made the switch | Apply again. Keep the `host-preparation-*.json` record of the Apply that failed: it has the full error |
| `hyperv.virtualisation` (**Hardware virtualisation**) fails: "This host is a virtual machine without nested virtualisation." | The processor of the virtual machine does not offer VT-x or AMD-V | Turn off the virtual machine. Turn on nested virtualization (Hyper-V: `Set-VMProcessor <name> -ExposeVirtualizationExtensions $true`). Start it and run host preparation again |
| `hyperv.powercli` (**VMware PowerCLI**) warns | VMware PowerCLI exports cmdlet names that are the same as names of Hyper-V, such as `Get-VM`. All works until something imports PowerCLI. Then it looks as if Hyper-V lost a virtual machine | AppEngine qualifies its own calls, and it sets `Get-VM` to Hyper-V before it opens PowerShell Direct. In other scripts on this host, qualify your calls as `Hyper-V\<cmdlet>`. `Import-Module Hyper-V` is not enough: it wins only until something imports PowerCLI after it. `New-PSSession -VMName` and `-VMId` also run `Get-VM`: first run `Set-Alias -Name Get-VM -Value 'Hyper-V\Get-VM'` |
| The MSI stops: "needs the .NET 10 Runtime (x64)" or "the ASP.NET Core 10 Runtime (x64)" | A runtime is missing. | Install the runtime that the message names, then start the MSI again. See [Install](install.md) |
| The MSI stops: "The data folder … is not safe to use" | Another account owns or can change the data folder, or the folder `secrets` in it. Or `secrets` is a link | See [Install](install.md#what-the-installer-does) |
| The MSI stops: "The working directory … is not safe to use" or "must be a folder, not a drive" | A first installation checks a working directory that is already there. An account that is not an administrator owns it or can change it, or it contains a link. Or `WORKINGDIR` is the root of a drive | See [Install](install.md). Delete or move the folder, or give a folder, for example `D:\AppEngine` |
| Exit code 3010, or the Apply page asks for a restart | Host preparation turned on Hyper-V | Restart, then apply again |
| Exit code 3011, or `hyperv.operatorgroup` still fails | You were added to Hyper-V Administrators | Sign out of Windows and sign in again |
| A second Apply shows "This account is already in Hyper-V Administrators" | You applied again before the sign-out. This is not an error | Sign out of Windows and sign in again |
| Host check **Host service in Hyper-V Administrators** warns | `NT SERVICE\AppEngineService` is not in Hyper-V Administrators. MCP clients cannot build a worker until it is | Let **Apply the changes** fix it. Apply adds only that account to only that group. The service uses the group after it starts again. Host preparation restarts it when no job runs |
| MCP `worker_build` stops at step 1: "Operator group: NT SERVICE\AppEngineService is not in Hyper-V Administrators" | Through MCP, the service builds the worker, and Hyper-V Administrators must include its account. The application and the command line do not use the service | Run host preparation and apply **Host service in Hyper-V Administrators**. It adds only that account to only that group. Host preparation then restarts the service when no job runs. If a job runs, restart the service in Services later |
| `hyperv.workervolume` fails | Less than 60 GB free, or the volume is not NTFS or ReFS | Free disk space, or install again on a different volume |
| "A worker of this size, the other workers (…) and Windows on the host need about … GB of memory together." | The memory of all workers that are not retired does not fit the host. This is a warning: the build goes on, but not all workers can run at the same time | Give the worker less memory, remove a worker that you do not use, or add memory |
| "The disk can grow to … GB … so it could run full." | The drive of the workers has less free space than the full disk and the memory of the worker. This is a warning | Make space on the drive, or use a smaller disk |
| `product.listener.allow` or `product.sinkhole.allow` fails | No firewall rule lets the service receive the agent port or UDP 53. Without it, a job ends after three minutes and does nothing | Let **Apply the changes** make the rules |
| `product.kms.allow` warns | For one or more of the programs that run the KMS relay, no inbound firewall rule lets a worker reach it on TCP 1688. The program that builds or updates an image runs the relay: the application, the command line (`worker build`, `worker update`), or the service (MCP). The check shows the programs that have no rule | Let **Apply the changes** make the missing rules: "AppEngine KMS relay", "… (command line)" and "… (service)". Apply leaves the rules that are there already |
| `product.workers.address` warns: "… share 172.31.7.2" | Two workers have the same address | **Update** each worker that it names |
| `product.adk` warns | `oscdimg` is not installed. **Scan and prepare…** is not available | Tick **Windows ADK Deployment Tools** on page 3 of host preparation, **Media**, and click **Apply the changes**. Or click **Download and install** on **Settings > Media**. Or install the Deployment Tools manually |
| `product.sinkhole.block` fails | An enabled inbound **Block** rule covers the ports of the service. Windows creates these rules when somebody closes a firewall prompt. Windows applies Block before Allow, and creates the rules again later | Let **Apply the changes** turn them off. Apply turns off only a rule that names a program of AppEngine. It names each other rule and does not change it: a rule with no program, or for a different program, can be on purpose. If such a rule is not necessary, turn it off yourself. This check runs each time on purpose |
| `product.listener.certificate` (**Listener certificate**) fails: "… is not from the current channel authority of this host" | The channel authority of this host was replaced. The certificate of the listener is from the earlier authority. After its build or update, a worker trusts only the current authority, so each job fails `AP-AG-005` | Let **Apply the changes** issue a new certificate for the listener. Host preparation then restarts the service **AppventiX AppEngine** when no job runs, and removes the earlier certificate and its key. If a job runs, restart the service afterwards and apply host preparation again |
| **Listener certificate** passes and shows "… certificate(s) have the issuer name of the channel authority…" | An earlier listener certificate stayed in the store when host preparation issued a new one. Host preparation cannot confirm that the certificate is its own, so it does not remove it. No job fails because of it | Make sure that the thumbprint is not `serverCertificateThumbprint` in `agent-channel.json`. Then remove the certificate and its key in an elevated PowerShell: `Remove-Item Cert:\LocalMachine\My\<thumbprint> -DeleteKey` |
| `product.service.certificates` (**Certificates of the service**) fails | The service runs as its own account. It reads only the certificate stores of the computer, not your own. A trusted authority of `agent-channel.json` is only in your store, so the service refuses each worker that it issued. Or a signing certificate in the Personal store of the computer has a root that only your store trusts. A job with it fails at the end with `0x800B010A` (`AP-SG-008`) | For an authority, let **Apply the changes** copy it to the computer's store, then restart the service. For a signing certificate, import the root that the check names into **Trusted Root Certification Authorities** of the computer. Or remove the certificate from the Personal store of the computer. Host preparation does not trust a root for you |
| `product.service.certificates` warns | A root or intermediate certificate of a signing certificate is in no store of this computer. When Windows signs, it can get a public root. If it cannot, the job fails with `0x800B010A` (`AP-SG-008`). Worker builds continue | Let the computer get the root from Windows Update. Or import the root and the intermediate certificates into the stores of the computer |
| **Working directory access** fails | Another account can change the folder, or an item has an owner that is not an administrator | Let **Apply the changes** fix it. See [Folder access](prepare-host.md#folder-access). Read the result: it names each item that a different account owns. Apply does not change that owner. Delete each such item yourself; if Windows refuses, run `takeown /a /f <item>` first. A link, or the folder above, needs action until you correct it by hand |
| **Data folder access** fails | Another account can change the folder | Let **Apply the changes** fix it |
| **Password folder** fails: "The password folder is not safe to use: …" | `secrets` in the data folder is a link, or an account that is not an administrator owns it or a file in it. Or a file in it is open to other accounts. Such an account could read the passwords of the workers | Let **Apply the changes** fix it. It removes a link at `secrets`, makes `Administrators` its owner and closes it again. It does not change the owner of a file. Delete each file that the result names. Then click **Rebuild from media…** for that worker. If you made the file yourself, run `icacls "<file>" /setowner *S-1-5-32-544` instead. See [Folder access](prepare-host.md#folder-access) |
| **Settings > Status** or `status` shows **Channel record** as Failed: "The host's channel record, agent-channel.json, is missing or names no listener certificate or authority. The workers stay registered." | `agent-channel.json` was lost or emptied. For example, a copy of the data folder to a new disk, a disk fault or a manual delete. AppEngine keeps each worker and writes the workers into the file again. The application log shows "agent-channel.json names none of the … registered worker(s)". The channel authority and the listener certificate are still in the certificate store of this host | Do not remove the workers. Click **Prepare this host…** on **Settings > Host preparation**. It writes the thumbprints into the file again. A worker that then shows **Update required** needs an **Update** |
| **Channel record** is Failed: "… is there, but AppEngine cannot read it. No worker was forgotten." | `agent-channel.json` does not parse, or has no list of workers | Do not remove the workers. Correct the file by hand, or put back your copy of it. Then click **Check this host** on **Settings > Host preparation** |
| "AppEngine already runs on this machine" | One instance for each host. A session of another administrator counts | Use the open instance |

## Staging media

| Symptom | Cause | What to do |
|---|---|---|
| **Scan and prepare…** is not available | `oscdimg` is not installed | Install the ADK Deployment Tools, then click **Look again** |
| "Another preparation or copy of Windows media runs now: …" | Only one preparation or copy runs at a time, in the application or in host preparation. The text names the program and the account | Wait until it is done, then try again |
| "Another program still has this ISO open." | The copy is not complete, or another program writes the file | Wait, then scan again |
| "… belongs to …, who is not an administrator of this host." | The file was moved here, or that person made it. AppEngine does not take it over | Remove the file. Then click **Add ISO files…** on **Settings > Media**, or on page 3 of host preparation. That copy belongs to the administrators |
| **Add ISO files…** shows "Another program still writes this file." | The download or the copy of the file is not complete | Wait until it is complete. Then add it again |
| **Add ISO files…** shows "There is not enough space…" | AppEngine asks for the space of all files first, and keeps 512 MB free | Make space on the drive of the working directory. Then add the files again |
| **Add ISO files…** shows "The file is not there any more." | The drive or the share of the file is gone | Connect the drive or the share. Then add the file again |
| **Add ISO files…** does not show a network drive | Windows connects a drive letter for one account. The account that runs host preparation can have other drives | Type the path of the share as the file name, for example `\\server\share` |
| "… is a link…" | AppEngine does not read or write through a link | Delete the link. Make an ordinary folder, or copy the ISO itself |
| **Working directory access** names a file or folder, for example an ISO in `_import`, and **Build** and **Workers** are grey | It was moved, and kept the permissions of its earlier folder | **Apply the changes** in host preparation (**Working directory access**). **Scan and prepare** on **Settings > Media** also repairs an ISO that it reads |
| "Do this step before you build a worker: …", and **Build image** waits | A next step remains: the MSIX Packaging Tool or a prepared Windows release is missing. Each such step stops every build, so AppEngine refuses before the build | Click **Open Settings > Media** and do the step. Then open **Build a worker** again |
| A release is not in the list | The list was read before you added the ISO | Click **Look again**. The ISOs must be directly in `_import\<release>` |
| "… could not be prepared" | The ISO is not Windows installation media and not Features on Demand media | Check the download |
| A release stays at "Installation media staged. Still needs the Features on Demand ISO…" | Only one of the two ISOs is in the drop folder | Add the other ISO, and scan again |

## Building a worker image

| Step | Symptom | Cause | What to do |
|---|---|---|---|
| Before | **Build image** is not available, with a message about the name | The name rules | Use the prefix, 15 characters at most, letters, digits and hyphens |
| 1 | "This host is prepared. Do the next steps before you build a worker." Nothing was built | The media or the packaging tool is not there yet | Do **NEXT STEPS** on **Settings > Host preparation** |
| 1 | "This host is not ready to build" | A host check fails | **Prepare this host…** on **Settings > Host preparation** |
| 3 | `AP-HV-008`, "A virtual machine named … already exists" | A failed build left the machine | Remove it in **Incomplete machines…** on the **Workers** screen, or use a different name |
| 5 | `AP-IM-014` after 60 minutes | Windows Setup waits on a dialog. Often the edition is not on the media | Open the console of the worker in Hyper-V Manager, and read it |
| 6 | `AP-IM-010`, "The capture driver did not install" | The Features on Demand media is from a different release | Put the correct ISO in the drop folder, and scan again |
| 6 | `AP-IM-009`, or "The packaging tool does not start" at step 12 | The licence file of the packaging tool is missing | Put the licence `.xml` beside the bundle in `Distro\Tools\MsixPackagingTool`, then build again |
| 7 | `AP-AG-003` | Host preparation did not make the certificate authority | Run host preparation, start the application again, and build again |
| 7 | "This host issues certificates from channel authority …, but agent-channel.json lists … first" (`AP-AG-003`) | The first thumbprint in `trustedAuthorityThumbprints` is not the newest channel authority of this host. After the update, the worker would show **Update required** again. AppEngine stops before it changes the worker | Run host preparation and apply the changes. It puts the authority of this host first. Then update the worker again |
| 8 | `AP-IM-022` | A prerequisite failed | Check its arguments, success codes and detection rule on the **Prerequisites** screen |
| 9 | `AP-IM-015`, "Tamper Protection is on" | Defender Tamper Protection is on in the worker | Use **Rebuild from media…** |
| 10 | `AP-IM-021` | Windows did not activate through the KMS server. The message gives the answer. "The KMS relay does not connect to …": the server is this host, a loopback or link-local address, or on the internal switch | Correct the KMS server: give the name or the address of the KMS server itself. Or apply the **KMS relay reachable** firewall rule. Then **Update** |
| 11 | `AP-IM-017` | Calibration recorded nothing, or recorded noise that it cannot exclude | Read the step 6 result in the preparation log. Run **Update** again |
| Any | An update or a build stops with "You are not currently connected to any servers" | The message comes from VMware PowerCLI, not from the worker. See `hyperv.powercli` in [Installation and host preparation](#installation-and-host-preparation) | Qualify your own calls as `Hyper-V\<cmdlet>`, then start the update again |

A build that fails or stops keeps its machine. Click **Incomplete machines…** on the **Workers** screen, and remove it there.

## Running a job

| Symptom | Cause | What to do |
|---|---|---|
| "The AppEngine service does not answer." | The service is stopped, or it stopped when it started | In **Services**, start **AppventiX AppEngine**. If it stops again, read `<workingDir>\Logs\service-<date>.log`. If that file has no new line, read `%ProgramData%\AppventiX\AppEngine\logs\service-<date>.log`. The service writes there when it cannot use the working directory |
| In the Windows System log, event 7024 shows that the service stopped with a service-specific error, for example "Incorrect function" | The service stopped when it started, and gave Windows its exit code. Windows prints its own text for that number. That text is not the cause. Exit code 1: the service could not read or prepare its folders, or an error stopped the start. Exit code 2: the local group **AppventiX AppEngine Operators** does not exist. Exit code 3: the service refused the database. `sc start` shows no error for such a start. `Start-Service` and **Services** show it | Read the cause in the service log, as the row above shows. For exit code 2, repair the installation |
| "The AppEngine service cannot run jobs: the working directory … is not safe to use." | When the service starts, it examines the working directory and the folders above it. It also examines `Logs`, `_import`, `Distro` and `Packages`, where it writes at start, and `Tools` while the tools of an earlier version are there. An account that is not an administrator owns one of them or can change it, or one of them contains a link. The message shows each problem. The service wrote nothing in the working directory. It refuses each job, and MCP clients get no worker tools. Its log is in `%ProgramData%\AppventiX\AppEngine\logs` | Run host preparation and apply **Working directory access**. Delete each item that it names. Then restart the service |
| "AppEngine cannot build workers or start jobs: the working directory … is not safe to use." | The window shows this message when it starts. It examines the same folders as the service, and the message shows each problem. The window wrote nothing in the working directory. Its log is in `%ProgramData%\AppventiX\AppEngine\logs`. **Settings > Host preparation** names the problem under **Working directory access**, and **Build**, **Workers** and **Prerequisites** are locked. The window does not remove old job folders. Some actions write in the working directory. They show this message and do nothing. On **Settings**, these are getting the packaging tools, PSF and the client tools. On **Jobs**, they are **Export again**, re-sign, **Sign for release…**, **Re-sign a package…** and **Free up space…** | On **Settings > Host preparation**, click **Prepare this host…** and apply **Working directory access**. Delete each item that it names. Restart the service. Then close the window and start it again |
| "This command uses the working directory, so it did not start." | The command line examines the same folders as the service when it starts. The message shows each problem. The command line wrote nothing in the working directory. Its log is in `%ProgramData%\AppventiX\AppEngine\logs`. The exit code is 3. `certificates`, `machines`, `exclusions`, `recipe` and `improvement` use only the data folder, and they still run | Run host preparation and apply **Working directory access**. Delete each item that it names. Then restart the service |
| A certificate is not in the list of the Build screen | It is in your own store, not in the computer store | **Move to this computer** on **Settings > Signing** |
| "No image can build for …" | No image serves the target. "Windows 11 only" is the default target, also on the command line and in MCP | Build an image for the target, or select a different target. On a host with only a Windows 10 image, select "Windows 10 and 11" (`--target Windows10And11`) |
| "AP-IM-024: the job was not started. … has no Finish packaging shortcut." | The job is interactive, and the image does not have the shortcut | Click **Update** for the worker on the **Workers** screen, or select **Silent** |
| "AP-IM-030: the job was not started. The agent of … is version …" and "Update this worker to use: …" | The job uses a feature that needs a newer agent, for example the built-in engine. The agent in the image of each worker for the target is older | Click **Update** for the worker on the **Workers** screen, or change the job so that it does not use the feature. See [When an image is behind](maintain-images.md#when-an-image-is-behind) |
| "AP-IM-023: the job was not started. … must be updated." | Each image for the target shows **Update required** | Do what each reason tells you on the **Workers** screen. See [When an image is behind](maintain-images.md#when-an-image-is-behind) |
| A job warns "… could not be reverted: … It is held, so no job or update gets it." | The revert at the end of the job did not work. The worker still has what the installer did. An **Update** would seal that into the baseline, so AppEngine holds the worker. Jobs and updates refuse it with "… is kept for diagnosis of …" | Click **Revert** on **Workers**. After the next start of the application, **Revert worker** on the **Jobs** screen also shows it. If the revert fails again, use **Rebuild from media…**. See [When the revert at the end of a job fails](jobs.md#when-the-revert-at-the-end-of-a-job-fails) |
| "No worker that can build this job is free." | A job runs on the worker, or the worker is held | Wait. For a hold: **Revert worker…** on **Jobs**, or **Revert** on **Workers** |
| The job fails after three minutes and captured nothing | The agent never connected. Usually the firewall | Run host preparation |
| `AP-IN-017` | Nobody clicked **Finish packaging** before the time of the interactive job ended | Start the job again, or set a longer time in **Advanced** |
| `AP-IN-008` or `AP-IN-010` | The installer waits on a dialog. The silent arguments are not correct | Look at the picture of the worker's screen in the job folder: see [A picture of the worker's screen](jobs.md#a-picture-of-the-workers-screen). Check the arguments. Read the conversion log in `Collected files` |
| `AP-IN-012` | The installer exit code is not in the accepted list | Check the silent arguments. The detail explains common Windows Installer codes |
| `AP-IN-009` | Something restarted the worker during the capture | Use a switch that stops the restart. For an MSI, keep `REBOOT=ReallySuppress`. For an installer that must restart, use an interactive job on the built-in engine |
| `AP-IN-013` | The installer left work that only a restart can do | Find what the installer replaces at the next start. For files, the built-in engine restarts the worker in a silent install, and continues. In an interactive install, click **Restart first** |
| "… are in …\Distro\Tools\WindowsSdk, but they are not one of the Windows SDK build tools' files" | A file in the folder of the Windows SDK tools is not one of the build tools. A tool can load a DLL from its own folder, so it does not run. Only the note `.what-goes-here.txt` and the folders `x64`, `x86` and `arm64` are permitted. `adksetup.exe` goes in `Distro\Tools\ADK` | Find out who put the file there, and delete it. Then start the job again. Do not keep other files in this folder |
| "adksetup.exe was not run. These are not files of the ADK: …" | The folder `Distro\Tools\ADK` has a file beside `adksetup.exe`. `adksetup.exe` runs as an administrator, and it can load a DLL from its own folder | Find out who put the file there, and delete it. Then apply again |
| "… not files of this tool …" on a row of PSF or on AppGo, or in `AP-PK-011` or `AP-PK-031` | The folder of that tool, `Distro\Tools\PSF\Microsoft`, `Distro\Tools\PSF\TimMangan` or `Distro\Tools\AppGo`, has a file that is not of the tool. Or `Distro\Tools\PSF` has something at its top other than the two folders | Find out who put the file there, and delete it. Then start the job again |
| "The installer finished. Then MakeAppx refused the package that the packaging tool made: …" | The install worked. Then MakeAppx refused what the packaging tool captured. The installer is not the cause | Send the support information of the job with the error after the colon |
| `AP-SG-010` | Another account can change the tools or the packages | Run host preparation, and apply **Working directory access** |
| `AP-SG-008`, "no timestamp server gave a timestamp" | The host got no timestamp from the servers in its list. The message names each server and the reason. The package is not signed | Make sure that the firewall or the proxy lets the host connect to one of the servers. Or add a server that the host can reach: see [Timestamp servers](signing.md#timestamp-servers). Then click **Retry signing** on the **Jobs** screen |
| `AP-SG-008` | Signing failed. For example, a token waited for a PIN | **Retry signing** on the **Jobs** screen |
| `AP-SG-008` with `0x800700C1`, and the message names files of the package | Each named file is a packed program, for example packed with NeoLite. Windows starts it, but SignTool does not sign a package with it | Ask the vendor for a version that is not packed. Or remove the file from the package, if the application does not need it |
| `AP-PK-010`, **Built, not exported** | The copy to an export location failed. Usually permissions of the computer account | See [Export packages](export.md#permissions), then **Export again** |
| `AP-PK-010` with "is not the package this job built" | Another job with the same name and version replaced the file in the output folder | Build the job again |
| `AP-VF-001` with "The shortcut variable 'Desktop' is not supported" (`0x80073CF6`) | The worker is Windows 11 22H2 or Windows Server 2025. Both refuse a package with a desktop shortcut. Windows 11 24H2 and later, and Windows 10 22H2, install the same package | For Windows 11 22H2, build the job for **Windows 11 only** on a 24H2 or later worker. For Windows Server, or when 22H2 must run the package, leave out the desktop shortcut. Use a switch or MSI property of the installer |
| The job is Done with the warning "To install the package on Windows 11 22H2, leave out its desktop shortcut…" | The package has a desktop shortcut, and the target is **Windows 10 and 11** or **Windows 11 only**. Both include Windows 11 22H2, which refuses such a package (`0x80073CF6`). Windows 10 and Windows 11 24H2 and later install it. Windows Server 2025 also refuses it, for example on a session host. The smoke test does not show this on a worker of another version. Both engines make the shortcut when the installer puts one on the desktop. The warning names it | When no computer runs Windows 11 22H2, nothing. Otherwise, leave out the desktop shortcut with a switch or MSI property of the installer, and build the job again. A package from such a job installs on 22H2 |
| `AP-VF-002` or `AP-VF-003` | The application did not start, or closed at once | First, find the application that the start test started. The failure names it, and the job log has a line "The start test starts …" with the rule that selected it. A tray agent or a helper can close at once, for example the `pageant.exe` of PuTTY. Then give the main program in **Program to start** on the **Build** screen, with `--application`, or in the `application` field of the recipe, and build again. The start test does not try another application. See [Which program the start test starts](convert.md#which-program-the-start-test-starts). If the correct application was started: often an application that writes to its own folder. Try the Package Support Framework. "The activation of … did not return in 90 s" means that Windows did not start the application. `windows.json` in `guest-evidence` in the job folder shows a dialog with its text, and `events.json` shows the activation errors. "Activation of … failed: 0x…" means that Windows refused to start the application and gave this code |
| `AP-PK-044` | The only program in the package is an installer, so the package does not contain the application. The installer installs only another installer | The message shows how AppEngine knows it, and which installer to use. Use the installer for one user: in **From WinGet…**, the row with the scope user. For an item of the Scheduler, remove the item and add the package again with that installer |
| The last check of a Scheduler item says "failed with AP-…" and "does not try this version again" | The job of that version failed, so the Scheduler does not build the version again by itself | Click **Open job**, and solve the problem that the job shows. Then click **Build again** |
| "The started application did not load PSF. Try a package without PSF: it can work better." | The job built the package, but the start test did not find the PSF fixup in the started application | Click **Retry without PSF** on the **Jobs** screen, or run `retry-without-psf <job-id>`. See [Retry without PSF](jobs.md#retry-without-psf) |
| A waiting job shows "Waiting: … PSF … (`AP-PK-011`)", or the items of the Scheduler show the same | The PSF of the job is not on this host, or its files cannot be used. This is a fault of the host: the job waits in the queue, and the Scheduler checks no item | On **Settings > Media**, click **Download** on the row of that PSF. With no internet, click **Copy link**, download the files on another computer, and click **Add file…**. The waiting jobs start within 30 seconds. Or cancel a waiting job, and turn PSF off for it. See [A job waits for the host](convert.md#a-job-waits-for-the-host) |
| `AP-PK-015` with "The Windows event log gives this reason: …" | The built-in engine wrote the package folder, and MakeAppx refused it. MakeAppx writes its reason to the Windows event log only. The job now reads that reason and puts it in the detail | Send the support information of the job with the reason |
| `AP-PK-014` | The installer registered an MSIX package of its own in the worker. A package cannot contain another package, so the built-in engine left it out | Test the package. If a part of the application is missing, install the MSIX package of the vendor beside it. See [An installer that brings its own MSIX package](convert.md#an-installer-that-brings-its-own-msix-package) |
| `AP-PK-041` | The installer registered a full MSIX package of the same product. The vendor already supplies the application as MSIX | Use the MSIX package of the vendor. Or build from an installer that has no MSIX package. A sparse package with the name of your package is not a refusal: the job renames your package to `<name>.Packaged` and warns |
| "The smoke test did not find the PSF fixup …" | The application started, but the fixup of the Package Support Framework did not load in it. The package was built | Test the package on a target computer before you use it. Without the fixup, the application cannot write in its own folder |
| `AP-AG-008` | The worker refused the password that this host keeps for it | Use **Rebuild from media…** |
| "The agent could not read these details from the output of the packaging tool before its time limit: …" | The worker was too slow to search the output of the packaging tool. The job continues without these details. If one is the exit code of the installer, and the install wrapper did not report it either, the job refuses the package | Read the conversion log in `Collected files`. If the job failed, run it again when the host is less busy |
| "Waiting for memory: Hyper-V did not start …", and the job stays Running | The host does not have the memory for the worker (`0x800705AA`). Usually, other workers of the same batch run. The job keeps its worker and tries again every 30 seconds, for at most 60 minutes. This time does not count against the time limit of the job | Nothing: the job starts when another job ends. **Cancel** stops the wait. After 60 minutes, the job fails with `AP-HV-013` |
| "Attempt 1 of 2 hit a transient infrastructure failure…" | One automatic retry after a lost connection | Nothing, unless the second attempt also fails |

## Common error codes

This is the short list. [Error codes](error-codes.md) has every code, with its cause and what to do.

| Code | Meaning |
|---|---|
| `AP-HV-007` | The worker runs a job, or is held |
| `AP-HV-008` | The worker could not be created |
| `AP-HV-013` | The host does not have the memory to start the worker. A job waited 60 minutes; a worker build or Update stops at once. Let other jobs finish, or turn off other virtual machines |
| `AP-NW-005` | The connection to the agent was lost. Retried once |
| `AP-NW-006` | The DNS sinkhole does not work. Run host preparation |
| `AP-NW-007` | The job uploaded more than the host accepts |
| `AP-NW-008` | The job names internet hosts, and the host proxy is off or could not listen. Turn it on under **Settings > Workers > Worker internet**, and run host preparation. See [Internet for a worker](worker-internet.md) |
| `AP-NW-009` | The worker has no address of its own. Update its image on the **Workers** screen |
| `AP-IM-031` | An internet host of the job or its recipe is not valid. Write a host name, `*.domain` or `lan:name` |
| `AP-PK-020` | The package contains the proxy settings of the worker. Exclude the key that the installer wrote |
| `AP-PK-007` | The package has an entry that an exclusion should have removed. The message gives the number of entries, and names up to five. Before it packs, the built-in engine removes the state of Windows Installer (`C:\Config.Msi`, `C:\Windows\Installer` and the temporary folders), and writes a line about it in the job log. Other entries still stop the job. Add an exclusion for them |
| `AP-PK-021` | The application is a framework-dependent Windows App SDK build, and a program of the package meets the bootstrapper: it is in the folder of a program that the package starts, or a program imports it. In a package, the bootstrapper stops the application before it starts. When the bootstrapper is only in a folder that no program of the package meets, the job continues with a warning that names the folder. Get a self-contained build from the vendor, or use the MSIX package of the vendor. See [The Windows App SDK](prerequisites.md#the-windows-app-sdk) |
| `AP-AG-005` | The agent stopped in the worker. Retried once |
| `AP-IM-009` | The licence of the packaging tool is not in the image |
| `AP-IM-010` | The capture driver is not in the image |
| `AP-IM-014` | Windows did not complete its installation |
| `AP-IN-009` | The worker restarted during the capture. A retry gives the same result |
| `AP-IN-012` | The installer did not report success |
| `AP-IN-013` | The installer left work that only a restart can do |
| `AP-AN-011` | The installer declares a Windows service. Only a note |
| `AP-AN-012` | The file cannot be read as an installer. Often an incomplete download |
| `AP-AN-013` | The installer installs a driver. The job is refused |
| `AP-AN-015` | No shortcut of the MSI starts a program. The message shows the programs that the MSI installs: the first ten, and the number of the rest. Select the program to start, or **No application**. When a custom action of the MSI runs one of its programs, it is only a note. See [The program to start](convert.md#the-program-to-start) |
| `AP-LC-010` | The edition allows no more applications. Build a new version of a counted application, or ask for a larger edition or an application pack. See [Editions](editions.md) |
| `AP-LC-011` | The edition does not include the command, the MCP tool or the batch. The message shows the editions that have it |
| `AP-LC-019` | The Free edition has no Scheduler. Install a valid licence for Basic or Pro, then switch on the items that you need. See [The Scheduler in Free](scheduler.md#the-scheduler-in-free) |
| `AP-LC-016` | Free, and a licence in its 30 days after its end, use one worker. Start maintenance on the other worker, or remove a worker that you do not use |
| `AP-PK-005` | The package has nothing to start. The installer made no Start menu shortcut. Give the program to start, or select **No application**. When the capture has programs, click **Select the program…** on the Jobs screen |
| `AP-PK-019` | The capture of the earlier job is gone or changed. Build the application again from its installer |
| `AP-SG-008` | The package could not be signed. Use **Retry signing** |
| `AP-SG-011` | The package changed after the job built it. Build the job again |
| `AP-SG-014` | An AI agent's job signed with a test certificate. AppEngine does not export it. Use **Sign for release…** on the **Jobs** screen |
| `AP-VF-004` | The certificate is not trusted on the target. The package is correct |

On MCP, the tool `explain_code` gives the cause and remedy of each code. It is in Pro.

## The support information

**Settings > Diagnostics > Collect support information** writes one redacted zip file. See [Settings](settings.md#diagnostics). Read it, then send it with a problem report. It has the log of the installer and of the packaging tool of each job that you tick. Other files that a job collected for you do not go in: add them yourself when necessary.

AppEngine writes one file at a time. The folder keeps the newest five files and removes older ones. A log larger than 8 MB goes in with its last 8 MB only, and the file tells you.

The file has the newest three pictures of the worker's screen of each job. A picture is not redacted: look at it before you send the file. When the start test of a job fails, the file also has what the worker showed: its logs, events, processes and open windows, in `guest-evidence` for that job. It also has the exit code of the process that the test started, and the PSF DLLs that each process loaded. When a file is missing, the job log tells why. An agent older than 1.0.1 does not write `start-test.json`: **Update** the worker. The manifest names the jobs that have it. It also has `settings.json` and `media.json`: the settings of this host and the state of each tool. It has the state of Windows, Hyper-V, the Scheduler, the queue, the agents and the certificates, and the licence ID and installation ID. Section [Diagnostics](settings.md#diagnostics) gives the list and what redaction replaces.

Each job log has a line "Host load" at the start of the job, and after a failure or a timeout. It gives the processor use, the free memory, the free disk on the working directory and the workers in use. It names the five processes that use the most processor and the most memory, by name only. It also says if the host itself is a virtual machine.

## Report a problem

When a job fails and you think AppEngine is wrong, report it as a public issue on GitHub. AppEngine drafts the issue for you from the failed job. It never posts the issue and never attaches a file.

=== "GUI"

    1. On the **Jobs** screen, select the failed job.
    2. Click **Report a problem** in the toolbar, or right-click the job and click **Report a problem**. The action is only there for a failed job.
    3. Read the draft. It has the application name and version, the installer type, the AppEngine version, the conversion engine and the PSF choice. It also has the `AP-` code, the job ID, the failure text, the Windows versions of the host and the worker, and the recipe.
    4. Click **Open in GitHub**. Your browser opens the form "An application does not package or start", with the draft in it. **Close** opens nothing.
    5. Add what you expected, and where the installer comes from if the form asks. Tick the box about private files, then submit the form.

=== "CLI"

    `AppEngine.Cli.exe report-problem <job-id>` prints the draft and the link to the form. It opens nothing and sends nothing. Open the link in a browser, check the form and submit it. With `--json`, the fields, the link and whether text was cut are in JSON. A job that did not fail is refused with exit code 1.

Every value goes through the same redaction as the support information. A long failure text is cut so that the link stays at about 8 KB. A long recipe is left out: paste it in the form yourself. An AI agent gets the same draft with the MCP tool `draft_issue`, and must show it to you. Every edition can report a problem.

The issue is public. Send a support bundle, a licence file or an installer only by e-mail to **support@appventix.com**, with the issue number.

A job that failed with an `AP-LC` code (a licence problem) gets no draft. Licence details stay private: e-mail **support@appventix.com** instead.

## Product updates

The card **Update check** on **Settings > Product updates** shows what the last check of the host service found. **Settings > Status**, `status` and `service_status` show the same line. See [Product updates](settings.md#product-updates).

| The card shows | What to do |
|---|---|
| "The host service has not checked yet." | Nothing is wrong after an installation or an upgrade. If it stays, make sure that the host service runs (**Settings > Status**) |
| "The host service could not get the update information." | Make sure that the host can open HTTPS addresses on the internet. The host service asks as its own account: if this host needs a proxy, set the upstream proxy on **Settings > Worker internet**. The check tries again in one hour |
| "It is of a newer kind than this version can read." | Nothing is wrong. Look on the AppventiX site for a newer version |
| "This version, …, is a pre-release." | Nothing is wrong. The card shows "the newest" when the version becomes the release |
| "This version, …, is not published." | The host has a version above the newest release. AppventiX can have withdrawn a pre-release. Ask AppventiX support |
| "There is no published version now." | Nothing is wrong. AppventiX withdrew the only version that was published |
| "The host service did not use the update information." | Send the line to AppventiX support. The file was not signed by AppventiX, was older than a file that the host used before, or had an incorrect field |
