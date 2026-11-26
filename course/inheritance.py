class Ticket:
    def __init__(self, cost):
        self.cost = cost

    def final_price(self):
        return self.cost


class ChildTicket(Ticket):
    def final_price(self):
        return self.cost // 2


ticket = Ticket(400)
print(ticket.final_price())
price_for_little_johny = ChildTicket(400)
print(price_for_little_johny.final_price())