# Product context (from the proposal; assumptions are marked)

- Goal: HCPs get self-service answers to unsolicited questions on GMI Oncology websites; fewer support requests.
- Design principle: classify, don't generate. The chatbot routes to approved Docuvera topics and never invents content.
- Release 1 assumptions (to confirm): about 300 topics, English only, anonymous HCPs, EU cloud, no live-agent handoff.
- Architecture: chat widget -> orchestrator -> masking -> intent service + topic store; sync pipeline from Docuvera;
  WORM archive for originals; masked events to Power BI; MLOps retraining with regression gate.
- Open feasibility item: whether Docuvera offers an API or webhook for "Transfer to chatbot". Fallback option: scheduled export plus button-triggered job.
- Team: DM, BA, SA, backend, ML/NLP, frontend, BI, DevOps, test automation, AI quality analyst, security, UX, technical writer.
