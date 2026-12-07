# Requirements

Host preparation checks the host for all of the items below. It also tells you which items it can fix. The values in the table are the values that the checks use.

## The host

The host can be a Windows client or Windows Server. Both are supported.

| Requirement | Detail |
|---|---|
| Windows edition | Windows client with Hyper-V (Pro, Enterprise, Education or Business), or Windows Server 2025 with Desktop Experience. Home and Server Core are refused. See [Windows client](#windows-client) and [Windows Server](#windows-server) |
| Hardware virtualization | VT-x or AMD-V, on in the firmware. No software can turn it on for you. On a virtual machine: nested virtualization, turned on on the computer that runs it |
| Hyper-V role | `Microsoft-Hyper-V-All` on Windows client, the role `Hyper-V` and the Hyper-V PowerShell module (`RSAT-Hyper-V-Tools`) on Windows Server. Host preparation can turn the role on. The host then restarts. After the restart, host preparation adds the module |
| Memory | 16 GB minimum, 32 GB recommended. A worker uses 8 GB of static memory |
| Worker volume | NTFS or ReFS. At least 60 GB free for one worker, 200 GB recommended for more. Between the two, host preparation shows a warning. exFAT and FAT32 are refused |
| BitLocker | If the system drive is encrypted and Hyper-V is still off, suspend BitLocker for one restart. Or keep the recovery key available |
| Runtimes | .NET 10 Runtime (x64) and ASP.NET Core 10 Runtime (x64). The installer stops without them. The .NET 10 Desktop Runtime is not necessary |
| Rights | A local administrator. The application and host preparation run elevated |
| ADK Deployment Tools | Necessary to prepare Windows media (`oscdimg`). Host preparation can download and install them |

VMware PowerCLI and VMware Workstation on the same host give a warning, not a refusal.

### Windows client

- **Windows 11 or Windows 10** in the edition Pro, Enterprise, Education or Business can be a packaging host. These editions include Hyper-V. Host preparation does not check the version of a client.
- **Home** is refused. It does not include Hyper-V. Change the edition, or use a different host.
- **The Hyper-V role** on a client is the Windows feature `Microsoft-Hyper-V-All`. Host preparation can turn it on. The host then restarts.

### Windows Server

- **Windows Server 2025** is the Server version for a packaging host.
- **Windows Server 2022 and earlier** cause a warning. They are not tested. Microsoft supports a Windows 11 worker from Windows Server 2019, and a Windows Server 2025 worker from Windows Server 2022.
- **Server Core** is refused, and host preparation does not turn on Hyper-V there. It has no desktop and no Hyper-V Manager. The application and a manual installation need them.
- **A domain controller** is not tested as a packaging host, and it is not recommended.
- **The role without its module.** If you installed the role without the management tools, host preparation installs the module when you apply the changes. By hand, run `Install-WindowsFeature -Name RSAT-Hyper-V-Tools -IncludeAllSubFeature`.

## How the parts fit together

On a physical computer, Hyper-V runs the workers next to the Windows with the product. The internal switch connects the workers to the host service.

![The parts on a physical computer](images/ov-detail-physical.png)

In a virtual machine, the same parts are in that machine. The hypervisor below it can be any hypervisor that offers nested virtualization to the machine.

![The parts in a virtual machine](images/ov-detail-nested.png)

## What you supply

The product ships no Microsoft binaries. This is a licensing decision.

| What | How many | Where to get it |
|---|---|---|
| Windows installation ISO | One for each Windows release that you want a worker for | Volume Licensing, Visual Studio subscriptions (MSDN), or an OEM channel |
| Features on Demand ISO | One for each release. Only this ISO installs the capture driver. A standalone driver `.cab` file does not work (`0x800f0818`) | Volume Licensing |
| MSIX Packaging Tool offline bundle, **and its licence file** | One copy for the host | Microsoft's page [MSIX Packaging Tool in a disconnected environment](https://learn.microsoft.com/windows/msix/packaging-tool/disconnected-environment). Host preparation can download both for you, when you tick it on its **Media** page |
| `adksetup.exe` | One | Microsoft's ADK download. Host preparation can download it for you |
| A code signing certificate | One | Your certificate authority, Azure Artifact Signing, or a test certificate that the product makes |

For Windows 11, Microsoft also publishes the Features on Demand ISO as a direct download. The product does not download it for you:

| Release | Features on Demand ISO |
|---|---|
| Windows 11 24H2 and 25H2 (build 26100) | [26100.1.240331-1435.ge_release_amd64fre_CLIENT_LOF_PACKAGES_OEM.iso](https://software-static.download.prss.microsoft.com/dbazure/888969d5-f34g-4e03-ac9d-1f9786c66749/26100.1.240331-1435.ge_release_amd64fre_CLIENT_LOF_PACKAGES_OEM.iso), about 6.3 GB |
| Windows 11 22H2 (build 22621) | [22621.1.220506-1250.ni_release_amd64fre_CLIENT_LOF_PACKAGES_OEM.iso](https://software-static.download.prss.microsoft.com/dbazure/988969d5-f34g-4e03-ac9d-1f9786c66749/22621.1.220506-1250.ni_release_amd64fre_CLIENT_LOF_PACKAGES_OEM.iso), about 7.2 GB |

## Supported Windows releases

The product creates one drop folder for each supported release:

| Release folder | Worker |
|---|---|
| `Windows10-22H2` | Windows 10 22H2 |
| `Windows11-22H2` | Windows 11 22H2 |
| `Windows11-24H2` | Windows 11 24H2 |
| `Windows11-25H2` | Windows 11 25H2 |
| `Server2025` | Windows Server 2025 |

### Which release to start with

Windows 11 25H2 is a good first release: the Build screen starts with the target **Windows 11 only**.

| Your packages must run on | Build the first worker from | The target on the Build screen |
|---|---|---|
| Windows 11 | `Windows11-25H2`, `Windows11-24H2` or `Windows11-22H2` | **Windows 11 only** |
| Windows 10 and Windows 11 | `Windows10-22H2` | **Windows 10 and 11** |
| Windows Server | `Server2025` | **Windows Server** |

Windows Server 2022 cannot be a worker. Microsoft publishes no capture driver for build 20348.

Releases in the same servicing branch use the same Features on Demand media. For example, 24H2 and 25H2 are both build 26100. Put a copy of the ISO in each drop folder.
