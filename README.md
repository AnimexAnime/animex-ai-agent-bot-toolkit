# 🤖 ANiMExANiME AI Agent Bot Toolkit

**ANiMExANiME Universe TECH** — an original, safe, legit way to run agent bots and AI. Works offline with zero API keys, and optionally connects to a local AI model. No secrets in code, ever.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![No Secrets](https://img.shields.io/badge/Secrets-None%20in%20code-brightgreen)

## ✨ Features
- Safe calculator tool (AST-parsed, no `eval`)
- Persistent todo tool stored in your home folder
- Time tool + help command
- Optional `ai <prompt>` via **Ollama** running 100% on your own machine
- Pure Python standard library — nothing to install

## ▶️ Run it (no key, no account)
```bash
git clone https://github.com/AnimexAnime/animex-ai-agent-bot-toolkit.git
cd animex-ai-agent-bot-toolkit
python3 agent.py
# or one-shot:
python3 agent.py calc "12*8+5"
python3 agent.py todo add "learn AI agents"
python3 agent.py help
```

## 🧠 Legit ways to run AI / agent bots
| Way | How | Cost / Key |
|---|---|---|
| **1. This toolkit (local rules + tools)** | `python3 agent.py` | Free, no key |
| **2. Ollama (local LLM)** | Install from https://ollama.com then `ollama pull llama3.2` and `ollama serve`, then `python3 agent.py ai "Explain gravity simply"` | Free, private, offline |
| **3. LM Studio / llama.cpp** | Download a GGUF model you have rights to use, run its local server, point your code at `http://localhost:<port>` | Free, local |
| **4. Official cloud APIs** | Create your own account at OpenAI / Anthropic / Google AI, create a key in their dashboard, store it ONLY as an environment variable (below), call their official API, respect rate limits & terms | Pay-as-you-go / free tiers vary |
| **5. Hugging Face** | Use https://huggingface.co models locally with `transformers`, or their Inference API with your own token in an env var | Free tier / local |
| **6. Discord / Telegram bots** | Create the bot in the official Discord Developer Portal / BotFather, invite it only to servers/chats you own or admin, keep the token in an env var, follow platform rules (no spam, no self-bots, no scraping against terms) | Free |
| **7. GitHub Actions / cron** | Run scheduled scripts in your own repo with secrets stored in GitHub Actions Secrets (never in files) | Free tier |

### Environment variables (the safe pattern)
```bash
# macOS / Linux — use YOUR OWN values, never commit them
export OLLAMA_MODEL="llama3.2"
# export LLM_API_KEY="paste-your-own-key-here"   # only in your terminal / secret manager
python3 agent.py
```
```powershell
# Windows PowerShell
$env:OLLAMA_MODEL="llama3.2"
python agent.py
```
Add `.env` to `.gitignore`. If a key ever leaks, revoke/rotate it immediately in the provider dashboard.

## 🛡️ Safety rules built in
- No `eval`, no shell execution, no network except your local Ollama by default
- Human stays in control: the bot only does the tool you explicitly command
- Respect every platform's Terms of Service, rate limits, and other people's privacy/consent

## 🌌 ANiMExANiME Universe TECH — More Projects
**New:** [AI Agent Bot Toolkit](https://github.com/AnimexAnime/animex-ai-agent-bot-toolkit) · [AI Text Summarizer](https://github.com/AnimexAnime/animex-ai-text-summarizer) · [AI Prompt Lab](https://github.com/AnimexAnime/animex-ai-prompt-lab) · [Cyber Log Analyzer](https://github.com/AnimexAnime/animex-cyber-log-analyzer) · [Focus Quest Timer](https://github.com/AnimexAnime/animex-focus-quest-timer) · [API Health Checker](https://github.com/AnimexAnime/animex-api-health-checker)

**Classics:** [AI Chatbot](https://github.com/AnimexAnime/animex-ai-chatbot) · [AI Recommender](https://github.com/AnimexAnime/animex-ai-recommender) · [AI Sentiment](https://github.com/AnimexAnime/animex-ai-sentiment) · [Pixel Quest](https://github.com/AnimexAnime/animex-pixel-quest) · [Task Quest](https://github.com/AnimexAnime/animex-task-quest) · [Safe File Organizer](https://github.com/AnimexAnime/animex-safe-file-organizer) · [Password Strength](https://github.com/AnimexAnime/animex-password-strength)

## 🔗 Connect
- GitHub: https://github.com/AnimexAnime
- About.me: https://about.me/elaminehamlil
- LinkedIn: https://www.linkedin.com/in/anime-anime-291a95396

## 📄 License
MIT — see [LICENSE](LICENSE). Original project by ANiMExANiME Universe TECH.
