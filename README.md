<!-- Organization Logo -->
<div align="center">
  <img src="frontend/public/brand/icons/aossie_logo.svg" width="140" alt="AOSSIE logo" />
  &nbsp;&nbsp;&nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="frontend/public/brand/icons/perspective_logo_light.svg" />
    <img src="frontend/public/brand/icons/perspective_logo.svg" width="140" alt="Perspective logo" />
  </picture>
</div>

# Perspective-AI
![Perspective banner](frontend/public/perspective_banner.jpg)

[![Frontend CI](https://github.com/AOSSIE-Org/Perspective/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/AOSSIE-Org/Perspective/actions/workflows/frontend-ci.yml) [![Backend CI](https://github.com/AOSSIE-Org/Perspective/actions/workflows/backend-ci.yml/badge.svg)](https://github.com/AOSSIE-Org/Perspective/actions/workflows/backend-ci.yml) [![Deploy frontend](https://github.com/AOSSIE-Org/Perspective/actions/workflows/deploy-frontend-pages.yml/badge.svg)](https://github.com/AOSSIE-Org/Perspective/actions/workflows/deploy-frontend-pages.yml) [![Deploy backend](https://github.com/AOSSIE-Org/Perspective/actions/workflows/deploy-backend-to-hf.yml/badge.svg)](https://github.com/AOSSIE-Org/Perspective/actions/workflows/deploy-backend-to-hf.yml) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/AOSSIE-Org/Perspective/badge)](https://scorecard.dev/viewer/?uri=github.com/AOSSIE-Org/Perspective)

### Table of Contents
- [Perspective-AI](#perspective-ai)
    - [Table of Contents](#table-of-contents)
  - [System Overview](#system-overview)
    - [High-Level Concept](#high-level-concept)
  - [Architecture Components](#architecture-components)
    - [1. Frontend Layer](#1-frontend-layer)
    - [3. Core Backend](#3-core-backend)
    - [4. AI \& NLP Integration](#4-ai--nlp-integration)
    - [5. Data Storage](#5-data-storage)
  - [Technical Stack](#technical-stack)
    - [Frontend Technologies](#frontend-technologies)
    - [Backend Technologies](#backend-technologies)
    - [AI Integration](#ai-integration)
  - [Core Features](#core-features)
    - [1. Counter-Perspective Generation](#1-counter-perspective-generation)
    - [2. Reasoned Thinking](#2-reasoned-thinking)
    - [3. Updated Facts](#3-updated-facts)
    - [4. Seamless Integration](#4-seamless-integration)
    - [5. Real-Time Analysis](#5-real-time-analysis)
  - [Data Flow \& Security](#data-flow--security)
  - [Setup \& Deployment](#setup--deployment)
    - [Prerequisites](#prerequisites)
    - [Frontend Setup](#frontend-setup)
    - [Backend Setup](#backend-setup)
    - [Backend API Reference](#backend-api-reference)
    - [Testing](#testing)
    - [Building & Deploying the Frontend](#building--deploying-the-frontend)
    - [Code Style \& Architecture](#code-style--architecture)
  - [Architecture Diagram](#architecture-diagram)
  - [Expected Outcomes](#expected-outcomes)
  - [Required Skills](#required-skills)
  - [Contributing](#contributing)

---

## System Overview

Perspective-AI is designed to combat the echo chambers created by personalized content algorithms. It actively curates counterarguments and alternative narratives from credible sources alongside the content you usually see. Whether it’s a news article, blog post, or social media update, Perspective-AI analyzes the existing narrative and presents a balanced, in-depth counter-perspective. This approach not only challenges your current viewpoints but also helps broaden your understanding of complex issues—all in real time.

### High-Level Concept
Imagine having a smart, opinionated friend who isn’t afraid to challenge your beliefs with well-articulated counterpoints—that’s Perspective-AI in a nutshell!

---

## Architecture Components

### 1. Frontend Layer
- **Next.js UI**: A sleek, responsive interface that displays content alongside counter perspectives.

### 3. Core Backend
- **FastAPI Server**: A high-performance API server handling requests, content analysis, and response delivery.
- **Content Analyzer**: Processes incoming articles or posts to identify the dominant narrative.
- **Counter-Narrative Engine**: Uses advanced AI and NLP techniques to generate alternative perspectives and reasoned analyses.

### 4. AI & NLP Integration
- **LLM Service**: Leverages large language models (e.g., OpenAI, custom models) to generate detailed counterarguments.
- **LangChain & Langgraph**: Frameworks to manage chains of reasoning and workflow orchestration for coherent narrative generation.

### 5. Data Storage
- **VectorDB**: A vector database for storing semantic embeddings to efficiently retrieve and compare content.

---

## Technical Stack

### Frontend Technologies
 - **framework**: Next.js
- **styling**: TailwindCSS

### Backend Technologies
  - **framework**: FastAPI
  - **language**: Python
  - **AI & NLP**: LangChain, Langgraph, Prompt Engineering
  - **database**: Any VectorDB


### AI Integration

  - **LLM**: OpenAI, Other NLP Models
  - **processing**:Context-Aware


---

## Core Features

### 1. Counter-Perspective Generation
- **What It Does**: Instantly displays counterarguments to the main narrative.
- **How It Works**: Analyzes content to identify biases and generates alternative viewpoints.


### 2. Reasoned Thinking
- **What It Does**: Breaks down narratives into logical, connected arguments.
- **How It Works**: Uses chain-of-thought prompting and connected fact analysis.

### 3. Updated Facts
- **What It Does**: Provides real-time updates and the latest facts along with counter-narratives.
- **How It Works**: Continuously pulls data from trusted sources and updates the insights.

### 4. Seamless Integration
- **What It Does**: Integrates effortlessly with existing news, blogs, and social media platforms.
- **How It Works**: Uses custom integration modules and API endpoints.

### 5. Real-Time Analysis
- **What It Does**: Generates insights instantly as you browse.
- **How It Works**: Employs real-time processing powered by advanced AI.

---

## Data Flow & Security

```mermaid
sequenceDiagram
    %% Define Participants
    participant U as User
    participant F as Frontend
    participant B as Backend
    participant AI as AI Service
    participant D as Data Storage

    %% Interaction Flow
    U->>F: Request/View Content
    F->>B: Forward Request
    B->>AI: Analyze Content & Generate Counter Perspective
    AI->>B: Return Counter Analysis   
    B->>F: Deliver Results
    F->>U: Display Balanced Insights

    %% Notes for Clarity
    Note over AI: AI generates counter analysis
    Note over B: Backend processes logic
    Note over F: Frontend updates UI
```
---

## Setup & Deployment

### Prerequisites
- **Node.js**: `v22` or higher (matches CI)
- **Python**: `3.13` or higher
- **uv**: Python package manager ([https://docs.astral.sh/uv/](https://docs.astral.sh/uv/))

### Frontend Setup

*Setup environment variables (optional):*
  - copy `frontend/.env.example` to `frontend/.env.local` (git-ignored).
  - `NEXT_PUBLIC_API_URL` points the frontend at a backend (default: the hosted Hugging Face Space, see `frontend/config/api.ts`).
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

```bash
cd frontend
npm install
npm run dev
```
Open [http://localhost:3000](http://localhost:3000) to view the application.

### Backend Setup

*Get HuggingFace Access Token:*
- Go to HuggingFace website and create new access token.
- copy that token

*Install uv:*
- install **uv** from [https://docs.astral.sh/uv/](https://docs.astral.sh/uv/)

**Setup environment variables:**
  - copy `backend/.env.example` to `backend/.env`, or add a `.env` file in the `backend/` directory.
  - add following environment variable in your .env file.
  ```
GROQ_API_KEY= <groq_api_key>
PINECONE_API_KEY = <your_pinecone_API_KEY>
PORT = 8000
SEARCH_KEY = <your_Google_custom_search_engine_API_key>
# Optional: use Keenable Search instead of Google Custom Search (DuckDuckGo stays the fallback)
# SEARCH_PROVIDER=keenable
# KEENABLE_API_KEY=   # optional
  ```

*Run backend:*
```bash
cd backend
uv sync # Creating virtual environment at: .venv
uv run main.py #Runs the backend server
```
The FastAPI backend runs on [http://localhost:8000](http://localhost:8000).

### Backend API Reference

Every backend endpoint (`GET /api/`, `POST /api/bias`, `POST /api/process`, `POST /api/chat`) is documented in [`backend/API.md`](backend/API.md): request and response bodies with examples, error responses, limits and timeouts, and the environment variables the server needs.

### Testing

All new functionality, in the frontend and the backend, must include tests in the automated test suites, and bug fixes should add a test that fails without the fix. Pull requests that add behaviour without tests will not be merged. Pull requests are merged only when the CI checks pass.

Before submitting, run the same checks as CI:

```bash
cd frontend
npm run lint
npx tsc --noEmit
npm run test:coverage   # Vitest; fails below 90% coverage
npm run build           # static export to frontend/out
```

```bash
cd frontend
npm test                # run the Vitest suite once
npm run test:coverage   # with coverage; fails below 90% (same as CI)
```

```bash
cd backend
uv run pytest           # run the backend pytest suite
uv run pytest --cov     # with coverage; fails below 90% (same as CI)
```

Coverage is measured on the whole code base, not a hand-picked list of files. In the frontend it covers every route, component, hook, config module, i18n helper and utility under `app/`, `components/`, `hooks/`, `config/`, `i18n/` and `lib/`; the only exclusions are type declarations and the shadcn/ui primitives that nothing imports, each listed with its reason in [`frontend/vitest.config.mts`](frontend/vitest.config.mts). In the backend it covers `app/` and `main.py` (`[tool.coverage.*]` in [`backend/pyproject.toml`](backend/pyproject.toml)). Both suites fail below 90%.

Tests in [`frontend/tests/`](frontend/tests/) render every page and component with [React Testing Library](https://testing-library.com/react) in jsdom, inside the real English and Hindi message catalogs: the article form and its validation, the analyze flow (with the backend mocked), the results tabs and chat, the navbar (with its legal, support and share links), theme and language switchers, share dialog, support page and the interactive visuals. They also cover the backend API config, SEO metadata, the sitemap, translation-catalog parity and the curated preset topics, and include [fast-check](https://fast-check.dev) property tests (URL validation, active-link and locale-switch paths, bias bands, topic selection, fact rendering, the toast store). Only what jsdom cannot do is mocked (Next.js routing and images, WebGL, `ResizeObserver`); see [`frontend/tests/setup.ts`](frontend/tests/setup.ts). CI ([`frontend-ci.yml`](.github/workflows/frontend-ci.yml)) runs lint, type-check, tests and build on pull requests and pushes to `main` that change `frontend/` or the workflow itself.

Tests in [`backend/tests/`](backend/tests/) cover the URL safety checks and article fetching, the API routes, the LangGraph workflow routing, fact-check claim parsing, LLM reply parsing and vector-store chunking. It also covers article extraction, cleaning and keyword extraction, web search, the full LangGraph pipeline end to end, and [Hypothesis](https://hypothesis.readthedocs.io) property tests (URL safety, chunk IDs, RAG chunking, keyword extraction). Groq, Pinecone, web search and the embedding model are faked, so the suite needs no API keys or network access. CI ([`backend-ci.yml`](.github/workflows/backend-ci.yml)) runs it with coverage on pull requests and pushes to `main` that change `backend/` or the workflow itself.

When writing tests:
- **Frontend:** coverage counts a new page, component, hook or module automatically, so it needs its own tests. When you start using one of the excluded shadcn/ui primitives, remove it from the exclusion list in [`frontend/vitest.config.mts`](frontend/vitest.config.mts) and test it. Render components with React Testing Library inside the real message catalogs (`renderWithIntl` in [`frontend/tests/helpers/intl.tsx`](frontend/tests/helpers/intl.tsx)), assert what the reader sees and can do, and mock only what jsdom cannot do (shared mocks are in [`frontend/tests/setup.ts`](frontend/tests/setup.ts)). Prefer [fast-check](https://fast-check.dev) property tests where the input space is large.
- **Backend:** tests must not need API keys or network access. [`backend/tests/conftest.py`](backend/tests/conftest.py) sets placeholder API keys, fakes Pinecone, the embedding model and NLTK downloads, and blocks DNS lookups and outbound connections; use its fixtures (`fake_chat_client` for Groq, `fake_index` for Pinecone, `resolve_hosts` for DNS) and `monkeypatch` for other external calls. Use [Hypothesis](https://hypothesis.readthedocs.io) property tests where the input space is large.

### Building & Deploying the Frontend

The frontend is a static export (`output: "export"`), so it can be hosted on GitHub Pages:

```bash
cd frontend
npm run build      # writes static HTML to frontend/out
npx serve out      # preview locally
```

[`deploy-frontend-pages.yml`](.github/workflows/deploy-frontend-pages.yml) deploys `frontend/out` to GitHub Pages on pushes to `main` that change `frontend/` or the workflow itself (it can also be run manually). Set the repository variables `NEXT_PUBLIC_SITE_URL` (planned: `https://perspective.aossie.org`) and `NEXT_PUBLIC_API_URL` to override the defaults. The backend is deployed to Hugging Face Spaces by [`deploy-backend-to-hf.yml`](.github/workflows/deploy-backend-to-hf.yml).

### Code Style & Architecture

- **Next.js App Router:** Use React Server Components by default. Use `"use client"` only for interactive stateful components.
- **Design System:** Use semantic CSS variables (`bg-background`, `text-foreground`, `bg-card`). Avoid ad-hoc inline dark classes.
- **Internationalization (i18n):** User-visible strings should be added to catalog files in `frontend/messages/en.json` and `frontend/messages/hi.json`. Use navigation helpers from `frontend/i18n/navigation.ts`.
- **No magic constants:** the backend URL, endpoints and timeouts live in `frontend/config/api.ts`; the site URL and public pages in `frontend/config/site.ts`.
- **Static export:** the frontend is deployed to GitHub Pages as static HTML, so do not add server-only features (`redirects()`, route handlers, cookies, middleware).
- **Zero TODOs Policy:** Ensure all code, documentation, and metadata files contain no remaining `TODO` placeholders.

---


## Architecture Diagram


```mermaid
graph TB
    %% Define Subgraphs with Colors and Text Styles
    subgraph Client Side
        style UI fill:#FFDDC1,stroke:#FF6600,stroke-width:2px,color:#000,font-weight:bold
        UI[Next.js UI]
    end

    subgraph Server Side
        style API fill:#D1E8FF,stroke:#005BBB,stroke-width:2px,color:#000,font-weight:bold
        style Analyzer fill:#D1E8FF,stroke:#005BBB,stroke-width:2px,color:#000,font-weight:bold
        style CNEngine fill:#D1E8FF,stroke:#005BBB,stroke-width:2px,color:#000,font-weight:bold
        style Context fill:#D1E8FF,stroke:#005BBB,stroke-width:2px,color:#000,font-weight:bold
        API[FastAPI Server]
        Analyzer[Content Analyzer]
        CNEngine[Counter-Narrative Engine]
        Context[Context Manager]

    end

    subgraph AI & NLP Layer
        style LLM fill:#E6FFCC,stroke:#66BB66,stroke-width:2px,color:#000,font-weight:bold
        style LangChain fill:#E6FFCC,stroke:#66BB66,stroke-width:2px,color:#000,font-weight:bold
        style Langgraph fill:#E6FFCC,stroke:#66BB66,stroke-width:2px,color:#000,font-weight:bold
        LLM[LLM Service]
        LangChain[LangChain]
        Langgraph[Langgraph]
    end

    subgraph Data Storage
        style VectorDB fill:#FFDDEE,stroke:#CC3366,stroke-width:2px,color:#000,font-weight:bold
        VectorDB[(Vector Database)]
    end

    %% Define Connections with Labels
    style Browser fill:#FFFF99,stroke:#FFAA00,stroke-width:2px,color:#000,font-weight:bold
    Browser -->|User Interaction| UI
    UI -->|Requests| API
    API -->|Process| Analyzer
    Analyzer -->|Analysis| CNEngine
    CNEngine -->|Generates| LLM
    LLM -->|Uses| LangChain
    LLM -->|Uses| Langgraph
    API -->|Manages| Context
    CNEngine -->|Stores| VectorDB
    API -->|Responses| UI

```

---

## Expected Outcomes

- **Less Bias in Narratives**: Break out of echo chambers and question prevailing narratives.
- **Wider Perspectives**: Broaden your understanding of complex issues.
- **Better Discourse**: Enable balanced, informed discussions.
- **Sharper Analysis**: Improve critical thinking by comparing connected facts and counter-facts.

---

## Required Skills

- **Frontend Development**:  Experience with Next.js and modern UI frameworks.
- **Backend Development**: Proficiency in Python and FastAPI.
- **AI & NLP**: Familiarity with LangChain, Langgraph, and prompt engineering techniques.
- **Database Management**: Knowledge of vector databases system.

---

## Contributing

Please follow AOSSIE's [Contribution Guidelines](CONTRIBUTING.md). Every pull request that adds or changes functionality must add or update tests (see [Testing](#testing)), and your commits must adhere to our [Developer Certificate of Origin](DCO.md).

Discuss the project in the [#perspective](https://discord.com/channels/1022871757289422898/1339226574276268144) channel of the [AOSSIE Discord server](https://discord.gg/hjUhu33uAn) (join the server first; the channel link only opens for members).
