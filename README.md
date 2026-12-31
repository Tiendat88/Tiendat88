<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" /><img alt="Pham Tien Dat, AI engineer in Hanoi. I train models, build search and agents on them, and measure what comes out. The map shows 209 Vietnamese messages inside my vi-scam model, with scams, gambling ads and legitimate messages in separate groups." src="assets/hero-light.svg" width="100%" /></picture>

<div align="center">

<a href="https://huggingface.co/Tiendat88"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-21262d?style=for-the-badge&logo=huggingface&logoColor=FFD21E" /></a> <a href="https://www.linkedin.com/in/tiendat88/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-21262d?style=for-the-badge" /></a> <a href="mailto:phamtiendat23092002@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-21262d?style=for-the-badge&logo=gmail&logoColor=EA4335" /></a>

</div>

## Work

<div align="center">
<a href="https://github.com/Tiendat88/phapluat-rag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/law-dark.svg" /><img alt="phapluat-rag: question answering over 242,063 Vietnamese legal articles. Recall at 1 rises from 0.57 to 0.87 with legal ranking on 23 questions; 0.38 on 125 harder ones." src="assets/law-light.svg" width="416" /></picture></a>
<a href="https://github.com/Tiendat88/FetalVision"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/fetal-dark.svg" /><img alt="FetalVision: flags 92 percent of non-standard fetal ultrasound views. ROC-AUC 0.980 on 1,843 test images. Not a diagnostic tool." src="assets/fetal-light.svg" width="416" /></picture></a>
<a href="https://huggingface.co/Tiendat88/vi-legal-query-rewriter-lora"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/rewriter-dark.svg" /><img alt="Legal query rewriter: validation loss fell from 4.57 to 1.59 while recall at 1 fell from 0.21 to 0.12, so it did not ship." src="assets/rewriter-light.svg" width="416" /></picture></a>
<a href="#work"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/agents-dark.svg" /><img alt="AI agents: a planner hands work to a researcher, an operator and a reviewer. MCP tools, n8n, Dify and Langflow." src="assets/agents-light.svg" width="416" /></picture></a>
</div>

Also: [TrafficEye](https://github.com/Tiendat88/TrafficEye) (traffic violations with YOLO) · [BrainStrokeDetect](https://github.com/Tiendat88/BrainStrokeDetect) (CT classification) · [ExamScanner](https://github.com/Tiendat88/ExamScanner) (answer sheet grading)

## Open models on Hugging Face

Small Vietnamese classifiers that sit in front of or behind an LLM.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/models-dark.svg" /><img alt="F1 of my models against the best alternative tested: vi-pii 0.97, not compared; vi-injection 0.93 against 0.74; vi-scam 0.98 against 0.77, and 0.86 on real SMS; vi-grounding 0.81 against 0.66." src="assets/models-light.svg" width="100%" /></picture>

| Model | Where it falls short |
| --- | --- |
| [**vi-pii**](https://huggingface.co/Tiendat88/vi-pii-mmbert-small) | tested on only 151 sentences ([benchmark](https://huggingface.co/datasets/Tiendat88/vi-pii-bench)) |
| [**vi-injection**](https://huggingface.co/Tiendat88/vi-injection-mmbert-small) | flags 6% of harmless text written to be hard ([benchmark](https://huggingface.co/datasets/Tiendat88/vi-injection-bench)); research use only |
| [**vi-scam**](https://huggingface.co/Tiendat88/vi-scam-mmbert-small) | misses 5 of 62 real scam SMS ([benchmark](https://huggingface.co/datasets/Tiendat88/vi-scam-bench)); research use only |
| [**vi-grounding**](https://huggingface.co/Tiendat88/vi-grounding-mmbert-base) | flags 29% of correct chatbot answers |

The scores for vi-pii, vi-injection and vi-scam come from AI-written test sets that people have not reviewed yet, except where the chart says real SMS. vi-grounding is macro-F1 on Wikipedia and news. The map at the top uses the vi-scam benchmark, drawn by [these scripts](tools).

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
