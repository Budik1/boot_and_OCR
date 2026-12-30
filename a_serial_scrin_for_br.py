import os

import os_action
import baza.paths_img
import baza
import tools.color_text as c_t
import find_img
import fun
# import tools.sounds
import person
import tools
import baza.baza_paths as b_p
import baza.paths_img as p_i


# Создание картинок значения энергии.
def energy_img():
    """
    Создание картинок значения энергии.
    img_servis.tests_img_value_energy() для проверки наличия
    """
    pos_mark = find_img.find_station_master()
    # проверить видимость
    list_en = os.listdir(b_p.energy_task_value)
    print(c_t.tc_cyan('Проверка'))
    for img_ in list_en:
        name_img = f'{b_p.energy_task_value}{img_}'
        en = fun.locCenterImg(name_img, confidence=0.95)
        if en:
            tools.Mouse.move(pos=pos_mark, speed=1)
            tools.Mouse.move(pos=en, speed=1)
            print(c_t.tc_green(img_))
    # если не видно - создать
    ask = input('Всё увидел (y/n): ')
    if ask == 'y':
        return
    else:
        path_img = ''
        name_img_en = ''
        nam_line = None
        val_en = None
        while not nam_line:
            try:
                nam_line = int(input('Введи номер нужной строки(цифрой): '))
                if 1 <= nam_line <= 3:
                    print('Хорошая цифра))')
                else:
                    print('Строк всего три))')
            except ValueError:
                print('Это должна быть цифра')
        while not val_en:
            try:
                val_en = int(input('Какое количество энергии на этой строке?(цифрой): '))
                if 1 <= val_en <= 7:
                    print(val_en, 'хорошо.')
                    name_img_en = f'en_{val_en}.png'
                    path_img = b_p.energy_task_value
                else:
                    print('надо от 1 до 7')
            except ValueError:
                print('Это должна быть цифра')
        ask_create_token = input('Создать token ? (y/n): ')
        if ask_create_token == 'y':
            name_img_en = p_i.token_png
        name_create_img = f'{path_img}{name_img_en}'

        e_line = 128 + (90 * (nam_line - 1))
        # e_line_1 = 128
        # e_line_2 = 128 + 90
        # e_line_3 = 128 + 90 + 90
        x, y = pos_mark
        x += 450
        # ----------
        y += e_line
        # ----------
        # fun.Mouse.move(pos=(x,y), speed=0.5)
        change_x = 45
        change_y = 28
        x_demo, y_demo = x, y
        x_demo += change_x
        y_demo += change_y
        # fun.Mouse.move(pos=(x_demo, y_demo), speed=0.5)
        msg = c_t.tc_yellow(f'{name_create_img} создан.')
        print(msg)
        fun.foto(f'{name_create_img}', (x, y, change_x, change_y))

        return


def hero_img():
    """
    Для создания иконок героев
    name_create_img = путь сохранения
    p_i.token_png путь тестовой картинки
    :return:
    """
    # name_create_img = p_i.token_png
    name_create_img = 'img/default/person/hero_id/gady/her_gady.png'
    # name_create_img = 'img/person/hero_id/mara/her_mara.png'
    # name_create_img = 'img/person/hero_id/gavr/her_gavr.png'
    # name_create_img = 'img/person/hero_id/gavr/gavr_armor.png'
    show_move = False
    pos_start = find_img.find_info()
    # показать привязку
    # fun.mouse_move(pos=pos_start, speed=1)
    # найдем верхний угол
    x, y = pos_start
    x -= 105
    y -= 55
    # fun.mouse_move(pos=(x, y), speed=1, show=show_move)
    # найдем нижний угол
    x_demo, y_demo = x, y
    change_x = 74
    change_y = 74
    x_demo += change_x
    y_demo += change_y
    # fun.mouse_move(pos=(x_demo, y_demo), show=show_move)
    # # # собственно создание снимка
    fun.foto(f'{name_create_img}', (x, y, change_x, change_y))
    pos = fun.locCenterImg(f'{name_create_img}')
    # fun.mouse_move(pos=pos)
    tools.sounds.sound_vic()
    print('ok')
    return


