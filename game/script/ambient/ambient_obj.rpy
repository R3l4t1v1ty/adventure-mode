
init python:
    class ObjectPack:

        def __init__(self):
            self.objects = {}

        def add_obj(self, key, obj :'MoveAreaObject') -> None:

            self.objects[key] = obj

        def get_copy(self, key):
            return copy.deepcopy(self.objects[key])

        
            