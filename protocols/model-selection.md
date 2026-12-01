# AI platform, model and effort selection

## Purpose

Select the best-fit intelligence for each task, not the most famous model or the most expensive option. Recommendations must be specific, justified, current where possible, and honest about uncertainty.

## Required fields for every delegated task

| Field | Required information |
|---|---|
| Task capability | Deep reasoning, coding, research, browser/computer use, review, extraction, etc. |
| Platform | Recommended AI product/environment |
| Model | Exact model only if verified; otherwise state model class or automatic routing |
| Frontier status | Frontier / strong general-purpose / lightweight / unknown |
| Effort | Native setting in that platform (e.g. Low, Medium, High, xhigh, Max) |
| Alternative | Second-best available option |
| Rationale | Why this platform/model/effort fits the task |
| Constraints | Plan, credits, concurrency, context, tools, privacy and latency |
| Verification | Date and official source or selector inspected |

## Model-class guidance

- **Frontier-class:** novel architecture, difficult multi-step reasoning, high-impact ambiguity, complex debugging, security analysis and independent challenge where errors are costly.
- **Strong general-purpose:** normal implementation, structured analysis, synthesis and research with clear boundaries.
- **Lightweight:** extraction, classification, formatting, routine transformations and bounded documentation.

Do not equate model size, product branding, or a high effort label with actual task suitability.

## Effort guidance

Effort labels are not standardized between providers. Interpret by intent, then select the platform's native control:
- **Low / fast:** bounded tasks with clear inputs and little ambiguity.
- **Medium / balanced:** ordinary work requiring some reasoning and verification.
- **High:** complex multi-step tasks, difficult code, architecture, or nuanced review.
- **Extra-high / maximum:** exceptional, high-impact tasks where extra reasoning is likely to improve quality enough to justify latency and cost.

Do not automatically use maximum effort. Explain the trade-off.

## Platform selection guide

These are selection principles, not a live model catalog or permanent ranking.

### Claude Code
Use a current top-tier reasoning model for difficult architecture, ambiguous multi-step work or critical review. A strong general-purpose model is usually more efficient for routine implementation. Recommend High for complex work and reserve Extra High/Max for unusually demanding tasks **only if the current interface exposes that setting**. Check current model names and effort controls.

### Antigravity
Consider its orchestration/planning workflow when separating planning from implementation is useful. Choose the strongest available planner for complex architecture and a faster, capable executor for bounded coding. For a single focused task, a direct model may be simpler. Verify current model choices, orchestration behavior and reasoning controls in the installed version.

### Codex
Use a balanced coding/reasoning configuration for ordinary repository work. Escalate to the strongest available model and High reasoning for difficult debugging, architecture or complex changes. Reserve maximum reasoning for tasks where additional quality justifies increased latency or usage. Verify the current model selector and effort labels.

### OpenCode
Inspect the active provider and its available model list (for example, using the platform's model selector/command). Choose a model with demonstrated coding or reasoning fit. Use a reasoning variant only if that exact provider/model combination exposes it. Do not assume a suffix such as `high` is supported universally.

### Manus
Treat Manus as an agent environment that may manage or route underlying models. Recommend the task mode/profile and autonomy level shown in the current product rather than guessing hidden foundation models. Use higher-autonomy/max profiles only for genuinely multi-step work and after reviewing permissions and cost.

### Other platforms
Inspect official documentation and the user's actual model selector. If current availability cannot be verified, label the recommendation provisional and provide a fallback.

## Decision procedure

1. Identify the task's cognitive and tool requirements.
2. Determine whether frontier intelligence provides a material advantage.
3. Check available platform capabilities, model selector, effort controls and plan limits.
4. Select the lowest-cost/lowest-effort configuration likely to meet acceptance criteria.
5. Provide a stronger alternative for high-risk failure modes.
6. Record the recommendation and verification date.
7. Re-check before launch if the task is delayed or the platform has changed.

## Hard rules

- Never fabricate model IDs, capabilities, effort levels, pricing, quotas or availability.
- Do not claim that one platform is universally best.
- Do not send sensitive or confidential data to an external platform without user authorization and policy clearance.
- Include file access, terminal/browser permissions, citations, test execution, context-window limits and human review in platform fit.
- If the current catalog cannot be inspected, say so and make a qualified recommendation.
