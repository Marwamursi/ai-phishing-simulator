# AI Phishing & Social Engineering Simulator

An **educational, command-line tool** that demonstrates how AI can be used to generate
targeted phishing email scenarios — and, more importantly, how to **detect and defend**
against them. Built for security-awareness training and academic study.

> ⚠️ **For educational and authorized security-awareness use only.**
> This project is intended to teach people how phishing attacks are constructed so they
> can recognize and resist them. Do **not** use it to target real individuals or send
> real phishing messages. You are responsible for using it ethically and legally.

## Features

- **Scenario generation** — builds a sample phishing email from a target persona
  (name, role, company, department) using IT or HR templates.
- **Risk analysis** — scores the generated message and lists the *Indicators of
  Compromise (IoCs)* that make it dangerous (urgency, insecure links, credential requests).
- **Defensive recommendations** — prints security-awareness tips so readers learn what
  to watch for.

## How it works

The tool is a simple, self-contained Python script with two parts:

1. `AIPhishingEngine` — fills email templates with the target profile and analyzes the
   result for common phishing red flags.
2. `run_simulation()` — an interactive console flow that collects the persona, shows the
   generated message, and prints a risk report with defensive guidance.

## Usage

```bash
python ai_phishing_simulator.py
```

You will be prompted for the target profile (defaults are provided):

```
Target Name: Alex
Job Title/Role: Software Engineer
Company/Organization Name: TechCorp
Target Department (IT / HR): IT
```

The program then prints the generated scenario, a risk score with the detected
indicators, and a list of defensive recommendations.

## Requirements

- Python 3.x (standard library only — no external dependencies)

## Educational goals

- Understand the structure and psychology of phishing emails.
- Learn to spot red flags: artificial urgency, unencrypted `http://` links, and direct
  requests for credentials.
- Practice turning that awareness into concrete defensive habits.

## License

Provided for educational purposes. Use responsibly.
