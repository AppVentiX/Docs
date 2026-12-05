# Editions

AppventiX AppEngine has four editions: **Free**, **Trial**, **Basic** and **Pro**. With no licence installed, the product is the Free edition. A licence names its edition. **Settings > Licence** shows the edition, the applications that it counts, the workers that run now and, in Free, the workers that the host has.

| | Free | Trial | Basic | Pro |
|---|---|---|---|---|
| **Applications** | 3 active applications | 10 | 25 | 100, and application packs |
| **How applications count** | You choose the 3 active applications; without a choice, the 3 with the most recent packages | An application counts while it had a package in the last 12 months | As Trial | As Trial |
| **Workers at the same time** | 1 | 2 | 1 | 3, and worker add-ons |
| **Workers out of maintenance** | 1, one operation at a time | No limit | No limit | No limit |
| **Worker images** | No limit | No limit | No limit | No limit |
| **Hypervisors** | Hyper-V | Hyper-V | Hyper-V | Hyper-V |
| **Output formats** | MSIX, App Attach, AppGo | All | All | All |
| **Testing and signing** | Yes | Yes | Yes | Yes |
| **Scheduler** | 3 scheduled items | Yes | Yes | Yes |
| **Batches of conversions** | No | Yes | Yes | Yes |
| **Command line** | Diagnostics | All commands | All commands | All commands |
| **MCP** | Diagnostics | MCP Automation (all tools) | Diagnostics | MCP Automation (all tools) |
| **Export targets** | All | All | All | All |
| **Licence term** | No licence | 7, 14, 30 or 60 days, no grace period | Subscription, with an end date | Subscription, with an end date |
| **Installation ID** | Not used | The licence names it, or none: then any installation | The licence names it | The licence names it |

Application packs add applications to Basic or Pro, and they stack. A worker add-on adds one worker. An add-on is a new licence file for the same installation ID and end date.

## Applications

- **An application** is its installer. An MSI counts by its upgrade code. An EXE counts by its signer and its product name. An installer without these counts by the package name and the publisher. Case is not a difference. All its versions are one application, also under another package name.
- An application takes its place at its **first successful package**. A failed job takes no place.
- These count: a conversion, a Scheduler build, and a vendor MSIX or APPX that the Scheduler tests and exports.
- These do not count: [Test a package](jobs.md#test-a-package), and a re-sign of a package.
- In Trial, Basic and Pro, an application leaves the count 12 months after its last successful package. In Free, an application that is not active keeps its packages, recipes and history, but gets no new versions. See [Active applications in Free](#active-applications-in-free).
- In Free, a scheduled item for a new application holds a place until its first successful package.

## Active applications in Free

Free builds new versions of its three **active applications** only. When more than three applications have a package, you choose them.

=== "GUI"

    1. Open **Settings > Licence**. The **ACTIVE APPLICATIONS** card shows each application with a package. Each line says if it is active, and why: you ticked it, or it has one of the most recent packages. An application that is not active gets no new versions.
    2. Tick one to three applications.
    3. Click **Make active**, read the question, and click **OK**.

    The card also names the scheduled items that hold a place. You can change the active applications once in 30 days. The card shows the date of the next change. With three applications or fewer, all of them are active, and the ticks are not available.

=== "CLI"

    The command line does not change the active applications: use the window. A job for an application that is not active does not start (`AP-LC-010`), and the message says so.

## Workers at the same time

- The limit is on the **jobs that run at the same time**: conversions and tests. Maintenance of a worker (Update, Clean) does not count.
- At the limit, a job waits in the queue until a job ends. The Jobs screen shows why it waits.
- In Trial, Basic and Pro you can build more worker machines. More machines do not run more jobs at the same time than the edition allows.
- **Free uses one worker.** You cannot build a second worker while one exists (`AP-LC-016`). When the host has more workers, for example after a licence ended, the product pauses all of them. Resume the worker that you want to use. A second worker does not resume: the **Workers** screen says why, and a note on that screen tells about the one worker.
- **Free does one operation at a time on all workers**: a job, an Update, a revert or a removal. A job or an Update waits while other work runs on another worker, and says which work. A revert or a removal does not start then.

## Diagnostics

Every edition has the Diagnostics tools. They collect for support, so that support can ask for a support file:

- On the [command line](command-line.md): `status`, `jobs` and `support-bundle`. No edition limits `help`, `version`, `recipe validate`, `backup` and `restore`.
- On [MCP](mcp.md): `service_status`, `product_status`, `list_jobs`, `job_status` and `collect_support_bundle`.

Free has the Diagnostics commands of the command line only. Basic has all commands, also `log` and `explain`. Every edition can make a backup and restore it. A restore keeps the applications that this installation counted: it never gives a place back. Free and Basic have the Diagnostics tools of MCP only. `job_log` and `explain_code` are in Trial and Pro. An AI agent sees all the tools in every edition. A tool that the edition does not include is refused when the agent calls it, and the message names the editions that include it.

## At the limit

| What | What happens |
|---|---|
| A job for a **new application** when every place is in use | It does not start (`AP-LC-010`). The message names the application and the editions that allow more. A new version of an application that the licence counts starts |
| 80 percent of the applications | A warning on **Settings > Licence** and in the bell (`AP-LC-013`) |
| Two jobs for two new applications and one place left | The first job takes the place. The second waits until the first ends, and the **Jobs** screen names the first job. If the first fails, the second takes the place |
| A job for an application that is not active, in Free | It does not start (`AP-LC-010`). Make the application active on **Settings > Licence** |
| All the workers of the edition run a job | The next job waits in the queue |
| A second worker in Free | Refused (`AP-LC-016`). **Resume** on a second worker is refused while another one is out of maintenance |
| A batch of conversions in Free | Refused (`AP-LC-011`). A test on several targets is not a batch |
| A fourth scheduled item in Free, or an item for a new application while the three places are in use | Refused (`AP-LC-014`) |
| A command or an MCP tool that the edition does not include | Refused (`AP-LC-011`) |

## At expiry

- A paid licence warns from 60 days before its end date. After the end date, it keeps its edition for 30 days (the grace period). In these 30 days it uses one worker, does one operation at a time, and builds new versions of its applications only: a job for a new application does not start (`AP-LC-010`).
- While a trial is in use, the title bar and the status bar say so, for example "Trial, 23 days left". A trial warns in its last 7 days only. It has no grace period: the day after its end date, the product works as the Free edition.
- After the grace period, the product works as the **Free edition** until you install a valid licence. **Settings > Licence** and the bell show the code. Choose the three [active applications](#active-applications-in-free).
- A licence for another installation (`AP-LC-008`), one that names no installation (`AP-LC-009`, except a trial), one for an edition that this version does not know (`AP-LC-015`), a trial of more than 60 days or one signed with the trial key that is not a trial licence (`AP-LC-017`), and one with no end date (`AP-LC-018`) are not installed. If such a file is in the data folder, the product works as the Free edition.
- Nothing that you built is lost: job history, logs and packages stay available.

See [Licence](index.md#licence) for the installation ID and how to install a licence.
