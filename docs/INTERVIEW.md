# Interview Questions

1. **What problem does RepoBrain solve?** It retrieves relevant source context for repository questions.
2. **Why validate GitHub URLs?** It prevents arbitrary network and filesystem ingestion targets.
3. **Why is repository code never executed?** Imported code is untrusted and may contain malicious behavior.
4. **What does AST parsing provide?** Structural Python function, class and line information.
5. **How does search work?** Token overlap and symbol boosts score source chunks locally.
6. **What is hybrid retrieval?** Combining semantic and exact/keyword signals.
7. **Why use a shallow clone?** It reduces transfer and indexing cost.
8. **How are line citations produced?** Each matched snippet is mapped back to source line numbers.
9. **Why limit file size/count?** To protect memory and ingestion latency.
10. **How would embedding search improve it?** Dense vectors find paraphrased conceptual matches.
11. **Why use FastAPI?** Async APIs, validation and OpenAPI support.
12. **How are repositories isolated?** Repository IDs and per-record chunk stores.
13. **What is the current persistence trade-off?** Memory is fast but lost on restart.
14. **How should PostgreSQL fit?** Store repository metadata, chunks, jobs and conversations.
15. **How should secrets be prevented?** Secret scanning, redaction and deny-before-index policies.
16. **What is indirect prompt injection?** Repository text attempting to alter assistant instructions.
17. **How should it be mitigated?** Untrusted-context formatting and instruction-separated prompts.
18. **Why background indexing?** Cloning and parsing should not block request threads.
19. **How does incremental indexing work?** Track commit IDs and changed files.
20. **How should cache embeddings?** Key chunks by content hash and model version.
21. **What metrics evaluate retrieval?** Recall, precision, MRR and citation relevance.
22. **How does architecture visualization work in production?** Parse imports and symbols into a dependency graph.
23. **Why return token usage?** It supports cost and context-window controls.
24. **How should streaming chat work?** Server-Sent Events or WebSocket token delivery.
25. **How should access control work?** OIDC, repository authorization and short-lived credentials.
26. **What race can occur during reindexing?** Old and new chunks could be mixed.
27. **How prevent it?** Immutable chunk generations and atomic index promotion.
28. **What is an indexing failure trade-off?** Retain the old generation rather than partial new results.
29. **How is the dashboard responsive?** CSS grid and mobile breakpoint styles.
30. **What is the next production step?** Persistent vector retrieval and model-backed response generation.
