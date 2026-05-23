from aiogram import types, F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from states import Step
from keyboards import get_start_keyboard, get_player_keyboard, get_admin_keyboard, get_teams_keyboard, get_back_button
from json import load

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from admins import admins
from players import players


router = Router()



@router.message(Command("start"))
@router.message(Command("restart"))
async def start_handler(msg: Message, state: FSMContext):
    await msg.answer("Кто ты?", reply_markup=get_start_keyboard())
    await state.set_state(Step.start)
    


@router.callback_query(Step.start)
async def start_step(callback: CallbackQuery, state: FSMContext):
    if callback.data == "admin":
        user_is_admin = False
        for admin in admins:
            if admin["username"] == callback.from_user.username:
                user_is_admin = True
                break
        if user_is_admin:
            await callback.message.edit_reply_markup(reply_markup=None)
            await callback.message.answer(f"Ну здравствуй, админ {admin['name']} {admin['lastName']}", reply_markup=get_admin_keyboard())
            await state.set_state(Step.admin)
        else:
            await callback.message.answer("Неправда")

    if callback.data == "player":
        user_is_player = False
        for player in players:
            if player["username"] ==  callback.from_user.username:
                user_is_player = True
                break
        if user_is_player:
            await callback.message.edit_reply_markup(reply_markup=None)
            await callback.message.answer(f"Рад снова видеть тебя, тренер команды {player['team']}", reply_markup=get_player_keyboard())
            await state.set_state(Step.player)
        else:
            await callback.message.answer("Ты не зарегистрирован на турнир")
        print(callback.from_user.username)    



@router.callback_query(F.data == "squads")
async def list_squads(callback: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer("Выбери команду, текущий состав которой ты хочешь посмотреть", reply_markup=get_teams_keyboard())

    if current_state == "Step:player":
        await state.set_state(Step.player_layer_1)

    if current_state == "Step:admin":
        await state.set_state(Step.admin_layer_1)  

    await callback.answer()

@router.callback_query(F.data == "admins")
async def list_admins(callback: CallbackQuery, state: FSMContext):
    script_dir = Path(__file__).parent
    file_path = script_dir / "admin_specializations.json"

    with open (file_path, "r") as file:
        specializations = load(file) 

    await callback.message.edit_reply_markup(reply_markup=None)

    admins_list = "Администрация турнира:\n"
    for admin in admins:
        admins_list += f"{specializations[admin["specialization"]]}: @{admin["username"]}\n"

    await state.set_state(Step.player_layer_1)

    await callback.message.answer(admins_list, reply_markup=get_back_button())


@router.callback_query(F.data == "participiants_list")
async def list_participiants(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_reply_markup(reply_markup=None)
    current_state = await state.get_state()

    if current_state == "Step:player":
        await state.set_state(Step.player_layer_1)
    if current_state == "Step:admin":
        await state.set_state(Step.admin_layer_1)

    participiants_list = "Список участников:\n"
    for player in players:
        participiants_list += f"{player["team"]}: @{player["username"]}\n"

    await callback.message.answer(participiants_list, reply_markup=get_back_button())    

@router.callback_query(F.data == "go_back")
async def back_button(callback: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    print(current_state)

    if current_state == "Step:player" or current_state == "Step:admin":
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer("Кто ты?", reply_markup=get_start_keyboard())
        await state.set_state(Step.start)

    if current_state == "Step:player_layer_1":
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer("Что-то еще?", reply_markup=get_player_keyboard())
        await state.set_state(Step.player)

    if current_state == "Step:admin_layer_1":
        await callback.message.edit_reply_markup(reply_markup=None)
        await callback.message.answer("Что-то еще?", reply_markup=get_admin_keyboard())
        await state.set_state(Step.admin)    


    await callback.answer()    



@router.message()
async def message_handler(msg: Message):
    await msg.answer("Не понял че ты сказал 🤨\nЕсли что-то пошло не так: пропиши команду /restart\nЕсли не помогло и это - напиши админу по тех поддержке или в беседу турнира")