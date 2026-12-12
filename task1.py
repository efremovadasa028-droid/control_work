class Lift:

	def __init__(self, height):
		if not isinstance(height, int) or not (0 <= height <= 300):
			raise ValueError("выоста лифта должна быть целым числом от 0 до 300") 
		self.height = height

	def move(self, delta):
		if not isinstance(delta, int):
			raise ValueError(" приниматься должно целое число")
		if (self.height + delta) < 0 or (self.height + delta) > 300:
			raise ValueError("недопустмая высота")
		self.height += delta

lift = Lift(280)
lift.move(20)
assert lift.height == 300
lift.height = 40
lift.move(-40)
assert lift.height == 0