def cr_station_master_img():
    """

    :return:
    """
    test_img = 'token.png'
    img_dict = {
        'img/default/station_master/energy_indicator/low_energy_label.png': (-274, -140, 320, 120),
        'img/station_master/any/work_b.png': (405, -6, 65, 29),

        'img/station_master/work_hour/work_30m.png': (250, 137, 160, 27),
        'img/station_master/work_hour/work_1h.png': (250, 194, 160, 25),
        'img/station_master/work_hour/work_2h.png': (250, 260, 160, 25),
        'img/station_master/work_hour/work_5h.png': (250, 260 + 65, 160, 25),
        'img/station_master/work_hour/work_8h.png': (250, 260 + 65 + 65, 160, 25),

        'img/default/station_master/numbers/patron_mark.png': (409 - 65, 351, 19, 19),
        'img/default/station_master/numbers/xp_mark.png': (477 - 61, 351, 19, 19),

        'img/default/station_master/numbers/event_patron_mark.png': (431, 353, 16, 16),
        'img/default/station_master/numbers/event_xp_mark.png': (486, 353, 16, 16),

        'img/default/station_master/numbers/event2_patron_mark.png': (431, 353, 16, 16),
        'img/default/station_master/numbers/event2_xp_mark.png': (486, 353, 16, 16),

        'img/default/station_master/numbers/colon.png': (306, 356, 4, 16,),
        'img/default/station_master/any/meat.png': (-400, -64, 150, 30),
    }
    name_create_img = 'img/default/station_master/numbers/event2_patron_mark.png'
    pos_start = find_img.find_station_master()

    # # собственно создание снимка

    x, y = pos_start
    x += img_dict[name_create_img][0]
    y += img_dict[name_create_img][1]
    ask_m = input('Mouse ? (y/n) :')
    if ask_m == 'y':
        tools.Mouse.move(pos=(x, y), speed=1)
    # # найдем нижний угол
    x_demo, y_demo = x, y
    change_x = img_dict[name_create_img][2]
    change_y = img_dict[name_create_img][3]
    x_demo += change_x
    y_demo += change_y
    region_img = (x, y, change_x, change_y)
    ask = input(f'{name_create_img} сохранить (y/n) или сделать {test_img} (t)?: ')
    if ask == 'y':
        name_foto = f'{name_create_img}'
        fun.foto(path_name=name_foto, region=region_img)
    elif ask == 't':
        name_foto = f'{p_i.token_png}'
        fun.foto(path_name=name_foto, region=region_img)
    else:
        name_foto = 'Фото не'

    print(f'{name_foto} сделано')
    # check_img(name=name_create_img)
    return


