> **Moved.** This plugin is now **Silverile Plugin**: https://github.com/silverileinc/silverile-plugin-claude
>
> In Claude Code:
> `/plugin marketplace add silverileinc/silverile-plugin-claude`
> `/plugin install silverile-plugin@silverile-plugin`

# Silverile for Claude

Plan, build, and test software from requirements your team has agreed on. This plugin connects Claude to your Silverile projects, so you can find your next task, work from its acceptance criteria, and share progress with your team from the same conversation.

## What is Silverile?

Silverile connects project planning with the tools where teams work. It brings together stories, acceptance criteria, sprints, defects, test cases, and delivery metrics so developers, QA, and project managers can work from shared information.

PentaPetal, Silverile's visual project map, organizes features, expected behaviors, and decisions before development. Monty, the Silverile assistant, helps you work with that information in plain language.

## How this plugin helps

- **Find your next task.** See assigned stories and defects with their requirements, acceptance criteria, and test cases.
- **Build from agreed requirements.** In Claude Code, work on a story or fix a defect using your project's codebase, then share implementation notes with your team.
- **Check the results.** Review changes against acceptance criteria, use the tests available in your project, and record results or report defects.
- **Prepare a sprint briefing.** Summarize progress, stalled work, open defects, and sprint health.
- **Move plans forward.** Review PentaPetal decisions and features ready to build, and write project documentation from the planning brief.

Story, defect, and project-plan changes are previewed before saving. Requested actions such as capturing an idea or generating test cases may save immediately.

## Skills and commands

| Name | What it does |
| --- | --- |
| `silverile` skill | Finds, plans, and updates your team's work in Silverile |
| `silverile-sprint-briefing` skill | Summarizes sprint progress, risks, and team velocity without changing the project |
| `silverile-start` command | Builds a story or fixes a defect from its requirements |
| `silverile-test` command | Checks a story or defect against its acceptance criteria and test cases |
| `silverile-plan` command | Reviews the PentaPetal map, settles decisions, and builds ready features |
| `silverile-docs` command | Writes project documents from the PentaPetal brief |

You can also ask in your own words. Claude picks the matching skill.

## What you need

- A current Claude client with plugin support: Claude on the web, Claude Desktop, Cowork, or Claude Code.
- A Silverile account with access to a project.
- For development and QA, access to the relevant codebase and its test tools. Chat can help with planning and reporting; code implementation and test execution need a suitable coding environment.

Your organization may control which plugins you can add.

## Add the plugin

On Claude web, Desktop, or Cowork, open **Customize**, then **Plugins**, search for **Silverile**, and select **Add**. In Claude Code, open the plugins menu and choose **Silverile** there. Start a new session if prompted, then check that Silverile is enabled.

## Connect your Silverile account

1. Open the plugin and follow its Silverile connector's **Connect** or sign-in prompt. In Claude Code, open the MCP servers menu, select the Silverile server supplied by the plugin, and choose its authentication action.
2. Complete sign-in on the Silverile page in your browser, then return to Claude and wait for the connection to complete. If your browser signs you in automatically, verify that it is the account you intend to use.
3. Start a new conversation and ask:

   > Validate my Silverile connection and tell me which user and project are active.

Confirm both before changing work. If no project is selected, ask Monty to list your available projects and choose one. Available features follow your account's project permissions and workspace settings.

To reconnect or switch accounts, use the Silverile connector's disconnect or sign-out action, then connect again. In Claude Code, use the Silverile entry in the MCP servers menu. Confirm the user and project after reconnecting.

If you previously configured Silverile as a standalone connector or MCP server, verify the plugin's connection first. Then disable the old standalone entry and start a new conversation to avoid duplicate tools.

## Things you can ask

| Goal | Example prompt |
| --- | --- |
| Choose your next task | "Hi Monty, show my assigned stories and defects." |
| Implement a story | "Start work on story #42 using its acceptance criteria." |
| Verify an implementation | "Verify story #42 against its acceptance criteria and test cases." |
| Prepare a sprint briefing | "Summarize the current sprint, stalled stories, and open defects." |
| Review the project plan | "Show what needs my attention on the PentaPetal map." |
| Write project documentation | "Write a how-to-run guide from this project's PentaPetal brief." |

## When another AI model is used

Claude writes the replies you read in this plugin. Monty is the name for Claude working with your Silverile data, not a separate model. Some Silverile features also send project information to another AI model, which writes the result:

- **Test case generation**, when you ask Silverile to generate test cases: the story, its existing test cases, and related project context go to **OpenAI**, which writes the new test cases.
- **Project AI brief**, if your project has one: when a story is created, Silverile may send its details to **OpenAI** to update the brief.
- **PentaPetal checks**, when you answer a map decision: the decision and related project details go to the AI service your company admin chose for PentaPetal in Silverile's Enterprise settings: **Anthropic**, **Google**, **OpenAI**, or a service your company added.

## Your data

The plugin connects to one service, Silverile's own MCP server, using your Silverile sign-in. It reads the project information you ask about. When you ask for or approve an update, it sends that update: for example a story change, a progress note, a test result, or a summary with file names. You can also ask it to attach evidence, such as a screenshot.

The plugin's instructions tell Claude not to send source code, passwords, or your conversation history to Silverile. Silverile's privacy policy, linked from this plugin's listing, explains how Silverile handles the data it receives.

## Support

The plugin's listing links to Silverile support, the privacy policy, and the terms.
