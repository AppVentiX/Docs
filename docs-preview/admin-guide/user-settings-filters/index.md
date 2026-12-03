# User Settings - Reusable Filters

With Reusable Filters you have the option to scope any user setting. A Filter can be created once and be applied to one or more User Settings.

You will have the following Filter options available.

* [Machine Name](#machine)
* [Subnet](#subnet)
* [Clientname](#clientname)
* [Registry key](#registry-key)
* [Computer AD group](#computer-ad-group)

Navigate to User Settings and click **Manage Reusable Filters**.

![alt text](user-settings-filters-01.png)

Click **Add Filter**.

![alt text](user-settings-filters-02.png)

Enter a **Filter name** and select a **Condition type**. Changing the condition type removes the values already entered for the filter, after you confirm. Use **Add value** to add more values: the filter matches when any value matches. To find a filter in the list, search on the filter name or on a value of the filter.

## Machine

Enter a machine name filter. You can use wildcards like ***** for one or more or **?** for a single character.
The match is case insensitive.
You can include multiple matches, separate them with **;**

| Filter | Matches |
|---|---|
| VDI-* | VDI-0001, VDI-Test-001, vdi-09 |
| AVD-?-* | AVD-T-001, avd-p-pool-001 |
| PC-??? | pc-123, PC-A12 |
| vdi-t-\*;vdi-p-\* | VDI-P-001, vdi-t-002 |

Click **Save** to save and close or **Add Filter** to add a new filter.

![Add machine filter](user-settings-filters-03.png)

## Subnet

Enter a part of an IP address that will be used for the matching. You can use wildcards like ***** for one or more characters.

| Filter | Matches |
|---|---|
| 192.168.1.* | 192.168.1.0 to 192.168.1.255 |
| 192.168.*.* | 192.168.0.0 to 192.168.255.255 |
| 192.\*.10.\* | 192.1.10.5, 192.254.10.26, 192.168.10.137 |

Click **Save** to save and close or **Add Filter** to add a new filter.

![Add Subnet filter](user-settings-filters-04.png)

## Clientname

Enter a endpoint (client) machine name filter from within your single or multi session environment.
You can use wildcards like ***** for one or more or **?** for a single character.
The match is case insensitive.
You can include multiple matches, separate them with **;**

| Filter | Matches |
|---|---|
| TC-* | TC-0001, TC-Test-001, tc-09 |
| WKS-?-* | WKS-T-001, wks-p-pool-001 |
| PC-??? | pc-123, PC-A12 |
| DSKT-t-\*;dskt-p-\* | DSKT-P-001, dskt-t-002 |

!!! note
    This is only an option in Single and Multi session environments.

Click **Save** to save and close or **Add Filter** to add a new filter.

![Add Endpoint filter](user-settings-filters-05.png)

## Registry key

With the Registry key option you can match for the existence of a key, value name or the value data content.
The Value data is matched as a string value regardless of the registry type.

| Filter | Matches |
|---|---|
| Root key: HKEY_LOCAL_MACHINE<br>Key path: Software\Microsoft\Office\Word\Addins\PDFMaker.OfficeAddin<br>Value name: `empty` <br>Value data: `empty` | Is `true` if this path exists else `false` |
| Root key: HKEY_LOCAL_MACHINE<br>Key path: Software\Microsoft\Office\Word\Addins\PDFMaker.OfficeAddin<br>Value name: LoadBehavior <br>Value data: `empty` | Is `true` if the path with value exists else `false` |
| Root key: HKEY_LOCAL_MACHINE<br>Key path: Software\Microsoft\Office\Word\Addins\PDFMaker.OfficeAddin<br>Value name: LoadBehavior <br>Value data: 3 | Is only `true` if the path with value and the value is equal to `3` else `false` |

![Enter registry data](user-settings-filters-06.png)

Use **Add registry key** to add another registry key. The filter matches when any of the registry keys matches. Value data supports wildcards.

## Computer AD group

With the Computer AD group option the filter matches when the computer the user works on is a member of one of the selected Active Directory groups. This is the endpoint (client) machine in a VDI/RDS session (`%CLIENTNAME%`), or the machine itself in a local session. Nested group membership is supported.

Click **Browse AD** to select one or more AD groups. The filter matches when the computer is a member of any of them. To remove a group from the filter, use the remove button next to it.

!!! note
    AD groups can only be selected on a machine that is joined to an Active Directory domain. A group is not added when no SID can be read for it.

## Use filters in a user setting

Add the filters to a user setting on its **Filters** tab, under **Reusable Filters**. Use **Add**, **Remove** and **Manage Filters** there. With **Execute this usersetting when** you choose how the filters are used:

* **one of the following filters matches** - The user setting runs when at least one of the filters matches.
* **none of the following filters match** - The user setting runs only when none of the filters match. For example, use this to run a user setting everywhere except on the machines of a filter.

When you delete a filter that is used by a user setting, the dialog lists the user settings that use it. The reference is removed from them.