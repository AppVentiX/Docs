# AI agents (MCP)

MCP clients, such as Claude Desktop and Google Antigravity, can use AppEngine on the host. An agent can read the state of the host, check and start jobs, and build workers.

## How it works

The service **AppventiX AppEngine** starts with Windows. It runs as `NT SERVICE\AppEngineService`, which the installer puts in the local Administrators group. So the service can use Hyper-V when nobody is signed in.

An MCP client does not connect to the service directly. It starts the relay, `AppEngine.Mcp.exe`, in the installation folder. The relay connects to the service on this computer only. The relay does not need administrator rights.

## Before you start

- **The edition decides which tools run.** Every edition, Free included, has the Diagnostics tools, which collect for support: `service_status`, `product_status`, `list_jobs`, `job_status`, `collect_support_bundle` and `draft_issue`. Basic has the same tools as Free. Pro has **MCP Automation**: every tool, also `job_log` and `explain_code`. A client sees every tool in every edition. In Free and Basic, a tool outside Diagnostics is refused at the call with `AP-LC-011`, and the message shows the editions that have it. The service checks the licence at each tool call. A job that a client starts counts toward the applications of the edition, as every job does. See [Editions](editions.md).
- **Your account in the local group `AppventiX AppEngine Operators`.** The installer creates the group. It adds only the members that you ask for. Only its members can use the service. Membership of Administrators alone is not sufficient.
- **The account of the service in Hyper-V Administrators,** for `worker_build`. Host preparation adds it: apply **Host service in Hyper-V Administrators**. The service uses the group after it starts again.

## Set it up

1. In the application, go to **Settings > AI agents (MCP)**. Look at **Members of AppventiX AppEngine Operators**. If your account is there, go to step 3. If not, type it in **Name or SID** and click **Add**.
2. Sign out of Windows, then sign in again. Windows reads group membership at sign-in. On Remote Desktop, use **Start** > your account > **Sign out**. A disconnected session keeps the old groups.
3. Go to **Settings > AI agents (MCP)** again. **Connect an AI agent** shows the path of the relay, and checks your account and the licence.
4. Click **Copy client setting**. This copies the `mcpServers` entry, with the path of the relay.
5. Paste the entry into the configuration file of your MCP client. The relay takes no arguments.

**Copy client setting** puts the full entry on the clipboard, with the relay path of this host. In a new file, the entry is the full content. If the file already has other servers, add only the `"appengine"` entry inside its `"mcpServers"`.

