# Why a small skill?

A deployment can fail in two very different ways. A local build error is safe to fix and rerun. A lost response from a remote write may hide a successful change. The most useful instruction in the second case is to reconcile state before retrying. For example, query a durable transaction identifier and check whether the original key still applies to the same operation and payload.

## What belongs here

* Describe the concrete action and its consequence in the trigger. Let the client choose when to load the body.
* Keep owner preferences, model selection and project-specific checks at their own scope. Keep the runtime guidance independent of model generations.
* Ask for evidence that matches the target. A reviewer's agreement contributes a judgment. A restore drill on the current data or a recorded digest from the target answers a different question.
* For consequential uncertainty, a reviewer can start with the request, artifact and acceptance criteria in a fresh context. Supply the implementer's narrative later if needed. Reserve this extra work for a specific unresolved risk. This skill neither creates agents nor implements an independent review system.

## Reading behind this revision

[OpenAI on adapting prompts for Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) and [Anthropic on skill design](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) informed the decision to keep optional references outside the skill. [Google's Elephant Goldfish Model v0.2.0](https://github.com/google/elephant-goldfish-model/releases/tag/v0.2.0) highlights the value of fresh review context. The [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) describes discovery and invocation.

These sources motivate the design. Measure its effect in your own environment with the [evaluation cases](EVALUATION.md).
