from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_start_keyboard():
    buttons = [
        [InlineKeyboardButton(text="Админ 👑", callback_data="admin")],
        [InlineKeyboardButton(text="Игрок 🔥", callback_data="player")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_player_keyboard():
    buttons = [
        [InlineKeyboardButton(text="Календарь на неделю 📅", callback_data="week_rivals")],
        [InlineKeyboardButton(text="Аукцион 💰", callback_data="auction")],
        [InlineKeyboardButton(text="Игроки на продаже 🤑", callback_data="sale")],
        [InlineKeyboardButton(text="Выставить игрока на продажу 💸", callback_data="sell_player")],
        [InlineKeyboardButton(text="Отчёт о матче 📝", callback_data="match_report")],
        [InlineKeyboardButton(text="Составы команд 👥", callback_data="squads")],
        [InlineKeyboardButton(text="Баланс 💳", callback_data="balance")],
        [InlineKeyboardButton(text="Регламент турнира ⚖️", callback_data="regulations")],
        [InlineKeyboardButton(text="Администрация турнира 🛡️", callback_data="admins")],
        [InlineKeyboardButton(text="Посмотреть список участников 😱", callback_data="participiants_list")],
        [InlineKeyboardButton(text="Назад ⬅️", callback_data="go_back")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_admin_keyboard():
    buttons = [
        [InlineKeyboardButton(text="Добавить игроков на аукцион 📈", callback_data="auction_add")],
        [InlineKeyboardButton(text="Просмотреть отчёты о матчах 🤨", callback_data="check_reports")],
        [InlineKeyboardButton(text="Дополнить календарь матчей ⚽", callback_data="calendar_add")],
        [InlineKeyboardButton(text="Посмотреть список участников 😱", callback_data="participiants_list")],
        [InlineKeyboardButton(text="Составы команд 👥", callback_data="squads")],
        [InlineKeyboardButton(text="Балансы всех команд 💳", callback_data="all_balances")],
        [InlineKeyboardButton(text="Регламент турнира ⚖️", callback_data="regulations")],
        [InlineKeyboardButton(text="Назад ⬅️", callback_data="go_back")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_teams_keyboard():
    buttons = [
        [InlineKeyboardButton(text="Арсенал", callback_data="arsenal")],
        [InlineKeyboardButton(text="Астон Вилла", callback_data="aston-villa")],
        [InlineKeyboardButton(text="Борнмут", callback_data="bournemouth")],
        [InlineKeyboardButton(text="Брайтон", callback_data="brighton")],
        [InlineKeyboardButton(text="Бёрнли", callback_data="burnley")],
        [InlineKeyboardButton(text="Вест Хэм", callback_data="west_ham")],
        [InlineKeyboardButton(text="Вулверхэмптон", callback_data="wolverhampton")],
        [InlineKeyboardButton(text="Кристал Пэлас", callback_data="crystal_palace")],
        [InlineKeyboardButton(text="Ливерпуль", callback_data="liverpool")],
        [InlineKeyboardButton(text="Лидс", callback_data="leeds")],
        [InlineKeyboardButton(text="Манчестер Сити", callback_data="man_city")],
        [InlineKeyboardButton(text="Манчестер Юнайтед", callback_data="man_united")],
        [InlineKeyboardButton(text="Ноттингем Форест", callback_data="nottingham_forest")],
        [InlineKeyboardButton(text="Ньюкасл", callback_data="newcastle")],
        [InlineKeyboardButton(text="Сандерленд", callback_data="sunderland")],
        [InlineKeyboardButton(text="Тоттенхэм", callback_data="tottenham_hotspur")],
        [InlineKeyboardButton(text="Фулхэм", callback_data="fulham")],
        [InlineKeyboardButton(text="Челси", callback_data="chelsea")],
        [InlineKeyboardButton(text="Эвертон", callback_data="everton")],
        [InlineKeyboardButton(text="Назад ⬅️", callback_data="go_back")]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_back_button():
    button = [
        [InlineKeyboardButton(text="Назад ⬅️", callback_data="go_back")]
    ]

    return InlineKeyboardMarkup(inline_keyboard=button)