To remove a member, click **Remove** beside it, then click **OK**. An open session keeps its access until it signs out. An AI agent cannot change the members. If the card shows that the group does not exist, repair the installation. An unattended installation can add members too: see [Install](install.md#run-the-installer).

### Claude Desktop

The file is `%APPDATA%\Claude\claude_desktop_config.json`. To open it, click **Settings** > **Developer** > **Edit Config** in Claude Desktop. Claude Desktop makes the file if it is not there.

Add the entry, then quit Claude Desktop and start it again:

```json
{
  "mcpServers": {
    "appengine": {
      "command": "C:\\Program Files\\AppventiX\\AppEngine\\AppEngine.Mcp.exe"
    }
  }
}
```

### Google Antigravity

1. Install Antigravity from Google, and sign in with your Google account.
2. Open the file `%USERPROFILE%\.gemini\config\mcp_config.json`. In the agent panel, click **…** > **MCP Servers** > **Manage MCP Servers** > **View raw config**. Or open the file directly.
3. If the file is not there, make it, with the `mcpServers` entry as its full content.
4. Add the entry, then save the file.

Antigravity asks you before it uses a tool of a new server. Do not add a permission rule that allows each tool of this server. With it, Antigravity uses each tool without a question, also the tools that build packages.

The AI key is for your MCP client. AppEngine does not keep or read AI keys.

## What an agent may do

Go to **Settings > AI agents (MCP)**, under **What an agent may do**. The service reads these settings at each tool call. It reads them again just before it signs or starts the job. If they changed during the call, for example to **Off** while your client asks you, the tool stops. Nothing is signed and no job starts.

An agent's job can wait in the queue for a free worker. The service reads the setting again when the job starts. The setting can now be **Off**, or the job's certificate is no longer selected for agents. Then the job signs with the test certificate, and AppEngine does not export the package (`AP-SG-014`). If the service cannot make the test certificate, the job does not start (`AP-IM-035`). With **Ask**, the service does not ask again: you agreed when the job joined the queue.

| Signing setting | What happens |
|---|---|
| **Off** | The default. The job signs with a test certificate, not with your certificate. AppEngine does not export the package (`AP-SG-014`). See [The test certificate](#the-test-certificate) |
| **Ask each time** | Your MCP client asks you before each signature. If you do not agree, or the client cannot ask, the tool stops with `AP-SG-013` |
| **Allowed, with a warning** | The job signs. The answer of the tool gives the publisher of the package |

1. Under **Certificates that agents can use**, tick the certificates. An agent can use only those, with each setting.
2. Tick **Agents can remove workers and forget images** only if you want that. It is off by default. While it is off, `worker_remove` and `image_forget` stop with `AP-HV-012`.
3. Tick **Agents can give a job internet hosts** only if you want that. It is off by default. While it is off, `convert` and `check_job` refuse `internetHosts`, and a recipe that contains internet hosts. See [Internet for a worker](worker-internet.md).
4. Click **Save**.

### The test certificate

With **Off**, the agent names one of the certificates that you ticked. The service makes a self-signed test certificate with the same subject. So the package has your publisher, and Windows sees the same application. The key of the test certificate cannot be exported. It stays in the certificate store of the computer. Later jobs for the same subject use the same test certificate.

The job runs its smoke test with the test certificate, as each job does. Then:

- The package stays in the output folder. AppEngine does not export it. The job shows **Built, not exported** with `AP-SG-014`.
- To sign the package with your certificate, use **Sign for release…** on the **Jobs** screen. See [Sign a package for release](jobs.md#sign-a-package-for-release).
- An agent cannot sign for release. `retry_signing` signs a test-signed job again with its test certificate.

## The tools

These tools read and change nothing:

| Tool | What it gives |
|---|---|
| `product_status` | Gives the AppEngine version on this host and the licence state. It also shows if the licence allows MCP. It gives the improvement data level, and "Set by your organisation" when a policy limits it. An agent cannot change the level |
| `service_status` | Gives the status of the service and the host, as **Settings > Status** shows it, with the packaging tools and their versions. Each line is OK, Warning or Failed. It has no free text from the service and no paths. It cannot start the service |
| `list_machines` | The workers for a target, free, busy or in maintenance, and the recommended one. A person starts and ends the maintenance mode of a worker; no tool does. A second line for each worker gives the Windows build and the newest installed Windows update. A further line gives the memory, the processors and the disk of the worker. A worker that was built before AppEngine 1.1 has no such line until you rebuild it, or update it. A further line shows "End of support" with a date when Microsoft stopped the updates of that release. It is information only. The recommendation is for a silent job with the built-in engine. An MCP job is silent, and it uses that engine unless it or its recipe names another |
| `list_certificates` | The certificates and Azure profiles that can sign, with their IDs |
| `list_jobs` | The newest jobs, at most 100, with their state |
| `job_status` | The state of one job, its package, its error code, and what it did about the automatic updates of the application. A waiting job that names no engine shows the default engine of Settings |
| `job_log` | The end of the log of one job, at most 32,768 characters |
| `capture_programs` | The programs in the kept capture of a job that failed with `AP-PK-005`, by their whole paths in the package, 50 at most. AppEngine reads the names on the host, from the package |
| `engine_evidence` | What the built-in engine kept for one job: the number of files and registry values, and what the noise rules removed by rule. Also what the package writer left out and why, and the step that failed |
| `list_exclusions` | The exclusion list of this host: the built-in rules with their IDs and states, the rules of this host, and for each image how many entries it calibrated for each engine. MCP cannot change the list. See [Exclusions](settings.md#exclusions) |
| `list_repair_rules` | The installer repair rules of this host: the built-in rules with their IDs and states, then the rules of this host. For each rule, the MSI table, the reason and the keys. MCP cannot change the rules |
| `explain_code` | The title, cause and remedy of an `AP-` error code |
| `inspect_installer` | What the Build screen fills in for an installer. For an MSI, also its shortcuts and its programs, as `application` takes them. Also each installer repair rule that matches and the rows that it removes. See [Installer repair rules](settings.md#installer-repair-rules) |
| `check_job` | What stops a job, or what it builds. It does not start the job. It asks the questions of `check` on the command line: the signing tools (`AP-SG-010`), and the images (`AP-IM-023`, `AP-IM-026`, `AP-IM-030`). It does not ask for a free worker |
| `list_recipes` | The recipes of this host: name, version, SHA-256 and application. Then the built-in recipes, and whether jobs use them. See [Recipes](recipes.md) |
| `kept_recipes` | Lists the recipes that this host kept from jobs that succeeded, by application, variant and revision, with the builds of each. With `id`, gives the recipe file of that revision between the markers. With `application`, lists only the applications whose name contains that text. It shows a revision only when one of your own jobs built it, and it lists only your own builds. Other builds, and revisions that only others built, are not shown. Secret values are hidden. It changes nothing. See [Recipes](recipes.md#the-recipes-of-earlier-jobs-built-before) |
| `validate_recipe` | Checks the text of a recipe file, and does not add it to the host. Only a person adds a recipe |
| `recipe_schema` | The JSON Schema of the recipe format, for an AI agent that writes a recipe: format version 2 (`.apprecipe`), or 1 with `formatVersion` 1. `validate_recipe` is the check that counts |
| `export_recipe` | The settings of a finished job that an AI agent queued, as the text of a recipe file of format version 2, between markers. It writes no file and adds nothing to the host. A person saves the text and adds it |
| `preview_recipe` | Runs a recipe on the capture of a finished job of the built-in engine, with no worker and no package. Gives what each rule matches and what the recipe drops or changes. See [Recipes](recipes.md) |

These tools start or change work:

| Tool | What it does |
|---|---|
| `convert` | Adds a job to the queue of the service and gives its ID at once. See [The convert tool](#the-convert-tool) |
| `convert_capture` | Starts a job from the kept capture of a job that failed with `AP-PK-005`, with `application`: the whole path of a program from `capture_programs`. Or with `noApplication`. The job does not run the installer; it installs the prerequisites of the earlier job. It signs with the certificate of the earlier job, which must be one that agents may use, as for `convert` |
| `convert_batch` | Adds several installers to the queue as one batch, all signed with one certificate (`certificate`). Each item has the installer and the options of `convert` (also `output` and `diskFormat`), and its own `priority`. The refusals are those of `convert`, and the answer shows the item. An AppGo item is not signed, so a batch of only AppGo items asks no question about signing. With **Ask**, one question shows the certificate and each package, with its installer file and SHA-256 hash. All items join, or none. Gives the batch ID and the job IDs. At most 50 items. At most 100 jobs of agents can wait; see [The queue and batches](command-line.md#the-queue-and-batches) for all limits |
| `list_scheduled_items` | Lists the WinGet packages that the Scheduler watches, with the item ID and the version built last. It also shows how the last check ended, and a version that is held. In `state`, `jobId` is the job that the last check tells about, for `job_status` and `job_log`. `failedVersion` and `failedCode` give the version that is not tried again and its error code. See [Scheduler](scheduler.md) |
| `schedule_package` | Adds a WinGet package to the Scheduler. See [The schedule_package tool](#the-schedule_package-tool) |
| `change_scheduled_item` | Changes the interval, the times of day, the recipe, the certificate, the output (`output`), the disk format (`diskFormat`), or whether the item is checked. A new recipe, certificate or output goes into the form of the item. A new recipe does not fill the form again. The next job of the item uses the change, also for a new version. To change another value of the form, add the item again. Only an item that an AI agent added or changed last can change. A change to an item that a person added or changed last is refused, in every mode, and nothing is asked. The person can change it on the **Scheduler** screen or with `schedule change`. A call that changes no value asks nothing |
| `remove_scheduled_item` | Removes an item from the Scheduler. Its jobs stay. The removal of an item that a person added or changed last asks the person first, in every mode |
| `decide_scheduled_version` | Accepts or rejects a version that the Scheduler holds. A rejection for an item that a person added or changed last asks the person first, in every mode. An acceptance asks nothing, and the job is a job of an agent. The next version is still compared with the signer and the publisher from before. With **Ask**, an agent's acceptance starts no job: the version stays held with its cause until a person accepts it |
| `check_scheduled_items` | Asks the Scheduler to check one item, or every item, in the next minute |
| `set_job_priority` | Changes the priority of a job that waits for a worker: `Low`, `Normal` or `High`. An agent can change only the jobs that agents added, not a job from the window or the command line. A running job keeps its priority |
| `cancel_job` | Stops a running job, also a job that a person started. The service puts the worker back. A job that waits in the queue ends without a worker |
| `retry_signing` | Signs the package of a job again, when its signing failed. A job that made an AppGo package is refused: an AppGo package is not signed, and there is nothing to sign again |
| `resign_package` | Signs an `.msix` or `.appx` file with a certificate selected for agents, as **Re-sign a package…** does. Refused while agent signing is **Off** (`AP-SG-012`). With **Ask**, your client asks you first. The question shows the certificate, the package's capabilities and extensions, who signed it before, and its SHA-256 |
| `export_job` | Copies the package of a job that built to its export locations again |
| `test_package` | Installs an `.msix` or `.appx` file on a clean worker of each target, then starts it and removes it, as **Test a package…** does. Nothing is built or signed, so the setting for agents and signing does not apply. `targets` takes `windows10`, `windows11` or `server`; without it, each target with a worker. One job per target joins the queue as one batch. A target that the package cannot run on gets no job and is named. See [Test a package](jobs.md#test-a-package) |
| `collect_support_bundle` | Writes the support information, as **Settings > Diagnostics** does. Give the IDs of at most 10 jobs, or none for the newest failed job. For each job, the file also has the log of the installer and of the packaging tool. It has the log of the newest failed worker build, and the host preparation reports. When host preparation could not turn on a Windows feature, it has `dism.log` and the end of `CBS.log`. One call gets all of it. The answer gives the path, the files, what is left out and what redaction replaced. The agent tells you what is in the file before anything is sent. AppEngine does not send it. Only an administrator of the host can open the data folder. The service writes one file at a time, also when the application writes one. A second call during a collection is refused. Try it again when the first ends |
| `draft_issue` | Drafts a public GitHub issue for a failed job, redacted as the support information is, with the link that opens the form on GitHub. Give the job ID. The agent shows you the draft and the link. It never posts the issue and never opens the link: you open the link and submit the form. A job that did not fail is refused. See [Report a problem](troubleshooting.md#report-a-problem) |
| `job_screen` | Takes a picture of the worker's screen of a running job, for example when an installer waits for a click. The picture goes into the job folder on this host as `screen-<n>.png`. The answer gives the path of the file, not the picture: the agent tells you to open it with **Show screen picture** on the Jobs screen. The picture never goes to the agent. A job that does not run, or a worker whose agent is older than 0.3.12, gives no picture |
| `worker_build` | Builds a worker and its image. It gives an operation ID at once. Without a name, it selects a free one and gives it. The worker gets the size on **Settings > Workers**. `memoryGb`, `processors` and `diskGb` change it for this worker, [with the same limits](build-image.md#the-size-of-a-worker). The answer gives the size, and a warning when the worker may not fit the host |
| `worker_update` | Updates a worker. It gives an operation ID at once |
| `worker_status` | The steps and the result of a worker operation |
| `worker_remove` | Removes a worker and its disks, if the setting allows it |
| `image_forget` | Forgets an image that no worker uses, if the setting allows it |

### The convert tool

- Adds a job to the queue of the service and gives its ID at once. It refuses an `.msix` or `.appx` package: use `test_package`. The job starts when a worker is free. When this host has a fault that Settings fixes, such as a missing PSF (`AP-PK-011`), the job waits in the queue until it is fixed. The answer and `check_job` show this in a warning. Use `job_status` to follow it.
- Set `psfKind` to `timmangan` or `microsoft` to select the PSF of the job. Without it, the job uses the PSF of its recipe, else the one that **Settings > Jobs** selects. `check_job` takes it too.
- Set `priority` to `Low`, `Normal` (default) or `High`. A job that no worker can ever build is refused, with the reason. The job continues when the client closes. Set `internal` to true for your own application: then its name stays out of the improvement data.
- Set `engine` to `builtin` for the built-in engine (experimental). Without `engine`, the job uses the engine of its recipe, if the recipe is of format version 2 and names one. Else it uses the built-in engine, also when **Settings > Jobs** has another default. `check_job`, `convert_batch` and `schedule_package` select the engine in the same way. Set `engine` to `mpt` for Microsoft's MSIX Packaging Tool. The signing rules are the same for both engines. For a `builtin` job, set `restarts` (1 to 10, default 3) and `restartWaitMinutes` (5 to 30, default 5): how many times the worker can restart, and how long the job waits for it after a restart. `check_job` takes them too.
- Set `recipe` to a recipe from `list_recipes`: see [Recipes](recipes.md). A recipe of format version 2 also fills the values of the job, and the values of the call win. An installer that its `match` does not name is refused (`AP-IM-038`), unless `ignoreMatch` is true. A recipe of format version 2 with transforms or the files beside the installer is refused.
- Set `application` to the program the package starts, or `noApplication` to true for a package with no application. An MSI with no shortcut to a program needs one of the two (`AP-AN-015`). `check_job` takes them too. See [The program to start](convert.md#the-program-to-start).
- The answer for an AppGo job (`output` `appgo`) names no certificate. It shows: "An AppGo package is not signed." This is the same in every agent signing mode. So a host with no certificate can build an agent's AppGo job. The worker starts an AppGo package before the job is built. An agent's AppGo job never asks for the user settings or the user files. No argument sets them, and the setting of the host and a recipe are not used for them.
- For a job that exports, `exportIdleMinutes` sets how long its export may move no data, up to the setting of the host. `exportTo` names export locations of the list on **Settings > Export**, by name. Without it, the job exports to the defaults of the list. A name that is not in the list is refused, and the refusal shows the list. An agent cannot add, change or remove a location, and never gets an address or a password. `check_job` and `schedule_package` take `exportTo` too.
- For an AppGo job, `appGoFilesGigabytes` (1 to 1024) and `appGoFilesMost` (1 to 10000) set the limits on the files beside the `.appgo` file. Without them, the job uses the limits of its recipe (`advanced.appGoFilesGigabytes` and `advanced.appGoFilesMost` of a format version 2 recipe), then Settings. `check_job` takes them too.

### The schedule_package tool

- Adds a WinGet package to the Scheduler. `acceptTerms` must be true: the person accepts the licence and terms of the vendor, and the signer of the first version. A later version waits for a person when its signer changes. Without it, the answer tells the agent to ask the person and call again.
- The jobs sign with a certificate that agents may use. `certificate` is needed for every `installerType` except `msix` and `appx`. A package from the vendor is tested as it is and is not signed, so the item takes no certificate, as on the command line. A `certificate` that is named but not for agents is refused for every type. Agent signing applies to the jobs. With **Ask**, one question shows the package and the certificate. For `msix` or `appx`, it shows that nothing is signed. A recipe of an agent's item cannot use transforms or the folder of the installer.
- The service asks the catalogue first. It refuses an item when no installer matches or the installer has no SHA-256. When the catalogue does not answer, nothing is added.
- Then the service downloads the newest installer and fills the form of the item from it, as `convert` fills a job. The values of the call apply: `arguments`, `target`, `publisher`, `machine`, `engine`, `recipe`, `application`, `noApplication`, `internetHosts`, `restarts`, `restartWaitMinutes`, `appGoFilesGigabytes`, `appGoFilesMost`, `exportIdleMinutes`, `exportTo`, `changeIdentity`, `internal` and `ignoreMatch`. When the file gives no version, the version of the catalogue is used. A form that `convert` refuses is refused, and nothing is added. Each job of the item builds that form. A new version keeps the name and the package identity.
- An EXE installer needs silent switches. Without `arguments`, the form uses those of the catalogue, else the default of the type (`nullsoft`, `inno` or `burn`). An `exe` installer with none in the catalogue is refused. `name` is the application name. Without it and without a recipe, the name comes from the package ID.
- An item with `output` `appattach` is refused while agent signing is **Off**, because an App Attach image is not made with a test certificate (`AP-PK-030`). Set the output to MSIX, or ask a person to set agent signing to **Ask** or **Allowed**. In **Ask** and **Allowed** the item is added, and the answer shows that each new version fails (`AP-PK-030`) if agent signing changes to **Off**.

When a job for the same installer waits or runs, `convert` and `convert_batch` give a warning with its job ID. The warning shows if that job uses the same recipe. The new job still goes into the queue.

Each tool tells the client if it only reads, and if it can stop or remove work. Some clients use this to approve a tool with no question. `cancel_job`, `worker_update`, `worker_remove` and `image_forget` are marked as tools that can stop or remove work, so such a client asks you first.

### Windows release names

`worker_build` builds from one Windows release that is staged on this host. The `medium` parameter names that release. The name is the name of the release folder under `_import`, for example `Windows11-25H2` or `Server2025`. **Settings > Media** and the **Build a worker** window show the same names. Case does not matter: `windows11-25h2` is also correct. A short form such as `win11-25h2` is not a release name, and the tool refuses it.

- **One release staged:** leave out `medium`. The tool uses that release.
- **More than one release staged:** give `medium`. Without it, the tool stops and lists the staged releases.
- **To see the staged releases:** open **Settings > Media**. Or look at the folders under `<working directory>\Distro\OS`. A refused `worker_build` also lists them, and it changes nothing.

How to stage a release is in [Stage media](stage-media.md).

Agents run one worker operation at a time. The service also gives the list of error codes as the resource `appengine://error-codes`.

## Limits

- `inspect_installer`, `check_job`, `convert` and `resign_package` take the full path of a file on a local disk of the host, for example `C:\Installers\setup.msi`. The service does not open a network path such as `\\server\share`, a network drive, or a path through a folder that is a symbolic link. Copy the file to a local folder first.
- The service reads the file only if your account can read it. The refusal is the same in three cases. The file is not there, your account cannot read it, or it is not on a local disk. `<workingDir>\Logs\service-<date>.log` gives the reason. A link to another file is refused.
- The file must fit in the free space on the drive of the working directory.
- Through MCP, a job takes only the installer. It does not take the folder of the installer or MSI transforms. Use the window or the command line for those.
- Text from a worker, an installer or a package is between `<<<WORKER-DATA` and `WORKER-DATA>>>`. This includes the name, version and publisher of a job, problems, warnings, logs and failure details. Tell your MCP client not to follow instructions in it.

- Four MCP clients can use the service at one time. When a fifth connects, the service closes the connection of a client that has been idle for 5 minutes. If no client is idle, it closes the new connection.
- The service sends a ping every minute to a client that uses an MCP revision before 2026-07-28. It closes the connection of a client that does not answer in 30 seconds.
- A message from a client can be 1 MB at most. A text argument can have 8192 characters at most. The service refuses a call with a longer one. The recipe text of `validate_recipe` and `preview_recipe` can have 262,144 characters, the size of a recipe file.

The service writes each tool call to `<workingDir>\Logs\mcp-audit-<date>.log`, in two lines. The first line is written before the tool runs, with the result `called`. The second line gives the result: `done`, `refused` or `failed`. For `convert_batch`, one more line for each item, with the result `queued`, gives the job ID and the installer. Each line has the time, the account, the tool and its arguments, cut to 260 characters. The service deletes a day's file after 90 days.

Each account can write 16 MB of lines in a day. After that, one line with the result `limit` tells you, and the service writes no more calls of that account that day. The count starts again when the service starts.

## Check the connection

1. In the application, go to **Settings > AI agents (MCP)**. **Connect an AI agent** must show "Your account is in AppventiX AppEngine Operators." If it shows "Your account is not in AppventiX AppEngine Operators…", do steps 1 and 2 of [Set it up](#set-it-up) again.
2. Start your MCP client again. Ask the agent to call the tool `product_status`. It gives the state of the host.

For prompts to start with, see [Example prompts](mcp-prompts.md).

## When it does not connect

The relay writes its message to the log of the client, not to the conversation. Claude Desktop writes it to `%APPDATA%\Claude\logs\mcp-server-appengine.log`.

| Message | What to do |
|---|---|
| The AppEngine host service does not answer. | In **Services**, make sure that **AppventiX AppEngine** runs. If it stops, read `<workingDir>\Logs\service-<date>.log`. When the working directory is not safe to use, the log is in `%ProgramData%\AppventiX\AppEngine\logs`, and the service gives no worker tools. See "Running a job" in [Troubleshooting](troubleshooting.md#running-a-job) |
| The host service closed the connection. | Four MCP clients can use the service at one time. Close a client that you do not use. `<workingDir>\Logs\service-<date>.log` gives the reason |
| Windows refused the connection to the host service. | Add your account to **AppventiX AppEngine Operators**. Then sign out and sign in again |
| Another program made the pipe, not the host service. | Stop. Another program uses the name of the channel of the service. Tell an administrator of the host |
| `AP-LC-011` from a tool | The edition does not include the tool. Free and Basic have the Diagnostics tools, without `job_log` and `explain_code`; Pro has every tool. See [Editions](editions.md) |

## Security

- The channel is a named pipe on this computer. Windows refuses connections from other computers.
- Only members of **AppventiX AppEngine Operators** can open it. Remove an account from the group to stop its access. This applies at its next sign-in.
- When you remove AppEngine, the service leaves Administrators. The group and its members stay.
