import time

from baza import baza_dannyx as b_d
from baza import baza_paths as b_p
from tools import color_text as c_t

from baza import variables as var
# from baza.baza_paths import actual_caliber_folder

nam = 0  # для подсчета чего?
temp_min = None
time_now_ = ""


class Activ:
    hero_activ = ''
    hero_activ_name = ''  # значение переменной
    check_date_ = ''
    date_utc_now = ''
    name_for_file_ = None
    station_activ = ''
    qty_vip = 0
    duel_raid = 0
    result_load = ''
    meat_qty = 0
    #


class Hero:

    def __init__(self, name_ru_, name_id, _id):
        # статичные
        self.name_ru = name_ru_
        self.name_id = name_id
        self.id_ = _id
        self.path_task = str()
        self.bypass = ()

        # обновляемые ежедневно
        self.vip = 0  #
        self.holiday_gift = 0  #
        self.grey_rat = 0  #
        self.white_rat_now = 0
        self.white_rat_count_all = 0
        self.kiki = 0  #
        self.arachne = 0
        self.arachne_all_count = 0#
        self.raptor = 0  #
        self.wildman = 'x'
        self.wildman_count = 0
        self.wildman_all_count = 0
        self.wild_activ = False

        self.loot_touring = []

        self.energy_count_today = 0
        self.arena_count = 0  # счет арены
        self.arena_victory_count = 0

        # накопительные

        self.home_location = 'бомж'
        self.lvl_up_date = ''
        self.lvl_up_days = ''

        self.wildman_days_count = 0
        #
        self.energy_count_all = 0
        self.energy_kiev_count_all = 0
        self.energy_spent_searching_for_white_rats = 0
        self.value_energy = 0

        # кв и рейд
        self.qty_duel_all = 0  # к-во боёв всего
        self.qty_duel_all_victory = 0  # к-во побед всего

        self.qty_duel_in_kv_all = 0
        self.qty_duel_in_kv_victory = 0

        self.danger = 0
        self.danger_victory = 0
        self.list_loot_kv = list()
        self.set_dist = list()
        self.bypass_set = set()

        self.count_shoulder_straps_all = 0
        self.count_shoulder_straps_kv = 0
        self.__numbers_wins_to_loot = -1

        self.time_start_kv = 0
        self.last_attack = 0

        self.timer = 0
        self.time_entree = 0

        self.duel_raid = 0

        self.xp_in_level = '0'
        self.level_duration_in_days = '0'
        self.collect_xp = '0'
        self.day_in_lvl = '0'
        self.change_lvl_duration_in_days_char = '='
        self.color_label = 'blue'

    def get_day_in_lvl(self):
        return self.day_in_lvl

    def set_day_in_lvl(self, value):
        self.day_in_lvl = value

    def get_collect_xp(self):
        return self.collect_xp

    def set_collect_xp(self, value):
        self.collect_xp = value

    def get_color_label(self):
        return self.color_label

    def set_color_label(self, color):
        self.color_label = color

    def get_char_change_duration_level(self):
        return self.change_lvl_duration_in_days_char

    def set_char_change_duration_level(self, char):
        self.change_lvl_duration_in_days_char = char


    def get_level_duration_in_days(self):
        return self.level_duration_in_days

    def set_level_duration_in_days(self, value):
        self.level_duration_in_days = value

    def get_xp_in_level(self):
        return self.xp_in_level

    def set_xp_in_level(self, value):
        self.xp_in_level = value

    def get_bypass_set(self):
        return self.bypass_set

    def set_bypass_set(self, value_set):
        self.bypass_set = value_set

    def get_loot_touring(self):
        return self.loot_touring

    def set_loot_touring(self, value):
        self.loot_touring = value

    def get_white_rat_count_all(self):
        return self.white_rat_count_all

    def get_set_dist(self):
        lst_set_dist = self.set_dist
        return lst_set_dist

    def set_set_dist(self, value):
        lst_set_dist = list(value)
        self.set_dist = lst_set_dist

    def get_up_date(self):
        return self.lvl_up_date

    def set_up_date(self, value):
        self.lvl_up_date = value

    def get_lvl_up_days(self):
        return self.lvl_up_days

    def set_lvl_up_days(self, value):
        self.lvl_up_days = value

    #
    def get_state_kv(self):
        data_to_save = {
            'name': self.name_id,
            'time_start_kv': self.time_start_kv,
            'qty_duel_all': self.qty_duel_all,
            'qty_duel_all_victory': self.qty_duel_all_victory,
            'qty_duel_in_kv_all': self.qty_duel_in_kv_all,
            'qty_duel_in_kv_victory': self.qty_duel_in_kv_victory,
            'count_shoulder_straps_all': self.count_shoulder_straps_all,
            'count_shoulder_straps_kv': self.count_shoulder_straps_kv,
            'list_loot': self.list_loot_kv,
            'set_dist': self.set_dist,
        }
        hero_id = Hero.get_id(self)
        list_kv_state[hero_id] = data_to_save
        list_kv_state2[hero_id] = data_to_save
        return

    def set_state_kv(self):
        hero_id = Hero.get_id(self)

        data_kv = list_kv_state[hero_id]
        time_now = time.time()
        # time_check = data_kv['time_start_kv']
        time_check = data_kv.get('time_start_kv', 0)
        if (time_now - time_check) < 3 * 3600:
            print('Время старта КВ не изменилось')
            self.time_start_kv = data_kv.get('time_start_kv', 0)

            self.qty_duel_in_kv_all = data_kv.get('qty_duel_in_kv_all', 0)
            self.qty_duel_in_kv_victory = data_kv.get('qty_duel_in_kv_victory', 0)
            self.count_shoulder_straps_kv = data_kv.get('count_shoulder_straps_kv', 0)
            self.list_loot_kv = data_kv.get('list_loot', list())

        else:
            print('Время старта КВ обновилось')
            self.time_start_kv = time_now
            self.list_loot_kv = list()

            self.qty_duel_in_kv_all = 0
            self.qty_duel_in_kv_victory = 0

        self.set_dist = data_kv.get('set_dist', list())
        self.qty_duel_all_victory = data_kv.get('qty_duel_all_victory', 0)
        self.qty_duel_all = data_kv.get('qty_duel_all', 0)
        self.count_shoulder_straps_all = data_kv.get('count_shoulder_straps_all', 0)

    #
    def get_state_all(self):
        data_to_save = {
            'name': self.name_id,
            'check_date_k': Activ.date_utc_now,
            # updatable
            # мобы
            'grey_rat_k': self.grey_rat,
            'white_rat_k': self.white_rat_now,
            'arachne_k': self.arachne,
            'arachne_all_count_k': self.arachne_all_count,
            'wildman_k': self.wildman,
            'kiki_k': self.kiki,
            'raptor_k': self.raptor,
            # арена
            'arena_count_k': self.arena_count,
            'arena_victory_count_k': self.arena_victory_count,
            'change_lvl_duration_in_days_char': self.change_lvl_duration_in_days_char,
            'color_label': self.color_label,

            'vip_k': self.vip,
            'energy_count_today_k': self.energy_count_today,
            'wild_activ_k': self.wild_activ,
            'holiday_gift_k': self.holiday_gift,

            # cumulative
            'home_location_k': self.home_location,
            'energy_count_all_k': self.energy_count_all,
            'wildman_count_k': self.wildman_count,
            'wildman_all_count_k':self.wildman_all_count,
            'wildman_days_count_k': self.wildman_days_count,
            'time_entree_k': self.time_entree,
            'energy_kiev_count_all_k': self.energy_kiev_count_all,
            'lvl_up_date_k': self.lvl_up_date,
            'white_rat_count_all': self.white_rat_count_all,
            'energy_spent_searching_for_white_rats': self.energy_spent_searching_for_white_rats,
            'xp_in_level': self.xp_in_level,
            'value_xp_in_day': self.level_duration_in_days,
            'collect_xp': self.collect_xp,
            'loot_touring':self.loot_touring,
        }
        hero_id = Hero.get_id(self)
        list_all_state[hero_id] = data_to_save
        return

    def set_updatable_values(self):

        hero_id = Hero.get_id(self)
        loaded_data = list_all_state[hero_id]
        check_date_ = loaded_data.get('check_date_k', 0)
        if check_date_ == Activ.date_utc_now:
            Activ.result_load = (c_t.tc_blue('Даты совпадают'))

            # мобы
            self.grey_rat = loaded_data.get('grey_rat_k', 0)
            self.white_rat_now = loaded_data.get('white_rat_k', 0)
            self.arachne = loaded_data.get('arachne_k', 0)
            self.wildman = loaded_data.get('wildman_k', 0)
            self.kiki = loaded_data.get('kiki_k', 0)
            self.raptor = loaded_data.get('raptor_k', 0)
            # арена
            self.arena_count = loaded_data.get('arena_count_k', 0)
            self.arena_victory_count = loaded_data.get('arena_victory_count_k', 0)

            self.vip = loaded_data.get('vip_k', 0)
            self.energy_count_today = loaded_data.get('energy_count_today_k', 0)
            self.wild_activ = loaded_data.get('wild_activ_k', 0)
            self.holiday_gift = loaded_data.get('holiday_gift_k', 0)
            self.loot_touring = loaded_data.get('loot_touring', [])
        else:
            Activ.result_load = c_t.tc_blue('даты не совпадают, смена суток')
        return

    def set_cumulative_values(self):

        hero_id = Hero.get_id(self)
        loaded_data = list_all_state[hero_id]
        self.collect_xp = loaded_data.get('collect_xp', 0)
        self.xp_in_level = loaded_data.get('xp_in_level', 0)
        self.level_duration_in_days = loaded_data.get('value_xp_in_day', 0)
        self.home_location = loaded_data.get('home_location_k', 'бомж')
        self.energy_count_all = loaded_data.get('energy_count_all_k', 0)
        self.wildman_count = loaded_data.get('wildman_count_k', 0)
        self.wildman_all_count = loaded_data.get('wildman_all_count_k', 0)
        self.wildman_days_count = loaded_data.get('wildman_days_count_k', 0)
        self.arachne_all_count = loaded_data.get('arachne_all_count_k', 0)
        self.time_entree = loaded_data.get('time_entree_k', 0)
        self.energy_kiev_count_all = loaded_data.get('energy_kiev_count_all_k', 0)
        self.lvl_up_date = loaded_data.get('lvl_up_date_k', '')
        self.white_rat_count_all = loaded_data.get('white_rat_count_all', 0)
        self.energy_spent_searching_for_white_rats = loaded_data.get('energy_spent_searching_for_white_rats', 0)
        self.change_lvl_duration_in_days_char = loaded_data.get('change_lvl_duration_in_days_char', '=')
        self.color_label = loaded_data.get('color_label', 'blue')

    #
    def get_list_loot(self):
        return self.list_loot_kv

    def set_list_loot(self, value):
        self.list_loot_kv = value

    def get_id(self):
        return self.id_

    # kv
    @property
    def numbers_wins_to_loot(self):
        return self.__numbers_wins_to_loot

    @numbers_wins_to_loot.setter
    def numbers_wins_to_loot(self, value):
        self.__numbers_wins_to_loot = value

    def get_time_start_kv(self):
        return self.time_start_kv

    def set_time_start_kv(self, value):
        self.time_start_kv = value

    def get_last_attack(self):
        return self.last_attack

    def set_last_attack(self, value):
        self.last_attack = value

    def get_qty_duel_all(self):
        return self.qty_duel_all

    def up_qty_duel_all(self):
        self.qty_duel_all += 1

    def get_qty_duel_all_victory(self):
        return self.qty_duel_all_victory

    def up_qty_duel_all_victory(self):
        self.qty_duel_all_victory += 1

    def get_qty_duel_in_kv_all(self):
        return self.qty_duel_in_kv_all

    def up_qty_duel_in_kv_all(self):
        self.qty_duel_all += 1
        self.qty_duel_in_kv_all += 1

    def get_qty_duel_in_kv_victory(self):
        return self.qty_duel_in_kv_victory

    def up_qty_duel_in_kv_victory(self):
        self.qty_duel_in_kv_victory += 1
        self.qty_duel_all_victory += 1

    def get_qty_danger(self):
        return self.danger

    def app_qty_danger(self):
        self.danger += 1

    def get_qty_danger_v(self):
        return self.danger_victory

    def app_danger_v(self):
        self.danger_victory += 1

    def get_count_shoulder_straps_all(self):
        return self.count_shoulder_straps_all

    def up_count_shoulder_straps_all(self):
        self.count_shoulder_straps_all += 1

    def get_count_shoulder_straps_kv(self):
        return self.count_shoulder_straps_kv

    def up_count_shoulder_straps_kv(self):
        self.count_shoulder_straps_kv += 1

    def get_hour_start_kv(self):
        return self.time_start_kv

    def set_hour_start_kv(self, value):
        self.time_start_kv = value

    # timer
    def set_time_entree(self, value):
        self.time_entree = value

    def get_time_entree(self):
        return self.time_entree

    def set_timer(self, value):
        self.timer = value

    def get_timer(self):
        return self.timer

    def setting_value_energy(self, value):
        self.value_energy = value

    def setting_home(self, location):
        self.home_location = location

    # Uppers
    def app_arena_count(self):
        self.arena_count += 1

    def app_arena_victory_count(self):
        self.arena_victory_count += 1

    def app_energy_count_today(self, value):
        self.energy_count_today += value
        self.energy_count_all += value
        if Activ.station_activ == 'ст. Киевская':
            self.energy_kiev_count_all += value
        if Activ.station_activ in ['ст. Пушкинская', 'ст. Театральная', ]:
            self.energy_spent_searching_for_white_rats += value

    def get_white_rat_energy(self):
        return self.energy_spent_searching_for_white_rats

    def get_energy_kiev_count_all(self):
        return self.energy_kiev_count_all

    def app_wildman_days_count(self):
        if not self.wild_activ:
            self.wild_activ = True
            self.wildman_days_count += 1

    def set_wild_activ(self):
        self.wild_activ = Activ.date_utc_now

    def app_vip(self):
        self.vip += 1

    def app_gifts(self):
        self.holiday_gift += 1

    def app_kiki(self):
        self.kiki += 1

    def app_arachne(self):
        self.arachne += 1

    def app_arachne_all_count(self):
        if self.arachne_all_count == 0:
            self.arachne_all_count = int(input('Значение достижения: '))
        self.arachne_all_count += 1

    def app_raptor(self):
        self.raptor += 1

    def app_wildman(self):
        self.wildman += 1
        self.wildman_count += 1
        if self.wildman_all_count == 0:
            self.wildman_all_count = int(input('Значение достижения: '))
        self.wildman_all_count += 1

    def app_wildman_all_count(self):
        self.wildman_all_count += 1

    def zero_wildman(self):
        self.wildman = 0

    def app_rat(self):
        self.grey_rat += 1

    def app_white_rat(self):
        self.white_rat_count_all += 1
        self.white_rat_now += 1

    # Гетеры
    def get_vip_all(self):
        return self.vip

    def get_arena_count(self):
        return self.arena_count

    def get_arena_victory_count(self):
        return self.arena_victory_count

    def get_home_location(self):
        return self.home_location

    def get_energy_count_all(self):
        return self.energy_count_all

    def get_energy_count_today(self):
        return self.energy_count_today

    def get_report_wildman_now(self):
        if self.wildman:
            ph1 = self.wildman
            ph2 = "за сегодня"
        else:
            ph1 = 'по дикарям нет данных'
            ph2 = ''
            # return 'по дикарям нет данных'
        return ph1, ph2

    def get_days_count_wildman(self):
        return self.wildman_days_count

    def get_qty_gift(self):
        return self.holiday_gift

    def get_qty_arachne(self):
        return self.arachne

    def get_arachne_all_count(self):
        return self.arachne_all_count

    def get_qty_raptor(self):
        return self.raptor

    def get_qty_grey_rat(self):
        return self.grey_rat

    def get_qty_white_rat(self):
        return self.white_rat_now

    def get_qty_wildman(self):
        return self.wildman

    def get_wildman_count(self):
        return self.wildman_count

    def get_wildman_all_count(self):
        return self.wildman_all_count

    def get_qty_kiki(self):
        return self.kiki

    def get_bypass(self):
        return self.bypass

    def get_path_task(self):
        return f'{self.path_task}'

    def get_name_ru(self):
        return self.name_ru

    def get_name_id(self):
        return self.name_id


gady = Hero(name_ru_="Гадя", name_id='gady', _id=0)
gady.path_task = b_p.gady_path_task
gady.bypass = b_d.bypass

gavr = Hero(name_ru_='Гавр', name_id='gavr', _id=1)
gavr.path_task = b_p.gavr_path_task
gavr.bypass = b_d.bypass

mara = Hero(name_ru_='Мара', name_id='mara', _id=2)
mara.path_task = b_p.mara_path_task
mara.bypass = b_d.bypass_mara

list_all_state = [{}, {}, {}]  #
list_kv_state2 = [{}, {}, {}]  #
list_kv_state = [{}, {}, {}]
hero_dict = {'Gady': gady } #  , 'Gavr': gavr, 'Mara': mara,
#
dict_all_state = {}
dict_kv_state = {}
