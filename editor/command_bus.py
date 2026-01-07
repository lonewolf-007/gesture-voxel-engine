class CommandBus:
    def __init__(self):
        self.last_command = None

    def dispatch(self, command):
        if command != self.last_command:
            print("COMMAND:", command)
            self.last_command = command
