class Ticket:

	def __init__(self, price):
		if not isinstance(price, int) or price <= 0:
			raise ValueError("цена должна быть положительным числом")
		self.price = price

		def cost(self):
			return self.price

class BalconyTicket(Ticket):

	def __init__(self, price, surcharge):
		super().__init__(price)
		if not isinstance(surcharge, (int, float)) or surcharge <= 0:
			raise ValueError("надбавка должна быть положительным числом")
		self.surcharge = surcharge

	def cost(self):
		return self.price + self.surcharge


class GroupTicket(Ticket):

	def __init__(self, price, count):
		super().__init__(price)
		if not isinstance(count, (int, float)) or count <= 0:
			raise ValueError("количество должно быть положительным числом")
		self.count = count

	def cost(self):
		return self.price * self.count


class BoxOffice:

	def __init__(self):
		self.tickets = []

	def add(self, ticket):
		self.tickets.append(ticket)

	def costs(self):
		list_price = []
		for ticket in self.tickets:
			list_price.append(ticket.cost())
		return list_price

office = BoxOffice()
office.add(BalconyTicket(300,50))
office.add(GroupTicket(200,3))
assert office.costs() == [350, 600]