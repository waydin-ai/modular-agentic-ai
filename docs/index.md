# Project Documentation Index

Welcome to the meta-agent project documentation.  
This index provides a single entry point into all major documentation packs: architecture, agents, playbooks, governance, and changelogs.

---

## 1. Architecture
- [System Overview](architecture/system_overview.md)
- [Data Flow Diagram](architecture/data_flow_diagram.md)
- [Dependency Map](architecture/dependency_map.md)

---

## 2. Agents
- [Research Agent](agents/research_agent.md)
- [Analysis Agent](agents/analysis_agent.md)
- [Portfolio Agent](agents/portfolio_agent.md)
- Future Agents:
  - Simulation Agent (to be added)
  - Engineering Agent (to be added)

---

## 3. Playbooks
- [How to Run a Workflow](playbooks/how_to_run_workflow.md)
- [How to Add an Algorithm](playbooks/how_to_add_algorithm.md)
- [How to Spawn a New Agent](playbooks/how_to_spawn_agent.md)
- [How to Add a Simulation Agent](playbooks/how_to_add_simulation_agent.md)
- [How to Upgrade Evaluators](playbooks/how_to_upgrade_evaluators.md)

---

## 4. Governance
- [Governance Overview](governance/overview.md)
- [Publishing Gate Rules](governance/publishing_gate.md)
- [Governance Flow Diagram](governance/publishing_gate_diagram.md)
- [Risk Budget Playbook](governance/risk_budget.md)
- [Governance Changelog](governance/CHANGELOG.md)

---

## 5. Testing & QA
- Input validation tests → `/tests/test_input_validation.py`
- Output evaluation tests → `/tests/test_output_evaluation.py`
- Agent benchmark tests → `/tests/test_agent_benchmarks.py`

---

## 6. Change Logs
- [Governance Changelog](governance/CHANGELOG.md)
- System-wide changelog → `/CHANGELOG.md`

---

## 7. Contribution Guidelines
- Update documentation with every new agent, algorithm, or evaluator.
- Ensure playbooks reflect current workflows.
- Log governance decisions in the changelog.
- Maintain provenance and reproducibility in all deliverables.

---

## Summary
This index ensures:
- **Scalability:** Easy to add new docs as the system grows.
- **Transparency:** Contributors can see architecture, agents, playbooks, and governance at a glance.
- **Resilience:** Institutional memory is preserved for future scaling and upgrades.
