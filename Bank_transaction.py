
def bank_account(owner, *transactions, **details):
    total = 0
    for transaction in transactions:
        total += transaction

    print("Owner:", owner)
    print("Balance:", total)
    print("Details:", details)

bank_account("John", 200, -50, 100, account_type="savings", branch="Lagos")


def register_event(event_name, *participant, **detail):
    print("Event:", event_name)
    print("Participant:", participant)
    print("Detail:", detail)

register_event("Tech Conference", 'Alice', 'bob', 'charlie', location = "Abuja", Date = "10th Sept", organizers = "Filibus")
