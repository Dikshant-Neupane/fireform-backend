# FireForm docs

FireForm is an open-source, local-first tool that turns one incident description into filled PDF forms: report once, file everywhere. It is a recognized Digital Public Good (Digital Public Goods Alliance) and started at Reboot the Earth, a hackathon hosted by the United Nations and UC Santa Cruz, where the original team won 1st place.

Website: [fireform-core.github.io/fireform-website](https://fireform-core.github.io/fireform-website/)

## Navigation

- [ARCHITECTURE](ARCHITECTURE.md): How a form gets filled, and how the backend is organized.
- [DESKTOP](DESKTOP.md): How the desktop app is built and run.
- [DEPLOYMENT](DEPLOYMENT.md): Running FireForm with Docker.
- [DATABASE](DATABASE.md): Database setup and migrations.
- [DOCKER](DOCKER.md): Docker and Docker Compose details.
- [MULTI LLM SUPPORT](multi-llm-support/README.md): Use Ollama, OpenAI, Gemini, Anthropic or a custom server side by side.
- [CONTRIBUTING](CONTRIBUTING.md): How you can help improve FireForm.
- [SETUP](1.%20SETUP.md): Local development setup guide.
- [PROJECT STRUCTURE](2.%20PROJECT_STRUCTURE.md): How the codebase is organized.

## The problem

First responders often have to report a single incident to several agencies. Each agency has its own forms, so the same information is typed again and again at the end of a shift.

## How FireForm works

1.  **One input:** the responder types or dictates one description of the incident.
2.  **Extraction:** an LLM (by default a local model through Ollama) returns the values for the form's fields as JSON.
3.  **Filling:** FireForm writes those values into each selected PDF template, and the user reviews the result.

### Features

- **Works with existing forms:** any fillable PDF.
- **Local AI by default:** open-weight models through Ollama, running on your computer. Cloud providers (Gemini, OpenAI, Anthropic) are optional and off until enabled; if you use one, your incident text is sent to it. Weather (Open-Meteo) and address (OpenStreetMap Nominatim) lookups are online and run only when used.
- **Open source:** MIT licensed, built on open-source tools.
