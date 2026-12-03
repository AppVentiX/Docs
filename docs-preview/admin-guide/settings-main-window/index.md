# Main window and general dialogs

Settings in the AppventiX Management Console for this area, with the explanation the product shows as a tooltip. A setting without an explanation has no tooltip in the product yet.

## Main window

### App Delivery

#### Import

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Import from File | Ribbon button | Import a package file from this computer (.appv, .msix, .appgo, or an MSI / EXE installer for Local Installed Apps) into a folder of its own on a content store. |  |
| Import from Store | Ribbon button | Download and import packages from the Microsoft Store (MSIX) or the AppventiX Store (MSIX, App-V, AppGo), or installers from the application catalogs (MSI / EXE for Local Installed Apps). |  |

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show all columns | Ribbon editor |  |  |

### Workspace Control

#### Import

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Import from File | Ribbon button | Import user settings from an export file (.zip) of this or another site: made with Export selected User Settings, Convert to AppGo or the Capture Tool. |  |
| Import from Store | Ribbon button | Download and import ready-made user settings from the AppventiX Store. |  |

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show hidden columns | Ribbon editor |  |  |

### App Protect

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show hidden columns | Ribbon editor |  |  |

### Machines & Inventory

#### View

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Show all columns | Ribbon editor |  |  |
| Inventory unmanaged packages | Ribbon editor |  |  |
| Inventory all user processes | Ribbon editor |  |  |

### Configuration & Activity

#### SDK

| Setting | Type | Explanation | Default |
|---|---|---|---|
| {ContentShareViewCaption} | Button | Choose which content stores are shown in the view. The view is saved and restored when the console starts; all content stores are still refreshed at console start. |  |

### Table

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Refresh ⟨when inventoried = wait: Refreshing...⟩ | Button | Inventory the content of this content store again |  |
| Browse | Button | Browse the content store |  |
| > | Button | Show existing publishing tasks |  |
| > | Button | Configure package options |  |
| > | Button | Show existing package options |  |
| (no label) | Drop-down list | NullText (style): (Not a member) | new ObservableCollection<string>() |

### AppMask-enabled machine groups and their assigned rules

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Right-click a rule to unassign | Text box |  |  |

### AppProtect-enabled machine groups and their assigned policies

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Right-click on machine groups to toggle between Learning mode 🔓 and Enforced mode 🔒, or to edit the base policy | Text box |  |  |

### User Group Assignments

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Right-click to unassign user settings or remove user groups. Hold Ctrl or Shift to select multiple. | Text box |  |  |

## Update Available

### Release Information

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Don’t show update notifications at startup | Check box |  |  |

## Not enough available licenses

| Setting | Type | Explanation | Default |
|---|---|---|---|
| TextBlock | Text box |  |  |
| Licenses in use: | List |  |  |

## Expiry warning

### Action needed

| Setting | Type | Explanation | Default |
|---|---|---|---|
| Don't show this again until the next renewal | Check box | The popup will reappear automatically as soon as one of the listed credentials is renewed (a later expiry date is saved). |  |
