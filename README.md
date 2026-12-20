<a href="https://github.com/sivakumar-mahalingam/">
  <img src="images/header.png" alt="Sivakumar Mahalingam" width="100%" />
</a>

<h3 align="center">Data &amp; Cloud Architect &nbsp;|&nbsp; Data Platforms &nbsp;|&nbsp; LLM Systems &nbsp;|&nbsp; Open Source</h3>

<p align="center">
  I design data platforms that survive production, and build the AI systems that sit on top of them.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/sivakumar-mahalingam/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://medium.com/@sivakumar-mahalingam/"><img src="https://img.shields.io/badge/Medium-Articles-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium" /></a>
  <a href="https://pypi.org/user/sivakumar-mahalingam/"><img src="https://img.shields.io/badge/PyPI-Packages-3775A9?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI" /></a>
  <img src="https://komarev.com/ghpvc/?username=sivakumar-mahalingam&label=Profile%20Views&color=0e75b6&style=for-the-badge" alt="Profile views" />
</p>

---

## What I Work On

<table>
  <tr>
    <th width="33%">Data Platforms</th>
    <th width="33%">Cloud Architecture</th>
    <th width="33%">Applied AI</th>
  </tr>
  <tr valign="top">
    <td>
      Ingestion, CDC and streaming pipelines<br/>
      Lakehouse and warehouse design<br/>
      Catalogs, lineage and data governance
    </td>
    <td>
      Solution architecture on AWS and Azure<br/>
      Security, cost and reliability trade-offs<br/>
      Enterprise architecture (TOGAF)
    </td>
    <td>
      LLM and agentic applications<br/>
      Retrieval and document AI<br/>
      Lightweight inference with ONNX
    </td>
  </tr>
</table>

## How I Build

```mermaid
flowchart LR
    subgraph S[Sources]
        A1[(OLTP / ERP)]
        A2[Events & APIs]
        A3[Documents]
    end
    subgraph I[Ingestion]
        B1[CDC]
        B2[Streaming]
        B3[Batch]
    end
    subgraph L[Lakehouse]
        C1[Raw]
        C2[Curated]
        C3[Serving]
    end
    subgraph G[Governance]
        D1[Catalog & Lineage]
        D2[Quality & Contracts]
    end
    subgraph AI[AI Layer]
        E1[Feature & Vector Stores]
        E2[LLM / Agents]
    end
    A1 --> B1
    A2 --> B2
    A3 --> B3
    B1 & B2 & B3 --> C1 --> C2 --> C3
    C2 -.-> D1
    C2 -.-> D2
    C3 --> E1 --> E2 --> F[Apps, APIs & BI]
    C3 --> F

    classDef src fill:#1f2937,stroke:#60a5fa,color:#e5e7eb
    classDef ing fill:#0b3b5c,stroke:#38bdf8,color:#e0f2fe
    classDef lake fill:#0f3d2e,stroke:#34d399,color:#d1fae5
    classDef gov fill:#3b2f0b,stroke:#fbbf24,color:#fef3c7
    classDef ai fill:#3b0b3b,stroke:#e879f9,color:#fae8ff
    classDef out fill:#111827,stroke:#f472b6,color:#fce7f3
    class A1,A2,A3 src
    class B1,B2,B3 ing
    class C1,C2,C3 lake
    class D1,D2 gov
    class E1,E2 ai
    class F out
```

## Tech Stack

