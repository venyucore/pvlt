from pathlib import Path
from custom_parser import CustomParser
from lock_manager import LockManager
from settings import *


class Main:
	# Initialize
	def __init__(self):
		self.parser = CustomParser()
		self.lock_manager = LockManager(self.parser)

		self.parser.add_argument("operation")
		self.parser.add_argument("path")
		self.parser.add_argument("layer")

		self.args = self.parser.parse_args()

		self.execute()

	# Execute the requested operation
	def execute(self):
		self.ensure(self.args.operation, self.args.path, self.args.layer)

		if self.args.operation == "lock":
			path = str(Path(self.args.path).resolve())
			self.lock_manager.lock(path, self.args.layer)
		elif self.args.operation == "unlock":
			if self.args.path == "all":
				self.lock_manager.unlock_all()
			else:
				path = str(Path(self.args.path).resolve())
				self.lock_manager.unlock(path)
			

	# Check for any argument errors
	def ensure(self, operation, path, layer):
		if operation not in OPERATIONS:
			self.parser.custom_error(ERR_OPERATION)

		if operation == "lock":
			if not path or path == "all" or not Path(path).exists():
				self.parser.custom_error(ERR_PATH)
			if layer not in LAYERS:
				self.parser.custom_error(ERR_LAYER)

		elif operation == "unlock":
			if layer:
				self.parser.custom_error(ERR_ARG)
			if path != "all" and (not path or not Path(path).exists()):
				self.parser.custom_error(ERR_PATH)

		elif operation == "list":
			if layer and layer not in LAYERS:
				self.parser.custom_error(ERR_LAYER)
			if path and path != "all" and not Path(path).exists():
				self.parser.custom_error(ERR_PATH)


if __name__ == "__main__":
	Main()