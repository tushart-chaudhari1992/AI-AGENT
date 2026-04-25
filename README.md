# AI-AGENT
Repo containing steps to create first agent

Pre-requisites=>

Install
Python=> https://www.python.org/downloads/

Ollama=> https://ollama.com/download

Read about ollma here=> https://docs.ollama.com/

curl -fsSL https://ollama.com/install.sh | sh

Visit ollama.com/library to see the full list of available models.

We are going to use gemma4 here

ollama pull gemma4

Test
ollama run gemma4 "Say hello in one sentence"

to start ollama and check api status on browser
edit ollama.service file under /etc/systemd/system
[Service]
Environment="OLLAMA_HOST=0.0.0.0:11434"
sudo systemctl daemon-reload
sudo systemctl restart ollama

To get API key
ollama serve

Install docker 
https://docs.docker.com/engine/install/ubuntu/

to start ollama and access from web ui
https://docs.openwebui.com/getting-started/quick-start/

to connect to ollama and gemma4 using web like we talk to other platofrms

docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main






