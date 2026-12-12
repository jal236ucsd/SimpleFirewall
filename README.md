# Simple Firewall

Building cus cool and learning on the go

## Tools
Ubuntu  
Python 3    
Scapy - packet creation and analysis  
nftables  - linux firewall enforcement  
Wireshark - traffic analysis  
Git & Github  
VS Code

## Environment Set Up

1) update and make sure ubuntu is up to date
```
sudo apt update
sudo apt upgrade
```
2) install everything
```
sudo apt install python3 python3-pip python3-venv
sudo apt install git
sudo apt install nftables
sudo apt install wireshark
```
3) create project dir
``` 
mkdir SimpleFirewall
cd SimpleFirewall
```
4) create python virtual environment
```
python3 -m venv venv
source venv/bin/activate
```
5) git stuff
```
git init
```

## Project Structure
```
SimpleFirewall/
├── firewall.py
├── rules.json
├── logger.py
├── requirements.txt
├── tests/
├── README.md
└── .gitignore
```

## Project Status
Chef is cooking...
