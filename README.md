<div align="center">

<img src="assets/hero-banner.jpg" alt="Roll Camera Action — cinematic AI visual production director, featuring a camera aperture, clapperboard, filmstrip and editing suite" width="100%">

# Roll Camera Action

**An adaptive AI visual production director — from the first spark to the final frame.**

Turn a creative brief into a clear production plan, model-aware prompts, continuity controls and quality-checked delivery.

<p>
  <a href="https://github.com/itzmoksh01/roll-camera-action/archive/refs/heads/main.zip"><img src="https://img.shields.io/badge/GET%20THE%20PROJECT-Source%20ZIP-111827?style=for-the-badge&logo=github&logoColor=white" alt="Download source ZIP"></a>
  <a href="https://github.com/itzmoksh01/roll-camera-action/releases"><img src="https://img.shields.io/badge/VIEW-SKILL%20RELEASES-6d5dfc?style=for-the-badge&logo=github" alt="Browse skill bundle releases"></a>
  <a href="https://github.com/itzmoksh01/roll-camera-action"><img src="https://img.shields.io/badge/EXPLORE-GitHub-202a38?style=for-the-badge&logo=github" alt="GitHub repository"></a>
  <a href="https://github.com/itzmoksh01/roll-camera-action/blob/main/LICENSE"><img src="https://img.shields.io/badge/LICENSE-MIT-0f766e?style=for-the-badge" alt="MIT License"></a>
  <a href="https://github.com/itzmoksh01/roll-camera-action/actions/workflows/validate.yml"><img src="https://img.shields.io/github/actions/workflow/status/itzmoksh01/roll-camera-action/validate.yml?branch=main&style=for-the-badge&label=checks" alt="Validation workflow"></a>
</p>

<p>
  <strong>IMAGE</strong> &nbsp;·&nbsp; <strong>EDIT</strong> &nbsp;·&nbsp; <strong>FILM</strong> &nbsp;·&nbsp; <strong>MOTION</strong> &nbsp;·&nbsp; <strong>CONTINUITY</strong> &nbsp;·&nbsp; <strong>QA</strong>
</p>

<table>
  <tr>
    <td align="center" width="33%"><strong>01 · DIRECT</strong><br><sub>Understand the brief. Shape the vision.</sub></td>
    <td align="center" width="33%"><strong>02 · PRODUCE</strong><br><sub>Plan only the assets and steps you need.</sub></td>
    <td align="center" width="33%"><strong>03 · REFINE</strong><br><sub>Protect continuity. Inspect every result.</sub></td>
  </tr>
</table>

<p>
  <a href="#-quick-install">Quick install</a> &nbsp;·&nbsp;
  <a href="#-what-it-does">Capabilities</a> &nbsp;·&nbsp;
  <a href="#-the-directors-workflow">Workflow</a> &nbsp;·&nbsp;
  <a href="#-documentation">Documentation</a> &nbsp;·&nbsp;
  <a href="#-contributing">Contribute</a>
</p>

<sub>Open-source Agent Skill · v3.0.2 · No API key required by the skill itself</sub>

</div>

---

## The idea

Most prompt collections tell an AI *what words to write*. **Roll Camera Action** gives an AI agent a director's operating system: understand the brief, choose the right workflow, plan only the assets that matter, adapt to the selected models, and inspect the result against clear acceptance criteria.

Give it a rough idea, a photograph, a product image, a logo, a storyboard, an existing clip, a brand website, or a combination of references. It routes the task, identifies what the production actually needs, plans the creative direction, adapts prompts to the models you select, manages continuity, anticipates generation risks, and evaluates the result.

It does **not** force every project into the same workflow. A one-image edit stays simple. A multi-shot brand film can use the full production pipeline.

> **Think like a director. Plan like a production team. Prompt for the selected model. Inspect like a quality supervisor.**

## 🎛️ Interactive Director's Console

**Pick a creative mission below.** Expand a panel to see how Roll Camera Action routes that kind of work, what it protects, and a starter brief you can give your AI agent. These native GitHub panels work directly inside the README—no external app or JavaScript required.

<p align="center">
  <img src="assets/directors-console.svg" alt="Roll Camera Action Director's Console: image lab, film stage, brand studio and QA control" width="100%">
</p>

<details>
<summary>🖼️ <strong>MISSION 01 — IMAGE LAB</strong> · Create, edit or restore a still image</summary>

