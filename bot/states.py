from aiogram.fsm.state import State, StatesGroup

class Step(StatesGroup):
    start = State()
    admin = State()
    player = State()
    player_layer_1 = State()
    admin_layer_1 = State()
