# 🛒 Retail Personalization & User Profile Lab

This repository is a **Proof of Concept (POC)** for a high-performance user personalization engine. It demonstrates how to manage dynamic user attributes and interests using a **NoSQL (DynamoDB)** backend with a **Python**-based interface.

## 🏗️ The Architecture
Unlike traditional relational databases (Oracle/SQL), this system utilizes a **Single-Table Design** pattern in **Amazon DynamoDB**. This ensures single-digit millisecond latency for user profile lookups, even at massive retail scale.

- **Frontend:** Streamlit (Python-based UI)
- **Database:** DynamoDB Local (Running via Docker)
- **Data Modeling:** PynamoDB (Object-to-NoSQL Mapping)

## 🚀 One-Click Demo (GitHub Codespaces)
The fastest way to review this POC is through GitHub Codespaces. It will automatically spin up the DynamoDB container and the Python UI.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/YOUR_USERNAME/YOUR_REPO_NAME)

# Retail Personalization POC
To run this interactive demo in a cloud environment:
1. Click the button below to launch a GitHub Codespace.
2. Once the terminal is ready, run `docker-compose up -d`.
3. Run `streamlit run app.py`.
4. Open the link provided in the terminal or the Ports tab.

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Yan430/retail-personalization-poc)

## 🛠️ Local Development Setup
If you prefer to run this on your local Ubuntu/Linux environment:

1. **Start the Database:**
   ```bash
   docker run -d -p 8000:8000 --name dynamodb-local amazon/dynamodb-local
