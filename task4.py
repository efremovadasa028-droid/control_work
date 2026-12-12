class Stand:

	def __init__(self, stand_id):
		self.stand_id = stand_id
	

class Vendor:

	def __init__(self, vendor_id):
		self.vendor_id = vendor_id
		

class Fair:

	def __init__(self):
		self.vendor_and_stand = {}
		self.stands = []
		self.stands_free = []
		self.vendors = []

	def find_stand(self, stand_id):
		for stand in self.stands:
			if stand.stand_id == stand_id:
				return stand
		return None

	def find_vendor(self, vendor_id):
		for vendor in self.vendors:
			if vendor.vendor_id == vendor_id:
				return vendor
		return None

	def add_stand(self, stand):
		for stand_exist in self.stands:
			if stand_exist is stand:
				raise ValueError("место уже зарегистрировано")
		self.stands.append(stand)
		self.stands_free.append(stand)

	def register_vendor(self, vendor):
		for vendor_exist in self.vendors:
			if vendor_exist is vendor:
				raise ValueError("участник уже зарегистрирован")
		self.vendors.append(vendor)


	def assign(self, stand_id, vendor_id):
		stand = self.find_stand(stand_id)
		if stand is None:
			raise ValueError("место не зарегистрировано")
		if stand not in self.stands_free:
			raise ValueError("место уже занято")
		vendor = self.find_vendor(vendor_id)
		if vendor is None:
			raise ValueError("участник не зарегистрирован")
		self.vendor_and_stand[vendor_id] = []
		self.vendor_and_stand[vendor_id].append(stand)
		self.stands_free.remove(stand)

	def release(self, stand_id, vendor_id):
		stand = self.find_stand(stand_id)
		for vendor, stand_on_vendor in self.vendor_and_stand.items():
			if vendor == vendor_id and stand in stand_on_vendor:
				self.vendor_and_stand[vendor_id].remove(stand)
				self.stands_free.append(stand)

	def available_stands(self):
		return self.stands_free

fair = Fair()
stand = Stand("s1")
fair.add_stand(stand)
fair.register_vendor(Vendor("v1"))
fair.assign("s1", "v1")
assert fair.available_stands() == []
fair.release("s1", "v1")
assert fair.available_stands() == [stand]