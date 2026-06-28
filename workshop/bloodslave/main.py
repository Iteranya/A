from src.modules import VisualNovelModule
from src.model import Character

vn = VisualNovelModule()

def story():
    vn.label('start')
    vn.say('', 'Hello World!')
    vn.finish()
    return vn.dialogueDict