def cr_other_img():
    """
    :return: 
    """
    test_img = 'token.png'

    img_dict = {
        'img/default/b_battle_end.png': (-330, -404, 170, 30, find_img.find_close()),
        'img/default/station_master/energy_indicator/low_energy_label.png': (-274, -140, 320, 120,
                                                                             find_img.find_close()),
        'img/default/kv/kv_attack for money.png': (-145, 275, 220, 40, find_img.find_kv_reload()),
        'img/kv/kv_attak.png': (-145, 275, 220, 40, find_img.find_kv_reload()),
        'img/overall/link_money_token.png': (389, -55, 32, 32, find_img.find_info()),
        'img/default/overall/klan.png': (33, -13, 37, 32, find_img.find_info()),
        'img/kv/kv_skip_battle.png': (-48, -21, 96, 37, find_img.find_kv_skip_battle_test()),
        'img/overall/event_entry/pos_t.png': (246, -85, 32, 62, find_img.find_info()),
        'img/tonelli/gift2.png': (148, 313, 32, 19, find_img.find_info()),
        'img/tonelli/gift.png': (160, 315, 20, 19, find_img.find_info()),
        'img/tonelli/loot_gift_box/feed3.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/tonelli/loot_gift_box/many.png': (30, -134, 28, 27, find_img.find_close()),

        'img/tonelli/loot_gift_box/big/720.png': (-54, -140, 119, 119, find_img.find_close()),

        'img/tonelli/loot_gift_box/p3.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/tonelli/loot_gift_box/p4.png': (-4, -90, 60, 59, find_img.find_close()),

        'img/tonelli/loot_gift_box/ng1.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/tonelli/loot_gift_box/ng2.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/tonelli/loot_gift_box/ng3.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/tonelli/loot_gift_box/ng4.png': (-4, -90, 60, 59, find_img.find_close()),

        'img/tonelli/loot_gift_box/marc1.png': (-4, -90, 60, 59, find_img.find_close()),
        'img/station_master/any/work_b.png': (405, -6, 65, 29, find_img.find_station_master()),
        'img/station_master/work_hour/work_30m.png': (250, 137, 160, 27, find_img.find_station_master()),
        'img/station_master/work_hour/work_1h.png': (250, 194, 160, 25, find_img.find_station_master()),
        'img/station_master/work_hour/work_2h.png': (250, 260, 160, 25, find_img.find_station_master()),
        'img/station_master/work_hour/work_5h.png': (250, 260 + 65, 160, 25, find_img.find_station_master()),
        'img/station_master/work_hour/work_8h.png': (250, 260 + 65 + 65, 160, 25, find_img.find_station_master()),

        'img/default/overall/knob.png': (-497, -465, 16, 16, find_img.find_close()),
        'img/arena/overall/hall_of_glory_icon.png': (592, -58, 50, 47, find_img.find_info()),
        'img/arena/overall/hall_of_glory_tabl.png': (-521, -534, 142, 31, find_img.find_close()),
        'img/default/tonelli/entry_station.png': (-138, 274, 151, 31, find_img.find_post()),
        'img/default/station_master/numbers/event_patron_mark.png': (431, 263, 16, 16, find_img.find_station_master()),
        'img/default/station_master/numbers/event2_patron_mark.png': (431, 353, 16, 16, find_img.find_station_master()),
        'img/default/station_master/numbers/event_xp_mark.png': (486, 263, 16, 16, find_img.find_station_master()),
        'img/default/station_master/numbers/event2_xp_mark.png': (486, 353, 16, 16, find_img.find_station_master()),
        'img/default/station_master/numbers/patron_mark.png': (409, 352, 19, 19, find_img.find_station_master()),
        'img/default/station_master/any/meat.png': (-400, -64, 150, 30, find_img.find_close()),
        p_i.close_png: (0, 0, 0, 0, find_img.find_scroll_down())
    }
    name_create_img = 'img/default/overall/klan.png'
    pos_start = img_dict[name_create_img][4]

    # # собственно создание снимка

    x, y = pos_start
    x += img_dict[name_create_img][0]
    y += img_dict[name_create_img][1]
    ask_m = input('Mouse ? (y/n) :')
    if ask_m == 'y':
        tools.Mouse.move(pos=(x, y))
    # # найдем нижний угол
    x_demo, y_demo = x, y
    change_x = img_dict[name_create_img][2]
    change_y = img_dict[name_create_img][3]
    x_demo += change_x
    y_demo += change_y
    region_img = (x, y, change_x, change_y)
    ask = input(f'{name_create_img} сохранить (y/n) или сделать {test_img} (t)?: ')
    if ask == 'y':
        name_foto = f'{name_create_img}'
        fun.foto(path_name=name_foto, region=region_img)
    elif ask == 't':
        name_foto = f'{p_i.token_png}'
        name1_foto = f'{p_i.token1_png}'
        fun.foto(path_name=name_foto, region=region_img)
        fun.foto(path_name=name1_foto, region=region_img)
    else:
        name_foto = 'Фото не'

    print(f'{name_foto} сделано')
    # check_img(name=name_create_img)
    return


def cr_arena_img():
    """

    :return:
    """
    # test_img = 'заглушка'
    img_dict = {

        baza.path_img_arena.hall_of_glory_icon_png: (592, -58, 50, 47, (), find_img.find_info()),
        baza.path_img_arena.hall_of_glory_tabl_png: (-521, -534, 142, 31, (), find_img.find_close()),
        baza.path_img_arena.choice_of_the_attacked_png: (423 + 90, 96, 46, 46, (), find_img.find_hall_of_glory_tabl()),
        baza.path_img_arena.scroll_down_png: (478, 424, 24, 33, (), find_img.find_hall_of_glory_tabl()),
        'img/arena/overall/scroll_up.png': (477, 84, 24, 33, (), find_img.find_hall_of_glory_tabl()),
        'img/arena/overall/arena_tabl.png': (-436, -505, 84, 30, (), find_img.find_close()),
        'img/arena/overall/hero_vs_opponent.png': (-432, -84, 262, 56, (), find_img.find_close()),
        # 'img/arena/overall/victory_in_arena.png': (-44, -352, 100, 41, (), find_img.find_close()),
        'img/arena/overall/victory_in_arena.png': (-96, -352, 153, 41, (), find_img.find_close()),
        'img/arena/overall/defeat_in_arena.png': (-96, -252, 153, 41, (), find_img.find_close()),

    }
    test_img = p_i.token_png

    key = baza.paths_img.choice_of_the_attacked_png
    pos_start = img_dict[key][5]
    # показать привязку
    # fun.Mouse.move(pos=pos_start, speed=1)
    # найдем верхний угол
    x, y = pos_start
    x += img_dict[key][0]
    y += img_dict[key][1]
    # fun.Mouse.move(pos=(x, y), speed=1)
    # # найдем нижний угол
    x_demo, y_demo = x, y
    change_x = img_dict[key][2]
    change_y = img_dict[key][3]
    x_demo += change_x
    y_demo += change_y
    # fun.mouse_move(pos=(x_demo, y_demo), show=show_move)
    # # собственно создание снимка
    ask = input(f'kreate {key} (y/n) or token (t) :')
    if ask == 't':
        fun.foto(path_name=f'{test_img}', region=(x, y, change_x, change_y))
        print(f'{test_img} сделан')
    elif ask == 'y':
        fun.foto(path_name=f'{key}', region=(x, y, change_x, change_y))
        print(f'{key} сделан')
    else:
        print("выход без создания снимка")
    return


