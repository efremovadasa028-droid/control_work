class Plant:

	def __init__(self, pot_id, slots):
		self.pot_id = pot_id

		if not isinstance(slots, int) or slots <= 0:
			raise ValueError("число мест должно быть положительным числом")
		self.slots = slots


class Shelf:

	def __init__(self, capacity):
		if not isinstance(capacity, int) or capacity <= 0:
			raise ValueError("вместимость должна быть положительным числом")
		self._capacity = capacity
		self.plants_in_shelf = []

	def add(self, plant):
		for plant_exist in self.plants_in_shelf:
			if plant_exist is plant:
				raise ValueError("горшок уже добавлен")
		self.plants_in_shelf.append(plant)

	def find_plant(self, pot_id):
		for plant in self.plants_in_shelf:
			if plant.pot_id == pot_id:
				return plant
		return None

	def remove(self, pot_id):
		plant = self.find_plant(pot_id)
		if plant is None:
			raise ValueError("горшок еще не добавлен")
		self.plants_in_shelf.remove(plant)
		return plant

	@property
	def capacity(self):
		return self._capacity

	@property
	def used_slots(self):
		total = 0
		for plant in self.plants_in_shelf:
			total += plant.slots
		if total > self.capacity:
			raise ValueError("полка переполнена")
		return total


class Greenhouse:

    def __init__(self, capacity):
        self.shelf = Shelf(capacity)

    def put(self, plant):
        self.shelf.add(plant)

    def take(self, pot_id):
    	self.shelf.remove(plant)

    def take(self, pot_id):
        return self.shelf.remove(pot_id)


house = Greenhouse(4)
mint = Plant("p1", 4)
house.put(mint)
assert house.shelf.used_slots == 4
assert house.take("p1") is mint