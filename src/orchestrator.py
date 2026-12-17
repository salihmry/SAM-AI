
from llm_client import LLMClient

from agents.ceo_agent import CEOAgent
from agents.logistics_agent import LogisticsAgent
from agents.finance_agent import FinanceAgent
from agents.customer_relations_agent import CustomerRelationsAgent
from agents.operations_agent import OperationsAgent


class Orchestrator:

    def __init__(self):
        self.llm_client = LLMClient()

        self.ceo = CEOAgent(self.llm_client)
        self.logistics = LogisticsAgent(self.llm_client)
        self.finance = FinanceAgent(self.llm_client)
        self.customer_relations = CustomerRelationsAgent(self.llm_client)
        self.operations = OperationsAgent(self.llm_client)

    def process_request(self, customer_request):

        print("\n--- CEO ANALYSIS ---")
        ceo_result = self.ceo.respond(customer_request)
        print(ceo_result)

        specialist_task = (
            f"Customer request: {customer_request}\n"
            f"CEO analysis: {ceo_result}\n"
            "Provide your specialist assessment."
        )

        print("\n--- LOGISTICS AGENT ---")
        logistics_result = self.logistics.respond(specialist_task)
        print(logistics_result)

        print("\n--- FINANCE AGENT ---")
        try:
            finance_result = self.finance.respond(specialist_task)
        except Exception as error:
            finance_result = f"Finance Agent error: {error}"
            print("Finance Agent could not respond. Other agents will continue.")

        print(finance_result)

        print("\n--- CUSTOMER RELATIONS AGENT ---")
        customer_result = self.customer_relations.respond(specialist_task)
        print(customer_result)

        print("\n--- OPERATIONS AGENT ---")
        operations_result = self.operations.respond(specialist_task)
        print(operations_result)

        final_task = (
            f"Original customer request: {customer_request}\n\n"
            f"CEO analysis: {ceo_result}\n\n"
            f"Logistics report: {logistics_result}\n\n"
            f"Finance report: {finance_result}\n\n"
            f"Customer relations report: {customer_result}\n\n"
            f"Operations report: {operations_result}\n\n"
            "Combine all results into one clear final company response."
        )

        print("\n--- CEO FINAL DECISION ---")
        final_result = self.ceo.respond(final_task)
        print(final_result)

        return final_result
