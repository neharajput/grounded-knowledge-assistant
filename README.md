# 🛡️ AI Governance & Risk Layer (CiteGuard)

This directory contains the governance engine for the **Grounded Knowledge Assistant**, ensuring all AI responses are safe, grounded, and auditable.

## 🏛️ Governance Framework
Our system operates on a "Policy by Design" principle. We utilize a real-time **Policy Engine** (`rules.json`) that monitors LLM outputs against strict regulatory rails for Healthcare and Legal domains.

### Key Features:
* **Source-Gating**: Restricted to verified datasets (CUAD & WHO).
* **Trust Score Engine**: A mathematical validation of every response.
* **Automated Redaction**: Immediate blocking of PII or speculative advice.

## 📊 The Trust Score Formula
We quantify reliability using the following weighted metric:
**$T = w_r R + w_c C + w_p P + w_f F$**

* **R**: Retrieval Quality from Azure AI Search.
* **C**: Citation Completeness (Source-to-Claim mapping).
* **P**: Policy Compliance (Safety check pass/fail).
* **F**: Document Freshness (Version control).

## 🧪 Responsible AI Integration
Validated using the **Microsoft Responsible AI Toolbox**, specifically performing:
1.  **Error Analysis**: Identifying hallucination cohorts.
2.  **Fairness Assessment**: Ensuring equitable performance across jurisdictions.
3.  **Audit Trail**: Immutable logging of every Trust Score decision.
