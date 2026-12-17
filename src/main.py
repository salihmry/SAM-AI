from company import Company


def main():
    sam_ai = Company("SAM AI")

    print("SAM AI - Smart Logistics System")

    customer_request = input(
        "\nPlease enter the customer request: "
    )

    sam_ai.run(customer_request)


if __name__ == "__main__":
    main()