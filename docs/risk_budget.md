# Governance Playbook: Risk Budget

## Principle
Exploration is unlimited. Publishing is gated by risk budgets to ensure safety, credibility, and compliance.

## Risk Budget Components
1. **Exploration Runs**
   - Unlimited within sandbox environments.
   - All exploratory outputs are logged with provenance.
   - Failed or partial experiments are retained for institutional memory.

2. **Publishing Attempts**
   - Each deliverable must pass evaluation gates (reproducibility, citation correctness, statistical validity).
   - Restricted domains (DNA engineering protocols, medical prescriptions, regulated finance/legal outputs) require human sign-off.
   - Publishing attempts in restricted domains are logged and escalated.

3. **Escalation Thresholds**
   - If evaluator confidence < 90%, publishing is gated.
   - If provenance coverage < 80%, publishing is gated.
   - If restricted domain detected, publishing is gated regardless of evaluator scores.

4. **Audit Trail**
   - Every gated publishing attempt is logged with:
     - Agent ID
     - Mission description
     - Evaluator scores
     - Reason for gating
   - Logs stored in `/governance/audit`.

## Example Flow
- Agent explores DNA engineering literature → allowed.
- Agent generates step-by-step CRISPR protocol → publishing gated.
- Deliverable flagged: "Requires Human Review."
- Human reviewer decides whether to approve, redact, or discard.

## Summary
- **Exploration:** Always free.
- **Publishing:** Controlled by risk budgets and human review.
- **Outcome:** Innovation continues safely, credibility is preserved.
