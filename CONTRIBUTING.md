# Contributing to Clous Engineering Management Plugin

Thank you for considering contributing! This plugin helps engineering leaders manage teams more effectively.

## Ways to Contribute

### 1. Report Bugs or Issues

Found a bug? Please [open an issue](https://github.com/clousai/agents/issues) with:
- **Description:** What went wrong?
- **Steps to reproduce:** How can we recreate it?
- **Expected behavior:** What should happen?
- **Actual behavior:** What actually happened?
- **Environment:** Claude Code version, OS

### 2. Suggest Enhancements

Have an idea? [Open an issue](https://github.com/clousai/agents/issues) with:
- **Use case:** What problem does this solve?
- **Proposed solution:** How should it work?
- **Alternatives considered:** What other approaches did you think about?

### 3. Contribute Code

#### Development Setup

```bash
# Clone repository
git clone https://github.com/clousai/agents.git
cd agents

# Test locally
claude --plugin-dir .

# Make changes
# Test with your changes

# Validate
bash scripts/validate-plugin.sh
```

#### Adding a New Skill

1. Create skill directory:
```bash
mkdir -p skills/skill-name/{references,templates,scripts}
```

2. Create `skills/skill-name/SKILL.md` with:
```markdown
---
name: skill-name
description: This skill should be used when the user asks to "specific phrase", "another phrase"...
version: 0.1.0
---

# Skill Name

[Skill content - keep under 2,000 words]
[Reference supporting files]
```

3. Add templates, references, scripts as needed

4. Test the skill

5. Run validation: `bash scripts/validate-plugin.sh`

#### Adding a New Command

1. Create `commands/command-name.md`:
```markdown
---
name: command-name
description: What this command does
argument-hint: "[optional args]"
allowed-tools: [Read, Write, AskUserQuestion, Skill]
---

# Command Name

[Command instructions for Claude]
```

2. Test: `/clous:command-name`

#### Adding a New Agent

1. Create `agents/agent-name.md`:
```markdown
---
description: What triggers this agent. Use when user mentions "phrase", "another phrase".
model: sonnet
color: blue
tools: [Read, Write, WebSearch]
---

# Agent Name

[Agent instructions]

<example>
User: "trigger phrase"
Agent: [behavior]
</example>
```

2. Test agent triggering

#### Improving Documentation

- Fix typos, clarify language
- Add examples
- Update references with latest best practices
- Improve legal compliance guidance

## Code Style Guidelines

### Skills
- Use **imperative/infinitive form** (not second person)
- Description uses third person with specific trigger phrases
- Keep SKILL.md under 2,000 words
- Move detailed content to `references/`
- Include working examples in `templates/`

### Commands
- Write instructions FOR Claude (not TO user)
- Use AskUserQuestion for interactivity
- Invoke relevant skills
- Create structured output (JSON/Markdown)

### Agents
- Strong trigger descriptions with examples
- Clear <example> blocks
- Appropriate tool selection
- Output format specification

## Testing Requirements

Before submitting PR:

1. **Run validation:**
```bash
bash scripts/validate-plugin.sh
```

2. **Test component:**
```bash
# Skills: Ask questions matching description
# Commands: Run /clous:command-name
# Agents: Trigger with appropriate scenarios
```

3. **Check for:**
- Frontmatter is valid YAML
- No broken references to files
- Scripts are executable (`chmod +x`)
- Legal compliance (no biased language)

## Pull Request Process

1. **Fork the repository**

2. **Create a feature branch:**
```bash
git checkout -b feature/your-feature-name
```

3. **Make changes and test:**
```bash
# Make your changes
claude --plugin-dir .
# Test thoroughly
bash scripts/validate-plugin.sh
```

4. **Commit with clear message:**
```bash
git commit -m "Add skill for X" -m "Detailed description of changes..."
```

5. **Push and create PR:**
```bash
git push origin feature/your-feature-name
```
Then open PR on GitHub

6. **PR Description should include:**
- What changed?
- Why was this change made?
- How was it tested?
- Any breaking changes?

## Review Process

PRs are reviewed for:
- ✅ **Functionality:** Does it work as intended?
- ✅ **Quality:** Is code/content well-written?
- ✅ **Testing:** Is it tested?
- ✅ **Documentation:** Is it documented?
- ✅ **Legal compliance:** No discriminatory language?
- ✅ **Style:** Follows guidelines?

Expect feedback within 3-5 business days.

## Legal & Compliance

This plugin provides guidance on employment practices:

- **Not legal advice:** Always consult with legal counsel
- **Compliance focus:** Help users stay compliant
- **Evidence-based:** Based on research and best practices
- **Disclaimers:** Include appropriate warnings

When adding content:
- Include legal disclaimers
- Focus on observable behaviors (not demographics)
- Cite sources for legal claims
- Update references when laws change

## Community Guidelines

- **Be respectful:** Professional, constructive feedback
- **Be collaborative:** Help each other improve
- **Be inclusive:** Welcome contributors of all backgrounds
- **Be patient:** Reviews take time, feedback is a gift

## Questions?

- **General questions:** [Open a discussion](https://github.com/clousai/agents/discussions)
- **Bugs/features:** [Open an issue](https://github.com/clousai/agents/issues)
- **Security concerns:** Email team@clous.ai
- **Urgent questions:** Discord community (link in README)

## Recognition

Contributors will be:
- Listed in [CONTRIBUTORS.md](./CONTRIBUTORS.md)
- Credited in release notes
- Thanked in the community

Thank you for making engineering management better! 🙏
