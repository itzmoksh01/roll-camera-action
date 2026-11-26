# Install Roll Camera Action

Roll Camera Action is a portable Agent Skill. It provides creative direction and production workflows; it does not execute image or video models by itself. Use the image/video models and platforms you explicitly select.

## Install with the Skills CLI

The current Skills CLI requires **Node.js 22.20+** and npm. Check the [CLI documentation](https://github.com/vercel-labs/skills) for current requirements.

```bash
npx skills add itzmoksh01/roll-camera-action --all -g -y
```

Install for a specific supported agent:

```bash
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a claude-code -y
npx skills add itzmoksh01/roll-camera-action --skill roll-camera-action -g -a codex -y
```

## Update

```bash
npx skills update roll-camera-action
```

## Remove

```bash
npx skills remove roll-camera-action -g
```

For current command options, runtime requirements, and agent support, consult the <https://github.com/vercel-labs/skills> documentation.
