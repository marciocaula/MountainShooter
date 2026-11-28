from code.Background2 import Background
from code.Const2 import WIN_WIDTH

class EntityFactory:

   @staticmethod
   def get_entity(entity_name: str, position=(0, 0)):
       match entity_name:
            case 'Level1Bg':
                list_bg = []
                for i in range(7):
                    name = f'Level1Bg{i}'
                    list_bg.append(Background(name=name, position=position))
                    list_bg.append(Background(name=name, position=(WIN_WIDTH, 0)))
                return list_bg