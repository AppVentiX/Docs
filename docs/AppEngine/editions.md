# Editions

AppventiX AppEngine has three editions: **Free**, **Basic** and **Pro**. With no licence installed, AppEngine is the Free edition. A licence names its edition. **Settings > Licence** shows the edition, the applications that it counts, the workers that run now and, in Free, the workers that the host has.

| | Free | Basic | Pro |
|---|---|---|---|
| **Applications** | 3 active applications | 25 | 100, and application packs |
| **Workers at the same time** | 1 | 1 | 3, and worker add-ons |
| **Workers out of maintenance** | 1, one operation at a time | No limit | No limit |
| **Worker images** | No limit | No limit | No limit |
| **Hypervisors** | Local Hyper-V | Local Hyper-V | Local Hyper-V |
| **Output formats** | MSIX, App Attach, AppGo | All | All |
| **Testing and signing** | Yes | Yes | Yes |
| **Scheduler** | No | Yes | Yes |
| **Batches of conversions** | No | Yes | Yes |
| **Command line** | Diagnostics | All commands | All commands |
| **MCP** | Diagnostics | Diagnostics | MCP Automation (all tools) |
| **Export targets** | All | All | All |
| **Licence term** | No licence | Subscription, with an end date | Subscription, with an end date |
| **Installation ID** | Not used | Required | Required |

How applications count: in Basic and Pro, an application counts while it had a package in the last 12 months. In Free, you select the 3 active applications. If you do not, the 3 with the most recent packages are active. See [Applications](#applications).

Local Hyper-V: the workers run on Hyper-V on the host, the computer that runs AppEngine. Hyper-V on another computer is not supported yet.

Application packs add applications to Basic or Pro, and they stack. A worker add-on adds one worker. An add-on is a new licence file for the same installation ID and end date.

!!! note
    A trial is available on request.

## Applications

- **An application** is its installer. An MSI counts by its upgrade code. An EXE counts by its signer and its product name. A signed MSI also counts by its signer and its product name, so the MSI and the EXE of one product are one application. Brackets, a version number and the processor (x64, x86) in the product name are not a difference. An installer without these counts by the package name and the publisher. Case is not a difference. All its versions are one application, also under another package name.
- An application takes its place at its **first successful package**. A failed job takes no place.
- These count: a conversion, a Scheduler build, and a vendor MSIX or APPX that the Scheduler tests and exports.
- These do not count: [Test a package](jobs.md#test-a-package), and a re-sign of a package.
- In Basic and Pro, an application leaves the count 12 months after its last successful package. In Free, an application that is not active keeps its packages, recipes and history, but gets no new versions. See [Active applications in Free](#active-applications-in-free).

## Active applications in Free

Free builds new versions of its three **active applications** only. When more than three applications have a package, you select them.

=== "GUI"

    1. Open **Settings > Licence**. The **ACTIVE APPLICATIONS** card shows each application with a package. Each line shows if it is active, and why: you ticked it, or it has one of the most recent packages. An application that is not active gets no new versions.
    2. Tick one to three applications.
    3. Click **Make active**, read the question, and click **OK**.

    You can change the active applications once in 180 days. The card shows the date of the next change. With three applications or fewer, all of them are active, and the ticks are not available.

=== "CLI"

    The command line does not change the active applications: use the window. A job for an application that is not active does not start (`AP-LC-010`), and the message tells you.

## Workers at the same time

- The limit is on the **jobs that run at the same time**: conversions and tests. Maintenance of a worker (Update, Clean) does not count.
- At the limit, a job waits in the queue until a job ends. The Jobs screen shows why it waits.
- In Basic and Pro you can build more worker machines. More machines do not run more jobs at the same time than the edition allows.
- **Free uses one worker.** You cannot build a second worker while one exists (`AP-LC-016`). When the host has more workers, for example after a licence ended, AppEngine puts all of them in maintenance mode. End maintenance on the worker that you want to use. A second worker does not leave maintenance mode: the **Workers** screen shows why, and a note on that screen tells about the one worker.
- **Free does one operation at a time on all workers**: a job, an Update, a revert or a removal. A job or an Update waits while other work runs on another worker, and shows which work. A revert or a removal does not start then.

## Diagnostics

Every edition has the Diagnostics tools. They collect what support needs, so support can ask for a support file in any edition:

- On the [command line](command-line.md): `status`, `jobs`, `support-bundle` and `report-problem`. Every edition also has `cancel`, as the window can cancel a job in every edition. No edition limits `help`, `version`, `recipe validate`, `media save-script`, `backup` and `restore`.
- On [MCP](mcp.md): `service_status`, `product_status`, `list_jobs`, `job_status`, `collect_support_bundle` and `draft_issue`.

Free has the Diagnostics commands of the command line only. Basic has all commands, also `log` and `explain`. Every edition can make a backup and restore it. A restore keeps the applications that this installation counted: it never gives a place back. Free and Basic have the Diagnostics tools of MCP only. `job_log` and `explain_code` are in Pro. An AI agent sees all the tools in every edition. A tool that the edition does not include is refused when the agent calls it, and the message shows the editions that include it.

## At the limit

| What | What happens |
|---|---|
| A job for a **new application** when every place is in use | It does not start (`AP-LC-010`). The message shows the application and the editions that allow more. A new version of an application that the licence counts starts |
| 80 percent of the applications | A warning on **Settings > Licence** and in **Notifications** (`AP-LC-013`) |
| Two jobs for two new applications and one place left | The first job takes the place. The second waits until the first ends, and the **Jobs** screen shows the first job. If the first fails, the second takes the place |
| A job for an application that is not active, in Free | It does not start (`AP-LC-010`). Make the application active on **Settings > Licence** |
| All the workers of the edition run a job | The next job waits in the queue |
| A second worker in Free | Refused (`AP-LC-016`). **End maintenance** on a second worker is refused while another one is not in maintenance mode |
| A batch of conversions in Free | Refused (`AP-LC-011`). A test on several targets is not a batch |
| A scheduled item in Free | Free has no Scheduler (`AP-LC-019`). An item is not added, switched on or checked, and the job of an item does not start. See [The Scheduler in Free](scheduler.md#the-scheduler-in-free) |
| A command or an MCP tool that the edition does not include | Refused (`AP-LC-011`) |

## At expiry

- A paid licence warns from 60 days before its end date. After the end date, it keeps its edition for 30 days (the grace period). In these 30 days, AppEngine uses one worker and does one operation at a time. It builds new versions of your applications only, so a job for a new application does not start (`AP-LC-010`).
- After the grace period, AppEngine works as the **Free edition** until you install a valid licence. **Settings > Licence** and **Notifications** show the code. Choose the three [active applications](#active-applications-in-free).
- When you remove the licence, or when the grace period ends, the service switches every scheduled item off. The items stay off when a licence comes back: switch on the items that you need. See [The Scheduler in Free](scheduler.md#the-scheduler-in-free).
- These licences are not installed: one for another installation (`AP-LC-008`) and one that names no installation (`AP-LC-009`). The same applies to an edition that this version does not know (`AP-LC-015`), and to a licence with no end date (`AP-LC-018`). If such a file is in the data folder, AppEngine works as the Free edition.
- Nothing that you built is lost: job history, logs and packages stay available.

See [Licence](overview.md#licence) for the installation ID and how to install a licence.
