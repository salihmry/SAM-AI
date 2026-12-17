# SAM AI – Smart Logistics and Operations Management System

## 1. Project Overview

SAM AI is a fictional artificial intelligence-powered logistics and operations management company.

The project simulates a company in which multiple AI agents work together to analyze customer requests and prepare coordinated business recommendations.

Each agent has a specific responsibility. The CEO Agent coordinates the specialists and prepares the final company response.

## 2. AI Agents

The system consists of five AI agents:

- **CEO Agent:** Analyzes customer requests, coordinates the specialist agents, and prepares the final decision.
- **Logistics Agent:** Evaluates transportation and delivery requirements.
- **Finance Agent:** Analyzes costs and identifies the financial information required.
- **Customer Relations Agent:** Prepares clear and professional customer responses.
- **Operations Agent:** Evaluates order and operational processes.

## 3. Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Groq API
- Google Gemini API
- Visual Studio Code
- Python dotenv

## 4. Object-Oriented Programming Concepts

The project demonstrates the following OOP concepts:

- **Classes and Objects:** The company and AI agents are represented using classes and their instances.
- **Inheritance:** Specialist agents inherit common properties and methods from the `BaseAgent` class.
- **Encapsulation:** The company name is stored as a private attribute in the `Company` class.
- **Polymorphism:** Each agent implements its own version of the `respond()` method.

## 5. AI Model Providers

The project uses two AI providers:

- **Google Gemini:** Used by the CEO, Finance, and Operations Agents.
- **Groq:** Used by the Logistics and Customer Relations Agents.

Each agent has its own system prompt and defined responsibilities.

## 6. How to Run the Project

1. Install Python.
2. Install the required packages using:

   `pip install -r requirements.txt`

3. Create a `.env` file and add the required API keys.
4. Activate the virtual environment if one is being used.
5. Run the application from the project directory:

   `python src/main.py`

6. Enter a customer request and review the agents' responses.

## 7. Project Objective

The objective of SAM AI is to demonstrate how multiple specialized AI agents can cooperate within a simulated company environment.

The system aims to improve request analysis, coordination, financial evaluation, customer communication, and operational planning.

## 8. Important Note

SAM AI is an academic simulation. It does not perform real deliveries, payments, bookings, or customer communications. Its responses depend on the information provided and the availability of the selected AI services.