def mob_name(name=None):
    print(c_t.tc_green('cr_name_mob_img.mob_name'))

    skip_battle = find_img.find_skip_battle()
    while not skip_battle:
        skip_battle = find_img.find_skip_battle()
    if skip_battle:
        x, y = skip_battle
        x += 70
        y -= 18
        # fun.mouse_move(pos=(x, y), speed=1)
        # sleep(1)
        x_demo, y_demo = x, y
        change_x = 160
        change_y = 25
        x_demo += change_x
        y_demo += change_y
        # fun.mouse_move(pos=(x_demo, y_demo))
        fun.foto(f'img/default/tonelli/mobi/{name}11.png', (x, y, change_x, change_y))


def mob_id(name):
    print(c_t.tc_green('cr_name_mob_img.mob_id'))
    q_print = 1
    con = 0.99
    print(f'поиск {name}')
    skip_battle = find_img.find_skip_battle()
    while not skip_battle:
        skip_battle = find_img.find_skip_battle()
        if q_print > 0:
            print(f'{skip_battle=}')
        q_print -= 1

    # sleep(2)
    # 1
    # серая *
    name_gray_rat = find_img.find_name1_grey_rat()
    # черная *
    name_black_rat = find_img.find_name1_black_rat()
    # белая *
    name_white_rat = find_img.find_name1_white_rat()
    # песчаная *
    name_sand_rat = find_img.find_name1_sand_rat()
    # 2 шпион
    name_spy = find_img.find_name2_spy()
    # 3 контра
    name_smuggler = find_img.find_name3_smuggler()
    # 4 паук
    name_arachne = find_img.find_name4_arachne()
    # 5 дикарь *
    name_wildman = find_img.find_name5_wildman()
    # 6 кикимора *
    name_kiki = find_img.find_name6_kikimora()
    # 7 ящер *
    name_raptor = find_img.find_name7_raptor()

    # 1 серая
    if name_gray_rat:
        tools.Mouse.move(pos=name_gray_rat, speed=0.5)
        print('серая крыса поймана')
        return
    # 1 белая
    elif name_white_rat:
        tools.Mouse.move(pos=name_white_rat, speed=0.5)
        print('белая крыса поймана')
        return
    # 1 черная
    elif name_black_rat:
        tools.Mouse.move(pos=name_black_rat, speed=0.5)
        print('черная крыса поймана')
        return
    # 1 песчаная
    elif name_sand_rat:
        tools.Mouse.move(pos=name_sand_rat, speed=0.5)
        print('песчаная крыса поймана')
        return
    # 2 шпион
    elif name_spy:
        tools.Mouse.move(pos=name_spy, speed=0.5)
        print('шпион пойман')
        return
    # 3 контра
    elif name_smuggler:
        tools.Mouse.move(pos=name_smuggler, speed=0.5)
        print('контра пойман')
        return
    # 4 паук
    elif name_arachne:
        tools.Mouse.move(pos=name_arachne, speed=0.5)
        print('арахна пойман')
        return
    # 5 дикарь
    elif name_wildman:
        print('ящер пойман')
        return
    # 6 кикимора
    elif name_kiki:
        print('кикимора пойман')
        return
    # 7 ящер
    elif name_raptor:
        print('ящер пойман')
        return
    else:
        # создание картинки
        print('моб не опознан')
        mob_name(name)
        print(f'результат "img/default/tonelli/mobi/{name}11.png"')
        return