**Director route**

`Understand the image goal → lock what must not change → plan composition and light → write the selected model's prompt → inspect the result`

- **Create:** subject, framing, lens feel, lighting, materials, environment and style.
- **Edit:** define exact change boundaries and protected regions; preserve everything outside the edit.
- **Restore:** prioritize identity and source-photo fidelity over aggressive enhancement.

**Starter brief**

```text
MISSION: IMAGE
TASK: [create / edit / restore]
REFERENCE: [attach image or describe the idea]
LOCKED DETAILS: [identity, face, pose, text, logo, background, etc.]
IMAGE MODEL: [exact model / RECOMMEND ONE / NOT NEEDED]
PLATFORM: [tool or interface]
OUTPUT: [aspect ratio, dimensions, intended use]
```

**Quality gate:** identity and protected details remain faithful; no unwanted additions, distortions or invented text.

</details>

<details>
<summary>🎬 <strong>MISSION 02 — FILM STAGE</strong> · Build a cinematic video or motion sequence</summary>

**Director route**

`Define the story beat → select video model and platform → design only needed references → map shots and timing → specify camera + physical action → generate → continuity QA`

- Separate **camera movement** from **subject movement**.
- Describe physical actions from their starting state through their completed end state.
- Keep shot durations, transitions and total runtime mathematically consistent.
- Track character, wardrobe, props, geography, screen direction and lighting across shots.

**Starter brief**

```text
MISSION: VIDEO
CONCEPT: [one-sentence idea]
FORMAT: [text-to-video / image-to-video / video-to-video / extension]
VIDEO MODEL: [exact model / RECOMMEND ONE / NOT NEEDED]
IMAGE MODEL: [exact model / RECOMMEND ONE / NOT NEEDED]
PLATFORM: [tool or interface]
DURATION + ASPECT: [e.g. 20 seconds, 16:9]
REFERENCES + CONTINUITY LOCKS: [attach/list]
AUDIO: [dialogue / ambience / music / none]
```

**Quality gate:** motion is physically coherent, timing works, references remain consistent, and critical frames meet the brief.

</details>

<details>
<summary>💎 <strong>MISSION 03 — BRAND STUDIO</strong> · Product commercial, logo reveal or campaign</summary>

**Director route**

`Identify brand truth → lock product/logo geometry and copy → define art direction → plan hero assets and shots → generate → composite exact brand elements → delivery QA`

- Protect product shape, packaging, labels, proportions and material identity.
- Preserve supplied logo artwork; do not ask a generative model to redraw critical brand marks or exact copy.
- Build a shared visual direction across campaign assets and aspect ratios.

**Starter brief**

```text
MISSION: BRAND / PRODUCT
BRAND + PRODUCT: [name and source]
GOAL + AUDIENCE: [campaign objective]
LOCKED BRAND ELEMENTS: [logo, label, colours, product geometry, wording]
IMAGE MODEL: [exact model / RECOMMEND ONE / NOT NEEDED]
VIDEO MODEL: [exact model / RECOMMEND ONE / NOT NEEDED]
PLATFORM: [tool or interface]
DELIVERABLES: [reel, hero image, ad variants, logo reveal, etc.]
```

**Quality gate:** product and logo fidelity, readable approved copy, consistent art direction, and correct final formats.

</details>

<details>
<summary>🧭 <strong>MISSION 04 — CONTINUITY & QA CONTROL</strong> · Diagnose, extend or refine existing media</summary>

**Director route**

`Inspect source media → identify the exact defect or continuation point → establish reference hierarchy → preserve what works → revise the highest-impact failure → re-check acceptance criteria`

- Treat the supplied source as the authority for details it already establishes.
- Track reference IDs, character/prop states, camera axis, geography and lighting.
- Label requirements as **locked**, **given**, **director decisions** or **open blockers**.
- Never claim a requirement passed if it was not actually inspected.

**Starter brief**

```text
MISSION: CONTINUITY / QA
SOURCE: [attach image/video or provide project context]
TASK: [extend / repair / compare / quality review]
MUST PRESERVE: [list]
KNOWN DEFECTS: [list or ask for diagnosis]
TARGET MODEL + PLATFORM: [exact selection or recommendation]
ACCEPTANCE CRITERIA: [what a successful result must satisfy]
```

