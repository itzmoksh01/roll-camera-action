# Changelog

All notable changes to Roll Camera Action are documented here.

## [Unreleased]

## [3.0.2] - 2026-11-26

### Fixed
- Updated the Windows and Bash publishing helpers to target the existing repository, verify the configured remote, detect the authenticated GitHub account when GitHub CLI is available, and merge without opening an editor.
- Changed media preflight to use bounded image-header reads instead of reading entire video files into memory.
- Expanded media-preflight regression coverage, clarified PNG transparency capability metadata, and strengthened local README asset validation.
- Updated GitHub Actions to current major action releases and made tagged releases run the validation suite before publishing.
- Corrected stale release links, version metadata, and the repository QA report.

### Improved
- Refined publishing and installation guidance for an already-created GitHub repository.
- Updated the README project tree to include both visual assets and the interactive Director's Console.
- Changed the worked logo-reveal example to a generic technology-brand scenario.

## [3.0.1] - 2026-11-26

### Added
- Interactive Director's Console in the README with expandable mission panels for image, film, brand, and continuity/QA workflows.
- A dedicated SVG control-room graphic and embedded adaptive workflow diagram.

### Changed
- Improved README onboarding with copy-ready starter briefs and mission-specific quality gates.
- Redesigned the README opening around a cinematic production-themed hero banner and a clearer three-stage director workflow.
- Refined top-level navigation, calls to action, and the project structure reference.

## [3.0.0] - 2026-11-26

### Added
- Modular Agent Skill entrypoint with progressive disclosure.
- Specialist playbooks for intake, image creation/editing/restoration, video, motion graphics, continuity, model preflight, audio, finishing, QA, and rights/localization.
- Explicit image-model, video-model, and platform selection.
- Adaptive production routing across image, video, hybrid, and editing tasks.
- Eight reusable templates and five worked examples.
- Ten behavioural evaluation scenarios.
- Read-only media metadata preflight utility.
- Structural and evaluation-suite validators.
- GitHub Actions validation and release packaging.
- One-command installation guidance using the open-source `skills` CLI.

### Preserved
- Core v3.0 production-director guidance carried forward from the previously validated source; the skill identifier and visible title were updated for the Roll Camera Action brand.
- The original v3.0 source package remains available separately; this repository publishes the rebranded `roll-camera-action` skill.

### Repository packaging
- Public GitHub repository scaffold, README, MIT license, issue/PR templates, CI and tag-release workflow.
- One-command skills CLI setup, dedicated portable skill bundle, and GitHub publication helpers for Bash and PowerShell.