<table>
  <tr>
    <td><b>Languages</b></td>
    <td>
      <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
      <img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java" />
      <img src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white" alt="Rust" />
      <img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
      <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter" />
    </td>
  </tr>
  <tr>
    <td><b>Cloud</b></td>
    <td>
      <img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white" alt="AWS" />
      <img src="https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white" alt="Azure" />
    </td>
  </tr>
  <tr>
    <td><b>Data</b></td>
    <td>
      <img src="https://img.shields.io/badge/Apache%20Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white" alt="Apache Spark" />
      <img src="https://img.shields.io/badge/Hadoop-66CCFF?style=for-the-badge&logo=apachehadoop&logoColor=black" alt="Hadoop" />
    </td>
  </tr>
  <tr>
    <td><b>AI / ML</b></td>
    <td>
      <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
      <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
      <img src="https://img.shields.io/badge/ONNX-005CED?style=for-the-badge&logo=onnx&logoColor=white" alt="ONNX" />
    </td>
  </tr>
</table>

## Featured Open Source

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://github.com/sivakumar-mahalingam/fastmrz"><img src="projects/fastmrz.png" alt="FastMRZ" height="44" /></a>
      <p>Passport, ID and visa MRZ reader. OpenCV detection, bundled ONNX model, ICAO 9303 validation. No Tesseract, no GPU.</p>
      <a href="https://pypi.org/project/fastmrz/"><img src="https://img.shields.io/pypi/v/fastmrz?style=flat-square&color=blue&label=pypi" alt="PyPI" /></a>
      <a href="https://pypistats.org/packages/fastmrz"><img src="https://static.pepy.tech/badge/fastmrz" alt="Downloads" /></a>
      <a href="https://fastmrz.readthedocs.io/en/latest/"><img src="https://img.shields.io/readthedocs/fastmrz?style=flat-square" alt="Docs" /></a>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://github.com/sivakumar-mahalingam/country-db"><img src="projects/country-db.png" alt="country-db" height="44" /></a>
      <p>Country reference dataset for Python: ISO 3166, ISD and currency codes in one package.</p>
      <a href="https://pypi.org/project/country-db/"><img src="https://img.shields.io/pypi/v/country-db?style=flat-square&color=blue&label=pypi" alt="PyPI" /></a>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://github.com/sivakumar-mahalingam/the-data-engineer-handbook"><img src="projects/the-data-engineer-handbook.png" alt="The Data Engineer Handbook" height="44" /></a>
      <p>Curated field guide for data engineers: versioning, catalogs, CDC platforms and reading list.</p>
      <a href="https://github.com/sivakumar-mahalingam/the-data-engineer-handbook"><img src="https://img.shields.io/github/stars/sivakumar-mahalingam/the-data-engineer-handbook?style=flat-square&label=stars" alt="Stars" /></a>
    </td>
  </tr>
</table>

## Engineering Principles

| Principle | In practice |
|---|---|
| Design for failure | Idempotent pipelines, replayable sources, explicit retries |
| Contracts over coupling | Schemas and data contracts between producers and consumers |
| Boring in production | Proven components on the critical path, experiments at the edges |
| Measure, then optimize | Cost, latency and quality are tracked before they are tuned |

## Certifications

| Area | Certifications |
|---|---|
| **AWS** | Solutions Architect - Professional, Solutions Architect - Associate, Developer - Associate |
| **Azure** | Solutions Architect Expert, Azure Fundamentals, Azure Data Fundamentals |
| **Enterprise Architecture** | TOGAF Certified (The Open Group) |
| **Data** | MIT Data Architect, Stanford SQL |
| **Process** | Lean Six Sigma Green Belt (LSSGB) |
| **Domain** | Healthcare Management (AHM 250), Banking Products and Services (CFI) |

## GitHub Stats

<p align="center">
  <img src="profile-summary-card-output/transparent/0-profile-details.svg" alt="Contribution summary" width="100%" />
</p>
<p align="center">
  <img src="profile-summary-card-output/transparent/3-stats.svg" alt="GitHub stats" width="49%" />
  <img src="profile-summary-card-output/transparent/2-most-commit-language.svg" alt="Top languages by commit" width="49%" />
</p>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="profile-snake/snake-dark.svg" />
    <img src="profile-snake/snake-light.svg" alt="Contribution graph animation" width="100%" />
  </picture>
</p>