**Quality gate:** critical identity, product, logo, preservation, runtime and format failures cannot be hidden by an average score.

</details>

<details>
<summary>⚙️ <strong>HOW THE DIRECTOR THINKS</strong> · See the adaptive production loop</summary>

```mermaid
flowchart LR
    A[Your idea or media] --> B{What is the task?}
    B -->|Still image| C[Image workflow]
    B -->|Moving image| D[Film workflow]
    B -->|Brand / product| E[Brand workflow]
    B -->|Existing media| F[Continuity + QA]
    C --> G[Model-aware direction]
    D --> G
    E --> G
    F --> G
    G --> H[Generate / edit]
    H --> I[Inspect against acceptance criteria]
    I -->|Pass| J[Finish + deliver]
    I -->|Revise| G
```

The skill adapts the depth to the job: a simple edit stays lean; a multi-shot campaign can use the full production system. It does not require every asset or stage for every task.

</details>

---

## ✦ Quick install

### Recommended — install to your supported AI agents

Requires **Node.js 22.20+** and npm (check the CLI's current [requirements](https://github.com/vercel-labs/skills)). Then run:

```bash
npx skills add itzmoksh01/roll-camera-action --all -g -y
```

This uses the open-source `skills` CLI to install the skill globally for supported agents it detects. You can choose a narrower agent target instead of `--all`. See the [CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for current agent names, options, and runtime requirements.

<details>
<summary><strong>Install for one specific agent</strong></summary>

```bash
# Claude Code
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a claude-code -y

# Codex
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a codex -y

# Cursor
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a cursor -y

# OpenCode
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a opencode -y
```

Agent identifiers and support can change. Confirm them in the current CLI documentation.

</details>

<details>
<summary><strong>Download and install manually</strong></summary>

1. Click **Download ZIP** at the top of this page.
2. Extract the archive.
3. Keep `SKILL.md`, `references/`, `templates/`, `examples/`, `scripts/`, `evals/`, and `agents/` together in one skill folder.
4. Copy that entire folder into the skill directory used by your agent.
5. Start a fresh agent session and ask it to use `roll-camera-action`.

Do not copy only `SKILL.md`: specialist instructions and templates are loaded from the supporting folders.

</details>

<details>
<summary><strong>Use with ChatGPT Skills (where available)</strong></summary>

1. Download the repository ZIP or a dedicated skill bundle from Releases.
2. In a ChatGPT surface/workspace that supports Skills upload, open **Skills → Create → Upload from your computer**.
3. Upload the skill bundle and review it before installing.

Skills availability and sharing depend on the ChatGPT product, workspace settings, and administrator controls. See the [OpenAI Skills Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

</details>

<details>
<summary><strong>Use with the OpenAI Skills API</strong></summary>

The skill follows the portable Agent Skills folder pattern. The OpenAI Skills API accepts a ZIP containing one top-level skill folder with `SKILL.md` and its supporting resources. See the [official OpenAI Skills guide](https://developers.openai.com/api/docs/guides/tools-skills).

</details>

## ✦ What it does

| Production task | What the director handles |
|---|---|
| **Image creation** | Concept, subject, composition, light, material, style and model-specific prompt |
| **Image editing** | Strict/controlled edit boundaries, protected regions, blending and preservation |
| **Photo restoration** | Identity-first restoration, conservative detail recovery and artifact control |
| **Text-to-video** | Story beats, shot timing, camera, physical action, environment and audio |
| **Image-to-video** | Static/moving elements, motion path, camera move and end state |
| **Video extension** | Last-state continuity, camera axis, wardrobe, lighting and temporal flow |
| **3D motion graphics** | Logo integrity, dimensional design, motion easing, reveal and final hold |
| **Product films** | Geometry, materials, labels, packaging and feature accuracy |
| **Hybrid campaigns** | Shared art direction, assets, continuity and delivery matrix |
| **Quality review** | Risk prediction, weighted QA, critical gates and targeted revisions |

## ✦ The director's workflow

```mermaid
flowchart TD
    A["Raw idea + supplied media"] --> B["Understand & classify the task"]
    B --> C["Confirm image/video models + platform"]
    C --> D["Create brief & creative direction"]
    D --> E["Select only necessary assets"]
    E --> F["Preflight references & technical limits"]
    F --> G["Storyboard / composition / continuity"]
    G --> H["Model-specific prompts"]
    H --> I["Generate with selected tools"]
    I --> J["Inspect output & run QA gates"]
    J --> K{"Meets acceptance criteria?"}
    K -- Yes --> L["Finish & deliver"]
    K -- No --> M["Diagnose highest-impact defect"]
    M --> N["Revise only the failed part"]
    N --> I
```

### Three production modes

- **Quick** — one clear prompt and only essential settings for straightforward tasks.
- **Professional** — creative concept, asset plan, model-specific prompts, workflow and QA.
- **AAA Production** — research, art direction, continuity, storyboards where useful, risk register, finishing and formal acceptance checks.

"AAA" describes the ambition and depth of the workflow, not an external certification or guaranteed output.

## ✦ Built for adaptive decisions

The skill does not blindly create character sheets, location plates, or storyboards.

| Your input | The director's likely decision |
|---|---|
| One portrait to restore | Preservation-first image workflow; no video assets |
| Real office + character film | Original location truth; character reference only if needed |
| Product photo advertisement | Product reference hierarchy; no irrelevant character sheet |
| Abstract technology logo reveal | Original logo + motion-graphics plan; composite exact text if needed |
| Fantasy environment | Invent a coherent fictional world; no real-location photo required |
| Existing clip to continue | Inspect the ending and maintain temporal continuity |
| Simple image idea | Direct image prompt; no unnecessary production paperwork |

## ✦ Model-explicit by design

The skill never silently assumes a model from a previous project.

You choose:

- **Image model** — exact model, `NOT NEEDED`, or ask the agent to recommend one.
- **Video model** — exact model, `NOT NEEDED`, or ask the agent to recommend one.
- **Platform** — the tool/interface you intend to use.

The agent then adapts prompts and settings to the selected model's current capabilities. It should verify volatile limits and distinguish documented capabilities from assumptions.

## ✦ Project structure

```text
roll-camera-action/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/              # 11 specialist production playbooks
├── templates/               # 8 reusable creative/production templates
├── examples/                # 5 worked scenarios
├── evals/
│   ├── cases.json           # 10 behavioural evaluation cases
│   └── evaluation-guide.md
├── scripts/
│   ├── inspect_media.py     # Bounded-read media metadata preflight
│   ├── package_skill.py     # Build a portable skill ZIP
│   ├── publish_to_github.ps1 # Safe existing-repository publisher
│   ├── publish_to_github.sh # Bash publisher
│   ├── validate_skill.py    # Structure, links and asset checks
│   └── validate_evals.py    # Evaluation-suite checks
├── tests/
│   └── test_media_preflight.py
├── assets/
│   ├── hero-banner.jpg      # Cinematic README hero artwork
│   ├── directors-console.svg # Interactive README mission-console artwork
│   └── banner.svg           # Alternate project banner
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
└── docs/
    ├── INSTALLATION.md
    ├── PUBLISHING.md
    ├── REPOSITORY_METADATA.md
    └── REPOSITORY_QA.md
```

## ✦ Documentation

| Document | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | Main director entrypoint and routing instructions |
| [`references/`](references/) | Specialist playbooks loaded only when relevant |
| [`templates/`](templates/) | Copy-ready image, edit, video, storyboard and QA structures |
| [`examples/`](examples/) | Photo restoration, logo reveal, product commercial, real location, fantasy |
| [`evals/`](evals/) | Ten test scenarios and the evaluation protocol |
| [`docs/INSTALLATION.md`](docs/INSTALLATION.md) | Agent setup, manual setup and troubleshooting |
| [`docs/PUBLISHING.md`](docs/PUBLISHING.md) | Publish the public repo and create the first release |
| [`docs/REPOSITORY_QA.md`](docs/REPOSITORY_QA.md) | Packaging checks and validation limitations |
| [`docs/REPOSITORY_METADATA.md`](docs/REPOSITORY_METADATA.md) | Canonical repository identity and release metadata |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |

### Media preflight utility

The optional media inspector reads PNG, GIF, BMP and JPEG image headers with bounded reads. When `ffprobe` is installed, it can inspect supported video/audio containers and stream metadata. It does not modify the source file; unsupported image formats may require conversion or a separate metadata tool.

```bash
python scripts/inspect_media.py path/to/reference.png
```

Compare against confirmed platform limits:

```bash
python scripts/inspect_media.py path/to/logo.png --min-aspect 0.4 --max-aspect 2.5 --max-mb 30
```

The limits in that example are illustrative; use the values documented by your selected model/platform.


## ✦ Publish this project to your GitHub account

The public repository is **[github.com/itzmoksh01/roll-camera-action](https://github.com/itzmoksh01/roll-camera-action)**. The included publisher targets this existing repository; it does not create a second repository.

1. Install [Git for Windows](https://git-scm.com/downloads). For predictable account selection, also install [GitHub CLI](https://cli.github.com/).
2. Authenticate as the repository owner before publishing:

   ```powershell
   gh auth login --hostname github.com --git-protocol https --web
   gh auth status --hostname github.com
   gh auth setup-git --hostname github.com
   ```

   Confirm the active account is `itzmoksh01`. Also check that `git config user.email` is an email verified on that same GitHub account; push authentication and commit attribution are separate. See [GitHub's commit email guidance](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address).
3. Extract the project ZIP and open PowerShell in the `roll-camera-action` folder—the folder containing `SKILL.md`, `README.md`, and `scripts/`.
4. Run:

   ```powershell
   Set-ExecutionPolicy -Scope Process Bypass
   .\scripts\publish_to_github.ps1
   ```

The script targets the existing public repository, verifies the remote URL and (when GitHub CLI is installed) checks that the authenticated account is `itzmoksh01`. It stages and commits changes, fetches `main`, merges without opening an editor, and pushes without force. It never creates a duplicate repository or replaces an unexpected remote.

For later README or skill updates in an already-published local checkout, the simplest flow is `git add -A`, `git commit -m "describe the update"`, and `git push origin main`. See [docs/PUBLISHING.md](docs/PUBLISHING.md) for authentication, first-push, update, and recovery steps.

Public means the committed source, documentation, and history are visible to everyone. Review the files and license before publishing.

## ✦ Quality system

The skill includes a project-adaptive weighted QA rubric and critical-failure gates.

Critical identity, logo, product, preservation, runtime, or format failures cannot be hidden by a high aggregate score. It distinguishes `PASS`, `FAIL`, `NOT APPLICABLE`, and `UNVERIFIED`, and does not claim a requirement passed without inspection.

## ✦ Validation

Run the packaged checks locally:

```bash
python scripts/validate_skill.py .
python scripts/validate_evals.py
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs these checks on pushes and pull requests. The ten evaluation cases are manual behavioural regression scenarios; passing structural tests does not prove that every AI agent or image/video model will produce the same quality.

## ✦ Examples

- [Faithful family photo restoration](examples/photo-restoration.md)
- [Premium corporate logo reveal](examples/brand-logo-reveal.md)
- [Product commercial](examples/product-commercial.md)
- [Real-location film](examples/real-location-film.md)
- [Fantasy cinematic](examples/fantasy-cinematic.md)

## ✦ Contributing

Contributions are welcome—especially:
- Better model-specific playbooks backed by current documentation.
- Additional task-routing and regression scenarios.
- Reproducible examples with source assets and expected outcomes.
- Improvements to preservation, continuity, and media preflight.
- Fixes to documentation and installation compatibility.

Please read [CONTRIBUTING.md](CONTRIBUTING.md), follow the [Code of Conduct](CODE_OF_CONDUCT.md), and submit changes with a clear reason and test evidence.

## ✦ Roadmap

- [x] Modular v3.0 skill architecture
- [x] Image, edit, restoration, video and motion workflows
- [x] Model-explicit project routing
- [x] Continuity, asset ledger and QA framework
- [x] Ten behavioural evaluation scenarios
- [x] Media preflight and packaging utilities
- [x] GitHub validation workflow
- [ ] Live evaluation across selected agent environments
- [ ] Community-contributed model adapters with versioned evidence
- [ ] Expanded real-world media regression dataset

## ✦ License

Released under the [MIT License](LICENSE). Review third-party model and platform terms separately; this repository does not grant rights to third-party models, logos, music, or reference assets.

---

<div align="center">

**Direct with intent. Generate with control. Refine with evidence.**

If this skill helps your workflow, consider giving the project a ⭐ and sharing improvements.

<sub>Maintained by <a href="https://github.com/itzmoksh01">itzmoksh01</a> · Roll Camera Action v3.0.2</sub>

</div>
