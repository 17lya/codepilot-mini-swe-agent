# CodePilot trajectory summary

After installing this checkout, run `mini-summary PATH_TO_TRAJECTORY.json`.
The command reads an existing mini-SWE-agent trajectory and emits JSON with
message counts, proposed actions, API calls, cost, and exit status. It leaves
transcript text and command arguments out of the summary and works offline.

Upstream is [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent).
