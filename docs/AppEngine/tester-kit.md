# Report findings with an AI

When you test AppEngine, an AI can help you write down what you find. It asks you
questions, collects evidence, and writes your findings in a format that the AppEngine team can use
directly. You send the findings to the team.

There are two ways. Use the first one if your AI tool can read and write files.

=== "AI with file access"

    For AI tools that work in a folder, for example Claude Code or Google Antigravity.

    1. Download the [tester kit](downloads/appengine-tester-kit.zip).
    2. Extract it to a folder of its own, for example `C:\TesterKit`. Do not put it in the
       working directory of AppEngine.
    3. Open the `tester-kit` folder in your AI tool as the workspace.
    4. Paste this as your first message:

        ```{.text .wrap}
        Read AGENTS.md and follow it. Start a findings session.
        ```

    The AI writes one file for each day and build into the `findings` folder, for example
    `2026-12-06-v0.3.1.md`.

=== "Chat AI"

    For AI tools that only chat, but can open a web page.

    1. Paste this as your first message:

        ```{.text .wrap}
        Read https://docs.appventix.com/AppEngine/tester-kit-instructions/ and follow the instructions on it. Start a findings session.
        ```

    2. At the end of the session, the AI gives you the file of the day as one Markdown block,
       with its name above it. Save it with that name, for example `2026-12-06-v0.3.1.md`, in a
       folder called `findings`.

    If your AI cannot open web pages, open
    [Instructions for the AI](tester-kit-instructions.md), copy all the text, and paste it as your
    first message.

## During the session

The AI first asks who you are, which build you test, and what you test today. The build number
is in the title bar of the application, after "AppEngine".

Then test. Each time you notice something, tell the AI in your own words, for example:

```{.text .wrap}
Finding: on the Workers screen, Update stopped after 20 minutes with AP-HV-006.
```

The AI asks for what is still missing, one question at a time. It shows you each finding before
it writes it.

Before the AI writes a finding, it does a first check:

1. It looks up the error code, and the remedy on [Troubleshooting](troubleshooting.md). It tells you
   the remedy. You decide if you try it, and you do it yourself. The AI writes down what happened.
2. It checks the obvious: **Settings > Status**, the job on the **Jobs** screen, and the job log.
3. It asks for the evidence that the team needs: the job ID, and for a serious problem the support
   file (**Settings > Diagnostics**, **Collect support information**). Send each support file with
   your findings.

If the AI is connected to AppEngine through MCP, it reads these itself. It uses only tools that
read, and writes a support file only after you say yes. Each edition has the status and job tools.
Pro also has the job log and the error codes. See [AI agents (MCP)](mcp.md).

When you are finished, type:

```{.text .wrap}
I am finished for today. Close the session.
```

## What is different in a check build

You test a check build. These points are only for check builds, so the other pages do not have them:

- The title bar shows the version, for example 0.3.1. The other pages describe version 1.0.
- A check build is for testing, not for production. Do not share these pages outside the test group.
- A check build is signed for checking. Windows SmartScreen can show "unknown publisher" when you start the MSI. This is normal.
- **Settings > Product updates**: the box is not available. The card shows "The check is off: this build has no address for the update information." This is normal.
- **Settings > Licence**: if the page shows "This build has no issuing key, so it does not check licences.", the build asks for no licence.
- After each new check build, click **Update** on each worker that shows it. A worker with an older agent refuses some jobs (`AP-IM-030`).

## Send your findings

1. Open each file in `findings` and read it. Make sure that it contains no computer names, user
   names, passwords or licence keys. The AI removes them, but check.
2. Crop each screenshot to the part that matters.
3. Make a zip file of the `findings` folder, and send it as your tester invitation says.
