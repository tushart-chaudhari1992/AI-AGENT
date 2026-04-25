# AI-AGENT
Repo containing steps to create first simple agent which will act as Docker expert which will help you to understand possible reason for Docker errors.

##################################################
Pre-requisites=>

Launch Ubuntu EC2 instance on AWS having 16GB RAM and min 4 vCPU.

Install
Python=> https://www.python.org/downloads/

Ollama=> https://ollama.com/download

Read about ollma here=> https://docs.ollama.com/

#Install ollama using below command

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

Reload and restart ollama service

sudo systemctl daemon-reload

sudo systemctl restart ollama

############################################################

Install docker 
https://docs.docker.com/engine/install/ubuntu/

to start ollama and access from web ui
https://docs.openwebui.com/getting-started/quick-start/

to connect to ollama and gemma4 using web like we talk to other platofrms

docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui --restart always ghcr.io/open-webui/open-webui:main

########################################################

To run explainer agent 

sudo apt install python3-pip

sudo apt install python3.12-venv

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

python3 explainer.py









