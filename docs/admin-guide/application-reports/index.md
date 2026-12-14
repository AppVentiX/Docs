# Reports

**Reports** give you visibility into application usage. With application tracking enabled, you can gather usage data across App-V, MSIX, and locally installed applications.
Usernames can optionally be anonymized, and reports can be exported to Excel or PDF. Reporting can be enabled on a per-machine-group basis.

There are three reports:

| Report | What it shows |
|--------|---------------|
| Application usage report | The applications your users start. |
| Agent event report | Events from the AppventiX Agent event log of the machines in the machine group. |
| Installed applications report | What AppventiX installed where. See [Installed applications report](#installed-applications-report). |

You enable each report in the [**Machine Group Agent Settings**](../agent-settings/index.md#inventory-and-report-settings), on the **Inventory & Report** tab. A report that is not enabled for any machine group shows no data. The Management Console tells you to enable it in the agent settings first.

![Open Reports](application-reports-1.png)

!!! note
    You can also find the **Reports** button on the **Machines & Inventory** tab.

You will see an overview of the applications launched by your users.

![Application Reports overview](application-reports.png)

Use the top menu bar to filter and fine-tune your report.

![Application Reports filters](application-reports-3.png)

Click **Export** to save the report as PDF or Excel.

![Export](application-reports-2.png)

## Installed applications report

The installed applications report shows what AppventiX installed where. It reports on [Local Installed Apps](../local-installed-apps/index.md), so you can enable it only for a machine group that has local installed application management enabled.

Enable it with **Enable installed applications report** in the report settings of the [agent settings](../agent-settings/index.md#inventory-and-report-settings). The **Include** list sets what the agent reports:

| Option | What the agent reports |
|--------|------------------------|
| **Installed by AppventiX only** | The applications the agent installed with an installation task. This is the default. |
| **All installed applications** | Every application in the installed programs list of Windows, with a mark on the ones AppventiX installed. |

The report has these columns: **Application**, **Version**, **Publisher**, **Machine**, **Machine Group**, **Installed by**, **Deployment**, **Installed on**, **Restart needed** and **Last reported**. In **Installed by**, AppventiX shows one of these values:

* **AppventiX**: AppventiX installed the application.
* **Already present (has an installation task)**: the application was on the machine already and has an installation task.
* **Other**: the application was installed by something else.

This report shows the current state of every machine, so the time range does not apply. Use the filter row to search for an application or machine. To see on which machines an application is installed, drag the **Application** column to the bar above the columns.

If the report is empty, no installed applications have been reported yet. The agents write their list after an installation and when the refresh cycle runs (machine start and full refresh).
