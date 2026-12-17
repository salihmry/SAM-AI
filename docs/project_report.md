# SAM AI – Ajanik Şirket Projesi

**Ders:** YBS316 – Nesne Yönelimli Programlama

**Öğrenci Adı Soyadı:** [Salih Ahmet MÖRÖY]

**Öğrenci Numarası:** [20240305002]

**Üniversite:** Piri Reis Üniversitesi




# SAM AI – Smart Logistics and Operations Management System

## 1. Introduction

SAM AI is a fictional artificial intelligence-powered logistics and operations management company. The purpose of this project is to simulate how multiple specialized AI agents can work together to analyze customer requests and prepare business recommendations.

Instead of using a single AI agent for every task, SAM AI divides responsibilities among five agents. Each agent focuses on a different business function, while the CEO Agent coordinates their work and prepares the final response.

## 2. Project Objectives

The main objectives of this project are:

- To develop a multi-agent AI system using Python.
- To demonstrate Object-Oriented Programming concepts.
- To integrate different AI model providers.
- To assign specialized responsibilities to different AI agents.
- To demonstrate communication and coordination between agents.
- To produce a final business report based on specialist assessments.

## 3. Company Structure and AI Agents

SAM AI consists of five AI agents:

### 3.1 CEO Agent

The CEO Agent is responsible for analyzing customer requests, coordinating the specialist agents, reviewing their reports, and preparing the final business decision.

### 3.2 Logistics Agent

The Logistics Agent evaluates transportation requirements, identifies missing shipment information, and recommends the information needed to prepare a delivery plan.

### 3.3 Finance Agent

The Finance Agent evaluates financial requirements, analyzes available cost information, and identifies the data needed to prepare a reliable cost estimate.

### 3.4 Customer Relations Agent

The Customer Relations Agent prepares professional customer communications and identifies the information that must be requested from customers.

### 3.5 Operations Agent

The Operations Agent evaluates operational requirements, checks the information needed for scheduling, and reports the current operational status.

## 4. Technologies and AI Model Providers

The project was developed using:

- Python
- Visual Studio Code
- Google Gemini API
- Groq API
- Python dotenv

Two AI providers are used in the system:

| AI Agent | Provider |
|---|---|
| CEO Agent | Google Gemini |
| Logistics Agent | Groq |
| Finance Agent | Google Gemini |
| Customer Relations Agent | Groq |
| Operations Agent | Google Gemini |

Each agent has a separate system prompt that defines its role, responsibilities, and response rules.

API keys are stored in an environment file (`.env`) instead of being written directly into the source code.

## 5. Object-Oriented Programming Concepts

The project demonstrates four important Object-Oriented Programming concepts.

### 5.1 Classes and Objects

Classes define the structure and behavior of the company and its agents. Objects are created from these classes to run the system.

### 5.2 Inheritance

The specialist agents inherit common attributes and methods from the `BaseAgent` class. This reduces code repetition and provides a common structure.

### 5.3 Encapsulation

The `Company` class stores its company name in a private attribute called `__name`. The `get_name()` method provides controlled access to this information.

### 5.4 Polymorphism

Each specialist agent implements its own `respond()` method. Although the agents share a common parent class, each one produces responses according to its own role.

## 6. System Workflow

The system follows these main steps:

1. The customer enters a request.
2. The CEO Agent analyzes the request.
3. The CEO Agent prepares a task for the specialist agents.
4. The Logistics, Finance, Customer Relations, and Operations Agents analyze the request independently.
5. Their reports are collected by the Orchestrator.
6. The CEO Agent reviews the results and generates the final company response.

The Orchestrator manages the coordination between the agents.

## 7. Example Scenario and Testing

The system was tested with the following customer request:

"A customer wants to send a package from Ankara to Istanbul, but the package weight, dimensions, delivery date, and transportation prices are unknown."

The agents analyzed the request and identified the missing information.

The Logistics Agent requested shipment details and addresses. The Finance Agent could not calculate a reliable price without confirmed cost information. The Customer Relations Agent prepared a draft message requesting the missing details. The Operations Agent reported that scheduling could not proceed until the necessary information was available.

During one test, the Finance Agent encountered a temporary API error (503 Service Unavailable). The program handled this error and allowed the other agents to continue.

The CEO Agent then prepared a final report explaining the situation and the required next steps.

The test demonstrated how the agents cooperate and why reliable information is important for business decisions.

## 8. Limitations

SAM AI is an academic simulation and does not perform real-world logistics operations.

It does not actually book transportation, send customer messages, process payments, or track shipments. Its recommendations depend on the information provided and the availability of the selected AI services.

## 9. Conclusion

This project demonstrates how multiple AI agents can cooperate within a simulated business environment.

By assigning different responsibilities to specialized agents, SAM AI can analyze customer requests from several business perspectives. The project also demonstrates the practical use of Python, API integration, and Object-Oriented Programming concepts such as inheritance, encapsulation, and polymorphism.

The project helped demonstrate how a coordinated multi-agent architecture can support business analysis and decision-making.

## 10. AI Assistance Declaration

AI tools were used as development assistance during this project. They helped with code explanations, debugging, prompt improvement, and documentation. The project structure, agent configuration, testing, and final implementation were reviewed and managed by the student.

## Company Organizational Structure

                         CEO Agent
                             |
       -----------------------------------------
       |              |            |           |
   Logistics       Finance     Customer     Operations
     Agent          Agent      Relations      Agent
                               Agent