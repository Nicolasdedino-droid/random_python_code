import re

class Name:
    def __init__(self, arg):
        self._name = input(f'{name}').strip()
        
        if self._name == '':
           raise ValueError("Name is empty.")
       
        if re.search(r'^([a-zA-ZéÉãÃ]+),? ?([a-zA-ZéÉãÃ]+)$', self._name):
           return None
        else:
           raise ValueError('Invalid name.')
    def __str__(self):
        return self._name