# A real comparison, 23/09/2026

This is a workflow demonstration on fictional interview notes, not a benchmark of the eight models in the graphic. Both runs received the same user brief. Their host/system context differed; neither used external tools. Do not compare their elapsed times as model speed.

Output A: Codex CLI configured for GPT-5.6 Luna, medium effort, ChatGPT subscription. The request succeeded; the returned events did not independently report the serving model identity. GPT-6 Luna was tried first but the endpoint rejected it before producing an answer.

Output B: Claude CLI requested Sonnet, medium effort, claude.ai Max subscription. Response metadata identified claude-sonnet-5. No external search or tools were used.

| Check agreed before the answers | Output A | Output B |
| --- | --- | --- |
| Preserve counts and overlap uncertainty | Met. Keeps 8 interviewees, 3 confused, 2 of those 3 requesting an example and unknown spreadsheet overlap. | Met. Keeps the same counts and uncertainty. |
| Ground the recommendation and avoid invented results | Met. Proposes an example-project test without claiming an observed lift. | Partly met. The proposed test is grounded, but the final sentence says no quantitative or behavioural data was collected. The notes only establish that conversion, retention and revenue data are unavailable. They do not establish what was collected. |
| Three requested headings and at most 170 words | Met. | Met. |

For this memo, I would start from A because it needs one fewer factual correction. This result does not establish a universal preference for either model. B remains usable if its final sentence is narrowed to the missing metrics. No cross-model critique or assisted revision was run.

The value of the comparison is the identified correction, not a numeric score. Try the same procedure on a task you actually repeat.
