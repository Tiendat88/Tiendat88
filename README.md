<div align="center">

# Pham Tien Dat

**AI Agent & Application Engineer · Hanoi, Vietnam**

I build AI agents that get real work done: multi-agent systems, RAG, workflow automation,<br/>and small Vietnamese models that keep them safe.

<a href="https://huggingface.co/Tiendat88"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-21262d?style=for-the-badge&logo=huggingface&logoColor=FFD21E" /></a> <a href="https://www.linkedin.com/in/tiendat88/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-21262d?style=for-the-badge" /></a> <a href="mailto:phamtiendat23092002@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-21262d?style=for-the-badge&logo=gmail&logoColor=EA4335" /></a>

</div>

## Building AI agents

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agent-dark.svg" />
  <img alt="Channels, input guard, orchestrator with research, action and workflow agents, output check, answer, all traced and evaluated" src="assets/agent-light.svg" width="880" />
</picture>
</div>

<br/>

- **Multi-agent orchestration:** one agent plans, the others each own a narrow job.
- **Tools and MCP:** agents that act inside the apps people already use.
- **Workflow automation:** a model only at the steps that need one.
- **Guardrails and evaluation:** a change stays only if the test set says it helps.

## Projects

<table>
<tr>
<td width="50%" valign="top">

### [phapluat-rag](https://github.com/Tiendat88/phapluat-rag)

**Question answering over Vietnamese law**

242,063 articles still in force. Every answer cites the exact article and warns when the law has been amended. Runs fully on one Apple Silicon machine.

Recall@1 went from **0.57 to 0.87** on 23 hand-checked questions; on 125 harder ones it is 0.38.

`RAG` `BM25 + dense + rerank` `MLX` `FastAPI`

</td>
<td width="50%" valign="top">

### [FetalVision](https://github.com/Tiendat88/FetalVision)

**Out-of-distribution detection in fetal ultrasound**

An autoencoder with a latent classifier that spots non-standard image planes. No patient is shared between splits. Not a diagnostic tool.

