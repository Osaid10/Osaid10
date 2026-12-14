<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/header-light.svg" />
  <img width="100%" alt="Osaid Khan Afridi — AI/ML Engineer" src="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/header-dark.svg" />
</picture>

<a href="https://osaid10.github.io"><img src="https://img.shields.io/badge/Portfolio-osaid10.github.io-00E5FF?style=flat-square&logo=githubpages&logoColor=white" /></a>
<a href="https://linkedin.com/in/osaid-khan-afridi"><img src="https://img.shields.io/badge/LinkedIn-osaid--khan--afridi-0A66C2?style=flat-square&logo=linkedin&logoColor=white" /></a>
<a href="mailto:khanosaid22@gmail.com"><img src="https://img.shields.io/badge/Email-khanosaid22-EA4335?style=flat-square&logo=gmail&logoColor=white" /></a>
<a href="https://github.com/Osaid10"><img src="https://img.shields.io/github/followers/Osaid10?style=flat-square&logo=github&label=Follow&color=181717" /></a>

AI/ML Engineer building **agentic AI, computer vision and LLM-powered systems** that run in production — RAG architectures with citations you can check, multi-agent orchestration with human approval gates, and real-time inference. **BS Artificial Intelligence, [GIK Institute](https://giki.edu.pk)**, class of 2026. Most recently **Agentic AI Intern at Mercurial Minds**; before that **AIRLOOP (Datapoint Pvt. Ltd.)**, where a road-defect model I built is still running in production.

<details>
<summary><b>🧠 A little more about me...</b></summary>

<br/>

```python
class Osaid:

    def __init__(self):
        self.name     = "Osaid Khan Afridi"
        self.role     = "AI/ML Engineer"
        self.location = "Islamabad, Pakistan"

        self.code     = ["Python", "TypeScript", "JavaScript", "Solidity"]
        self.ml       = ["PyTorch", "TensorFlow", "scikit-learn",
                         "OpenCV", "MediaPipe", "Hugging Face"]
        self.llm      = ["LangChain", "LangGraph", "Ollama", "MCP",
                         "Groq", "Gemini"]
        self.vectors  = ["ChromaDB", "FAISS", "Pinecone"]
        self.infra    = ["FastAPI", "Docker", "AWS", "PostgreSQL", "CI/CD"]

        self.focus    = [
            "agentic systems that stop and ask a human",
            "RAG with citations you can actually check",
            "building from the primitives — LoRA by hand, no PEFT",
        ]

    def currently(self):
        return {
            "just_wrapped": "agentic AI @ Mercurial Minds (Jul–Sep 2026)",
            "shipped":       "a road-defect CV model @ AIRLOOP — live in production",
            "open_to":       "full-time AI/ML roles — Pakistan & remote",
            "ask_me":        "agents, RAG, fine-tuning, computer vision",
        }
```

</details>

---

### 💼 Experience

**Agentic AI Intern** · Mercurial Minds — *Jul – Sep 2026*
Built an end-to-end recruitment pipeline — a **6-stage LLM chain** over resumes with Pydantic-validated structured output at every step, bias-controlled ranking and evidence-backed recommendations, stopping at **two enforced human checkpoints**.

Also built a resumable web archiver that captured **3,368 pages at 100% coverage** (7,704 files) with an audit tool that *proves* the coverage rather than asserting it, and a **multimodal RAG** over 13,933 text chunks and 4,253 CLIP-indexed images answering from either modality on a local vision model. Chose the speech stack on evidence, not vibes — three TTS backends scored on WER, ROUGE-L and BERTScore (**0.255** vs 0.273 and 0.302).

**AI Intern** · AIRLOOP (Datapoint Pvt. Ltd.) — *Jun – Aug 2025*
Took a computer vision model from prototype to **cloud production deployment** for automated road-condition monitoring, detecting potholes and surface defects from live footage — **~90% detection accuracy across ~100 km of road**, still in active use. Engineered multi-source data pipelines integrating CSV, XML, API and database feeds into unified analytics workflows.

---

### ⚙️ Tech I work with

<img src="https://skillicons.dev/icons?i=python,pytorch,tensorflow,sklearn,opencv,fastapi,docker,aws&theme=dark&perline=8" />
<img src="https://skillicons.dev/icons?i=postgres,sqlite,react,tailwind,ts,nodejs,git,github&theme=dark&perline=8" />

<sub>`LangChain` · `LangGraph` · `Hugging Face` · `MCP` · `Ollama` · `Gemini` · `Groq` · `MediaPipe` · `ChromaDB` · `FAISS` · `Pinecone` · `SQLAlchemy` · `Streamlit`</sub>

---

### 🚀 What I've built

<table>
<tr>
<td width="50%" valign="top">

#### ▸ [employee-onboarding-agent](https://github.com/Osaid10/employee-onboarding-agent)
**Capstone.** Autonomous multi-agent onboarding on LangGraph state machines — monitors **20+ tasks per employee** across HRIS, email and task systems, sending reminders and escalating blockers on its own.

RAG over policy PDFs, FastAPI + Streamlit with MCP tool use. Cut simulated onboarding from **15–20 hours to under 5** per hire.

**30 eval cases gate every push** in CI — scored on faithfulness, relevancy and tool-call accuracy.

<sub>`LangGraph` `Gemini` `ChromaDB` `FastAPI` `MCP` `Docker`</sub>

</td>
<td width="50%" valign="top">

#### ▸ [ai-recruitment-agent](https://github.com/Osaid10/ai-recruitment-agent)
**Built @ Mercurial Minds.** Runs the top of the hiring funnel — parses resumes, ranks candidates, books interviews, writes tailored questions, summarises them.

Ranking runs on **PII-redacted** text; every score must quote its evidence. **It never makes the hiring call** — a human does, at two enforced gates.

<sub>`LangChain` `Groq` `Pydantic` `SQLite` `Streamlit`</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### ▸ [smart-attendance-system](https://github.com/Osaid10/smart-attendance-system)
**Final year project.** Real-time face-recognition attendance off a live IP-camera RTSP feed — MTCNN detection plus deep face embeddings, **~94% recognition accuracy**.

Full-stack: Python AI microservice → Node.js backend → React dashboard, auto-marking attendance and firing email alerts.

<sub>`MTCNN` `FastAPI` `Node.js` `React` `Docker`</sub>

</td>
<td width="50%" valign="top">

#### ▸ [lora-fine-tuning](https://github.com/Osaid10/lora-fine-tuning)
Low-Rank Adaptation implemented by hand for GPT-2 — **no PEFT, no shortcuts**.

Training just **0.33%** of parameters cut WikiText-2 validation perplexity **39%** (59.15 → 36.04). Benchmarked the accuracy/efficiency trade-off across ranks **r = 1 to 32**.

<sub>`PyTorch` `Hugging Face Transformers`</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### ▸ [documind-rag](https://github.com/Osaid10/documind-rag)
Privacy-first multi-document Q&A over PDF, DOCX and text — answers grounded to **exact page-level citations**, no hallucinated sources.

Persistent on-disk vectors, fully local inference with **no external APIs**, Dockerized for one-command deploy.

<sub>`RAG` `ChromaDB` `Sentence Transformers` `Streamlit`</sub>

</td>
<td width="50%" valign="top">

#### ▸ [multi-agent-research-report-team](https://github.com/Osaid10/multi-agent-research-report-team)
A **supervisor-led** LangGraph team — planner, parallel researchers, writer, critic — that turns a topic into a cited report.

Adds a reflection loop and a human-in-the-loop gate, and is **measured against a single-agent baseline** rather than assumed better.

<sub>`LangGraph` `Multi-agent` `HITL` `Eval harness`</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### ▸ [giki-multimodal-rag](https://github.com/Osaid10/giki-multimodal-rag)
**Built @ Mercurial Minds.** Archives an entire university website — **3,368 pages at 100% coverage**, proven by an audit tool — then answers spoken or typed questions over it.

Retrieves text **and** images: 13,933 chunks plus 4,253 CLIP-indexed images in ChromaDB, answered **fully offline** by a local 3B vision model. Voice backend picked on measured WER, not preference.

<sub>`Multimodal RAG` `CLIP` `ChromaDB` `Ollama` `Whisper` `Streamlit`</sub>

</td>
<td width="50%" valign="top">

#### ▸ [voiceassist](https://github.com/Osaid10/voiceassist)
A voice assistant that remembers you between sessions — Whisper STT → local Ollama model → neural TTS, with conversations persisted in SQLite.

Runs entirely on your own machine; nothing spoken leaves it.

<sub>`Whisper` `Ollama` `SQLite` `Neural TTS`</sub>

</td>
</tr>
</table>

<sub>also — [**agentflow-research-engine**](https://github.com/Osaid10/agentflow-research-engine) four local agents whose critic sends any draft under 7/10 back for revision ·
[**n8n-automation-suite**](https://github.com/Osaid10/n8n-automation-suite) three production n8n workflows with retries, dead-letter queues and a global error handler ·
[**xis-object-measurement**](https://github.com/Osaid10/xis-object-measurement) real-world mm measurement from one photo via Mask R-CNN ·
[**supplychain-dapp**](https://github.com/Osaid10/supplychain-dapp) Ethereum supply-chain tracker with ECDSA-signed receipts</sub>

---

### 🏙️ A year of commits, built as a city

<a href="https://osaid10.github.io/Osaid10/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/skyline-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/skyline-light.svg" />
  <img width="100%" alt="Contribution calendar for the last 12 months, drawn as an isometric skyline" src="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/skyline-dark.svg" />
</picture>
</a>

<sub>Every block is a day, and taller means busier. <b><a href="https://osaid10.github.io/Osaid10/">Click the city to explore it in 3D</a></b>:
drag to orbit, hover a tower to light it up, click to send a shockwave through it. Rebuilt nightly from the GitHub API by
[`scripts/render_skyline.py`](scripts/render_skyline.py).</sub>

---

### 📈 By the numbers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/stats-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/stats-light.svg" />
  <img width="100%" alt="Measured results and language split" src="https://raw.githubusercontent.com/Osaid10/Osaid10/main/assets/stats-dark.svg" />
</picture>

<sub>Each figure is reproducible from the repo it names. The language split is
computed from the GitHub API by [`scripts/render_stats.py`](scripts/render_stats.py)
and redrawn weekly — both cards are SVGs committed to this repo rather than
hotlinked, so they never rate-limit or 404.</sub>

---

<sub>📫 Reach me at **khanosaid22@gmail.com** or on [LinkedIn](https://linkedin.com/in/osaid-khan-afridi) — always happy to talk agents, RAG, or anything LLM-shaped.</sub>
