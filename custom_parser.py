from sys import exit as terminate
from argparse import ArgumentParser


class CustomParser(ArgumentParser):
    def custom_error(self, message):
        print("ERROR: " + message)
        terminate(1)

    def error(self, message):
        pass

    def exit(self, status=0, message=None):
        terminate(status)