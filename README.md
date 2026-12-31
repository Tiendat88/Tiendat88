# Pham Tien Dat

**AI Engineer in Hanoi, Vietnam.** I build RAG systems, LLM agents and small Vietnamese safety models, and I measure whether they work.

[Hugging Face](https://huggingface.co/Tiendat88) · [LinkedIn](https://www.linkedin.com/in/tiendat88/) · [Email](mailto:phamtiendat23092002@gmail.com)

## Selected work

### [rag-base](https://github.com/Tiendat88/rag-base): a RAG base you hand to your coding agent

Hybrid search on Postgres, permissions enforced in SQL, citations checked in code, MCP server. Comes with the design decisions, a catalogue of what goes wrong, and step-by-step skills, so that Claude can extend it for someone who does not code. HyDE, corrective, graph and multimodal RAG are switches, off until a measurement says otherwise.

`Python` `PostgreSQL` `pgvector` `Claude` `MCP`

### [phapluat-rag](https://github.com/Tiendat88/phapluat-rag): question answering over Vietnamese law

242,063 statutory articles still in force, answered with a citation to the exact article and a warning when the law has been amended. Runs entirely on one Apple Silicon machine with a 35B mixture-of-experts model.

- Split along the legal hierarchy instead of token windows: 220 of 220 articles of the Labour Code and 426 of 426 of the Penal Code parsed.
- Ranking by legal authority on top of the reranker moved recall@1 from 0.57 to 0.87 on 23 hand-checked questions. On a harder set of 125 questions with noisy labels it is 0.38, and the README explains why.

`Python` `MLX` `BM25 + dense + rerank` `FastAPI`

### Vietnamese guardrail models

Small mmBERT classifiers that sit in front of or behind an LLM. Each model card states where it fails.

| Model | Finds | Measured |
| --- | --- | --- |
| [vi-pii](https://huggingface.co/Tiendat88/vi-pii-mmbert-small) | personal data, including Vietnamese ID, tax and insurance numbers | F1 0.971 on an AI-written test set |
| [vi&#8209;injection](https://huggingface.co/Tiendat88/vi-injection-mmbert-small) | prompt injection and jailbreaks | 115 of 120 unseen attacks caught, 10 of 167 hard benign texts wrongly flagged |
| [vi-scam](https://huggingface.co/Tiendat88/vi-scam-mmbert-small) | scam messages and their type | F1 0.857 on real SMS, experimental |
| [vi&#8209;grounding](https://huggingface.co/Tiendat88/vi-grounding-mmbert-base) | claims the source does not support | works on news and encyclopedic text, not yet on chatbot answers |

Test sets for [PII](https://huggingface.co/datasets/Tiendat88/vi-pii-bench), [injection](https://huggingface.co/datasets/Tiendat88/vi-injection-bench) and [scam](https://huggingface.co/datasets/Tiendat88/vi-scam-bench) are public. They are AI-written for the most part and not yet reviewed by people.

### [FetalVision](https://github.com/Tiendat88/FetalVision): out-of-distribution detection in fetal ultrasound

An autoencoder with a latent classifier that recognises non-standard image planes. ROC-AUC 0.980 with a three-seed ensemble on 1,843 test images from 269 patients, with no patient shared between splits. Not a diagnostic tool.

`PyTorch` `Medical imaging`

## How I work

- **Evaluation before optimisation.** I fine-tuned a [query rewriter](https://huggingface.co/Tiendat88/vi-legal-query-rewriter-lora) whose training loss fell by two thirds while recall@1 dropped by 42%. It never shipped, and the write-up is public.
- **Code for what code can check.** Counts, citations, numbers and permissions do not belong in a prompt.
- **Limits are part of the result.** A number without its test set and its failures is not a result.

## Tools

| Area | What I use |
| --- | --- |
| **LLM and agents** | Claude, OpenAI, Qwen, MCP, tool use, prompt and eval design |
| **Retrieval** | pgvector, BM25, cross-encoder reranking, structure-aware parsing |
| **Training** | PyTorch, Transformers, LoRA / QLoRA, MLX |
| **Backend** | Python, TypeScript, FastAPI, PostgreSQL, Docker |
| **Automation** | n8n, Dify, Langflow |

B.S. in Artificial Intelligence, Thang Long University.

Earlier projects: [TrafficEye](https://github.com/Tiendat88/TrafficEye) (traffic violations with YOLO), [ExamScanner](https://github.com/Tiendat88/ExamScanner) (answer sheet grading with OpenCV), [Vietnamese sentiment analysis](https://github.com/Tiendat88/vietnamese-sentiment-analysis).
