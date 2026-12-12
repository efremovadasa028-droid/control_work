class Exhibit:

	def __init__(self, title):
		self.title = title

	def label(self):
		return f"{self.title}"

class Painting(Exhibit):

	def __init__(self, title, artist):
		super().__init__(title)
		self.artist = artist

	def label(self):
		return f"{self.title} ({self.artist})"

class Fossil(Exhibit):

	def __init__(self, title, period):
		super().__init__(title)
		self.period = period

	def label(self):
		return f"{self.title} ({self.period})"


class LabelQueue:

	def __init__(self):
		self.exhibits = []
		self.exhibit_last = None

	def add(self, exhibit):
		self.exhibits.append(exhibit)

	def print_next(self):
		if len(self.exhibits) == 0:
			return None
		else:
			exhibit = self.exhibits[0]
			self.exhibits.remove(self.exhibits[0])
			self.exhibit_last = exhibit
		return exhibit.label()
		

	def undo_last(self):
		self.exhibits.append(self.exhibit_last)
		return self.exhibit_last.label()

	@property
	def pending_count(self):
		return len(self.exhibits)


queue = LabelQueue()
queue.add(Painting("рассвет", "анна"))
shell = Fossil("аммонит", "юра")
queue.add(shell)
print(queue.print_next())
print(queue.print_next())
print(queue.print_next())
print(queue.undo_last())
assert queue.pending_count == 1
print(queue.print_next())
print(queue.print_next())