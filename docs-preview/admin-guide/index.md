# Administrator Guide

AppventiX works with a lightweight agent running on the same machine as the App-V and MSIX (app attach) client (part of Windows). This can either be a virtual machine (Microsoft RDS/AVD Hostpool/Windows365, Citrix VDI (PVS/MCS), VMware Horizon, etc) or physical machine (PC or Laptop). The agent can be pushed from the Management Console or easily installed silently.

The Management Console can be installed on any machine and does not need any (SQL) back-end. AppventiX only requires a file share or an Azure storage blob for the configuration. A wide range of file share types are supported: Windows file shares (direct or DFS), Azure file shares (domain integrated and stand-alone), Azure Storage Blob, Nutanix and NetApp file shares, and QUIC shares accessed over port 443.

---

## Sections

| Section | Description |
|---------|-------------|
| [Architecture](architecture/index.md) | System topology and how the AppventiX components fit together |
| [AppventiX Management Console](management-console/index.md) | The management console, machine groups, and where configuration is stored |
| [AppventiX Agent](agent/index.md) | The agent service, its interface, and the refresh cycle |
| [App Delivery](app-delivery/index.md) | Content stores and publishing App-V, MSIX, and app attach packages |
| [Workspace Control](user-settings/index.md) | Shortcuts, drive mappings, printers, registry settings, and filters |
| [Security and Access Control](security/index.md) | Console access, App Protect, App Masking, and audit logging |
| [Integrations](integrations/index.md) | Entra ID, Azure Virtual Desktop, and the supported share types |
| [Advanced Configuration](advanced-configuration/index.md) | Permissions, roaming profiles, image building, and firewall ports |
| [Settings Reference](settings-reference/index.md) | Every setting in the Management Console, the agent, and its tools, with its tooltip |

---

New to AppventiX? Start with the [Quick Start](../quickstart/index.md) to get a working deployment, then come back here for the detail.
