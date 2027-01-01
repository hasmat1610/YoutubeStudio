# Choose and Compare AI Models

Give the skill a real task. It helps you choose a starting model, compare two real answers and decide whether switching is worth it.

[Download the three-page guide](guide/choose-and-compare-models.pdf)

![The comparison workflow](guide/workflow.png)

## Use it without installing anything

Open skills/choose-and-compare-models/SKILL.md, copy its contents into a fresh conversation in your AI tool, and add your task underneath. Ask it to follow those instructions for this conversation.

Try this:

> Use these instructions to help me choose between the AI tools I already have for analysing customer feedback. I can access ChatGPT and Claude. First define three checks for a useful answer. Give me the same complete brief to run in both tools. Wait for both real outputs before comparing them.

The skill does not give you access to other providers. If your tool cannot call the second model, it gives you a brief to paste into that tool yourself. Bring both answers back, labelled A and B, with their model names and settings recorded separately.

## Install in a skill-capable assistant

Ask your assistant to install the enclosed choose-and-compare-models folder using its supported skill installation method. The folder contains SKILL.md. Confirm that it can discover the skill, then ask:

> Use choose-and-compare-models on this task. Tell me which of my available models you would start with and why. Compare two only when you have genuine access or I provide both outputs.

Installing this skill adds instructions. It does not add API connections, subscriptions or an automatic background router.

## What to give it

- The task and the source material both models should use.
- The tools and model options you actually have access to.
- What a good result must contain, and anything it must avoid.
- Whether speed, fewer corrections or handling a specific input matters most.

## What you get back

A starting recommendation, a fair comparison of real outputs, and a clear condition for choosing the alternative. If neither result is clearly better, it should say so.

For important work, ask for one critique from a different available model. Check the criticism against the source material before accepting a revision. Two models agreeing does not make a claim true.

## A useful comparison

Use a task you repeat, such as turning interview notes into a research summary. Give both models identical notes. Check whether each preserves the facts, distinguishes evidence from assumptions, and gives you the format you requested. Count the corrections you actually need to make.

A single comparison tells you about that task. It does not establish a universal best model.

## See a real example

Read [the comparison brief](examples/brief.txt), [output A](examples/output-a.md), [output B](examples/output-b.md) and [the review](examples/review.md). The review shows the precise correction that changes the recommendation. This is a workflow demonstration, not a benchmark.

## Install from this repository

Download the repository ZIP and extract it. Ask your skill-capable assistant to install the folder `skills/choose-and-compare-models` using its supported skill installation process. Confirm the skill appears before using it. If installation is unavailable, the copy-and-paste method above works for one conversation.

## What has been checked

Skill structure and ZIP integrity were checked. A same-brief comparison was completed using the two subscription tools described in the example. Automatic dispatch to eight providers and cross-model critique have not been tested. They require genuine provider connections and remain conditional capabilities, not included integrations.

Created by Charlie Hills. More free resources: https://charliehills.substack.com/p/resource