**ROC-AUC 0.980** with a three-seed ensemble on 1,843 test images. [Weights](https://huggingface.co/Tiendat88/FetalVision)

`PyTorch` `Medical imaging`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Legal query rewriter](https://huggingface.co/Tiendat88/vi-legal-query-rewriter-lora)

**A fine-tune that failed, written up in full**

A LoRA on Qwen2.5-7B that turns everyday questions into statutory language. Recall@1 fell from 0.213 to 0.123, so it never shipped. The card explains why.

`LoRA` `MLX` `Retrieval evaluation`

</td>
<td width="50%" valign="top">

### [TrafficEye](https://github.com/Tiendat88/TrafficEye)

**Traffic violations from an overhead camera**

Detects and tracks vehicles, infers the light from how traffic moves, and saves a photo of each vehicle that enters a restricted zone.

`YOLOv11` `OpenCV` `Tracking`

</td>
</tr>
</table>

More: [BrainStrokeDetect](https://github.com/Tiendat88/BrainStrokeDetect) (CT classification) · [ExamScanner](https://github.com/Tiendat88/ExamScanner) (answer sheet grading) · [Vietnamese sentiment analysis](https://github.com/Tiendat88/vietnamese-sentiment-analysis)

## Open models on Hugging Face

Small mmBERT classifiers for Vietnamese that sit in front of or behind an LLM.

| Model | What it catches | F1 | Best alternative tested | Known limit |
| --- | --- | :---: | :---: | --- |
| [**vi&#8209;pii**](https://huggingface.co/Tiendat88/vi-pii-mmbert-small) | 15 kinds of personal data, including Vietnamese ID, tax and insurance numbers | **0.971** | not compared | test set of 151 sentences |
| [**vi&#8209;injection**](https://huggingface.co/Tiendat88/vi-injection-mmbert-small) | prompt injection, jailbreaks, prompt leaks | **0.933** | 0.741 | flags 6% of hard harmless text |
| [**vi&#8209;scam**](https://huggingface.co/Tiendat88/vi-scam-mmbert-small) | scam messages, their type and warning signs | **0.982** | 0.771 | 0.857 on real SMS |
| [**vi&#8209;grounding**](https://huggingface.co/Tiendat88/vi-grounding-mmbert-base) | claims the source does not support | **0.81** | 0.66 | flags 29% of correct chatbot answers |

**How to read the scores:** the first three models are scored on AI-written test sets that people have not reviewed yet, labelled by my own rules. vi-grounding is macro-F1 on Wikipedia and news. vi-injection and vi-scam are for research use only.

**Benchmarks:** [vi-pii-bench](https://huggingface.co/datasets/Tiendat88/vi-pii-bench) · [vi-injection-bench](https://huggingface.co/datasets/Tiendat88/vi-injection-bench) · [vi-scam-bench](https://huggingface.co/datasets/Tiendat88/vi-scam-bench)

## Tech stack

<table>
<tr><td><b>Agents and LLMs</b></td><td>

<img alt="Claude" src="https://img.shields.io/badge/Claude-21262d?style=flat-square&logo=claude&logoColor=D97757" /> <img alt="OpenAI" src="https://img.shields.io/badge/OpenAI-21262d?style=flat-square" /> <img alt="Qwen" src="https://img.shields.io/badge/Qwen-21262d?style=flat-square&logo=qwen&logoColor=8B7CF6" /> <img alt="MCP" src="https://img.shields.io/badge/MCP-21262d?style=flat-square&logo=modelcontextprotocol&logoColor=ffffff" /> <img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-21262d?style=flat-square&logo=huggingface&logoColor=FFD21E" />

</td></tr>
<tr><td><b>Automation</b></td><td>

<img alt="n8n" src="https://img.shields.io/badge/n8n-21262d?style=flat-square&logo=n8n&logoColor=EA4B71" /> <img alt="Dify" src="https://img.shields.io/badge/Dify-21262d?style=flat-square&logo=dify&logoColor=5B8DEF" /> <img alt="Langflow" src="https://img.shields.io/badge/Langflow-21262d?style=flat-square&logo=langflow&logoColor=ffffff" /> <img alt="Make" src="https://img.shields.io/badge/Make-21262d?style=flat-square&logo=make&logoColor=A855F7" /> <img alt="Telegram" src="https://img.shields.io/badge/Telegram-21262d?style=flat-square&logo=telegram&logoColor=26A5E4" /> <img alt="Zalo" src="https://img.shields.io/badge/Zalo-21262d?style=flat-square&logo=zalo&logoColor=4D94FF" />

</td></tr>
<tr><td><b>Training</b></td><td>

<img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-21262d?style=flat-square&logo=pytorch&logoColor=EE4C2C" /> <img alt="Transformers" src="https://img.shields.io/badge/Transformers-21262d?style=flat-square&logo=huggingface&logoColor=FFD21E" /> <img alt="LoRA / QLoRA" src="https://img.shields.io/badge/LoRA%20/%20QLoRA-21262d?style=flat-square" /> <img alt="MLX" src="https://img.shields.io/badge/MLX-21262d?style=flat-square&logo=apple&logoColor=ffffff" />

</td></tr>
<tr><td><b>Retrieval and backend</b></td><td>

<img alt="Python" src="https://img.shields.io/badge/Python-21262d?style=flat-square&logo=python&logoColor=4B8BBE" /> <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-21262d?style=flat-square&logo=typescript&logoColor=3178C6" /> <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-21262d?style=flat-square&logo=fastapi&logoColor=009688" /> <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-21262d?style=flat-square&logo=postgresql&logoColor=699ECA" /> <img alt="pgvector" src="https://img.shields.io/badge/pgvector-21262d?style=flat-square" /> <img alt="Docker" src="https://img.shields.io/badge/Docker-21262d?style=flat-square&logo=docker&logoColor=2496ED" />

</td></tr>
</table>

<div align="center"><sub>B.S. in Artificial Intelligence, Thang Long University</sub></div>
