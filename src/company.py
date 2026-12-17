from orchestrator import Orchestrator


class Company:

    def __init__(self, name):
        self.__name = name
        self.orchestrator = Orchestrator()

    def get_name(self):
        return self.__name

    def run(self, customer_request):
        print(f"\nWelcome to {self.__name}")
        return self.orchestrator.process_request(customer_request)