def event_entry_img():
    """
    Создание картинок необходимых при смене аккаунта.
    :return:
    """
    # name_create_img = 'img/overall/event_entry/continue_gavr.png'
    # name_create_img = 'img/person/hero_id/gady/menu_acc_her_gadya.png'
    # name_create_img = 'img/person/hero_id/gavr/menu_acc_her_gavr.png'
    # name_create_img = 'img/person/hero_id/mara/menu_acc_her_mara.png'
    # name_create_img = 'img/person/change_hero/change_hero_gady.png'
    # name_create_img = 'img/person/change_hero/change_hero_mara.png'
    # name_create_img = 'img/person/change_hero/change_hero_gavr.png'
    # name_create_img = 'img/person/change_hero/add_acc.png'
    # name_create_img = 'img/overall/event_entry/continue_mara.png'
    # name_create_img = 'img/overall/event_entry/continue_gady.png'

    img_dict = {
        'img/overall/event_entry/continue_mara.png': (
            -152, 37, 304, 35, (), fun.locCenterImg(name_img='img/overall/event_entry/transmitted data.png')),
        'img/overall/event_entry/continue_gady.png': (
            -152, 37, 304, 35, (), fun.locCenterImg(name_img='img/overall/event_entry/transmitted data.png')),
        'img/overall/event_entry/continue_gavr.png': (
            -152, 37, 304, 35, (), fun.locCenterImg(name_img='img/overall/event_entry/transmitted data.png')),
        'img/person/hero_id/gady/menu_acc_her_gadya.png': (-48, 25, 90, 30, (), person.is_activate_win()),
        'img/person/hero_id/gavr/menu_acc_her_gavr.png': (-48, 25, 90, 30, (), person.is_activate_win()),
        'img/person/hero_id/mara/menu_acc_her_mara.png': (-48, 25, 90, 30, (), person.is_activate_win()),
        # 'img/person/change_hero/change_hero_gady.png': (-108, 31 + 50, 170, 30, (), person.activated_change_menu()),
        # 'img/person/change_hero/change_hero_mara.png': (-108, 31 + 50, 170, 30, (), person.activated_change_menu()),
        # 'img/person/change_hero/change_hero_gavr.png': (-108, 31 + 50, 170, 30, (), person.activated_change_menu()),
        # 'img/person/change_hero/add_acc.png': (-88 , 31 + 148, 170, 30, (), person.activated_change_menu()),

    }
    name_create_img = p_i.token_png

    key = 'img/person/hero_id/gady/menu_acc_her_gadya.png'
    # key = 'img/person/change_hero/change_hero_mara.png'
    pos_start = img_dict[key][5]

    # # собственно создание снимка
    if name_create_img == p_i.token_png:
        # показать привязку
        # fun.mouse_move(pos=(pos_start), speed=1)
        # найдем верхний угол
        x, y = pos_start
        x += img_dict[key][0]
        y += img_dict[key][1]
        # # найдем нижний угол
        x_demo, y_demo = x, y
        change_x = img_dict[key][2]
        change_y = img_dict[key][3]
        x_demo += change_x
        y_demo += change_y
        fun.foto(f'{name_create_img}', (x, y, change_x, change_y))
        print(f'{name_create_img} сделан')
    else:
        x, y = pos_start
        x += img_dict[name_create_img][0]
        y += img_dict[name_create_img][1]
        # # найдем нижний угол
        x_demo, y_demo = x, y
        change_x = img_dict[name_create_img][2]
        change_y = img_dict[name_create_img][3]
        x_demo += change_x
        y_demo += change_y
        q = input(f"{name_create_img}  сохранить? (y/n): ")
        if q == 'y':
            fun.foto(f'{name_create_img}', (x, y, change_x, change_y))
            print(f'{name_create_img} сделано')
        else:
            pass
    tools.sounds.sound_vic()
    return


os_action.rename_file(
    sours=p_i.token_png,
    target=baza.path_img_arena.choice_of_the_attacked_png
)

# cr_station_master_img()

# energy_img()

# cr_other_img()
# event_entry_img()
# hero_img()
# cr_arena_img()

# task_img()
# mob_id(name='name6_kikimora')
# mob_id(name='name3_smuggler') #
# mob_id(name='name2_spy')

# mob_id(name='name1_grey_rat')
# mob_id(name='name1_black_rat')
# mob_id(name='name1_white_rat')
# mob_id(name='name1_sand_rat')

## mob_id(name='name4_arachne')
# mob_id(name='name5_wildman')
## mob_id(name='name7_raptor')
