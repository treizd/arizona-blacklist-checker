from config import POST_IDS, DEBUG
import re
from uuid import uuid4

def find_nicks_and_ids(string, custom_alt_patterns=None, thr=None):
    alt_pattern = r"\(([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*\,?( )?)+\)" # (Nick_Name), (Nick_DeName), (Nick_Name, Nick_DeName,Nick_Two)
    nicks_pattern = r"[A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*" # Nick_Name, Nick_DeName
    ids_pattern = r"\d{3,}" # 1234, 4567890

    if custom_alt_patterns is None:
        string = re.sub(alt_pattern, "", string)
    else:
        for pattern in custom_alt_patterns:
            string = re.sub(pattern, "", string)

    # ДО ИЗМЕНЕНИЯ БАГОВ В ПОСТАХ AKA костыли [NOTE]
    string = string.replace("Samuel_Montaya", "") if thr == "MH" else string # МЗ | Не найдено

    string = string.replace("Maison_Gambino", "") if thr == "CA" else string # ЦУ | Не найдено
    string = string.replace("Charles_Andriano", "") if thr == "CA" else string # ЦУ | Не найдено
    string = string.replace("Franchesko_Bruno", "") if thr == "CA" else string # ЦУ | Не найдено

    string = string.replace("Pawel_King", "") if thr == "MSP" else string# ТСР | Не найдено
    string = string.replace("Hao_Brooks", "") if thr == "MSP" else string # ТСР | Не найдено
    string = string.replace("Alekss_Kamaz", "") if thr == "MSP" else string # ТСР | Не найдено

    string = string.replace("Hugo_Legenda", "") if thr == "CA" else string # ЦУ | 2318271
    string = string.replace("Rocky_Saint", "") if thr == "CA" else string # ЦУ | 4998008
    string = string.replace("Winchester_Stealer", "") if thr in ("CA", "MSP") else string # ЦУ | 1851540, 1277487

    string = string.replace("Amnezia_Degan", "") if thr == "MSP" else string # ТСР | 1277487

    string = string.replace("( Misaki_NaLune)", "") if thr == "CA" else string # ЦУ | Баг: лишний пробел
    string = string.replace("Vito Thompson", "Vito_Thompson") if thr == "CA" else string # ЦУ | Баг: ник не по форме
    string = string.replace("Rei Overbulling [2326728]", "") if thr == "CA" else string # ЦУ | Баг: дублирование

    string = string.replace("ВАНЕК", "") if thr == "GHETTO" else string # ГЕТТО | Баг: НРП ник

    string = string.replace("Rei _Overbulling", "") if thr == "MD" else string # МО | Баг: дублирование
    string = string.replace("2326728", "") if thr == "MD" else string # МО | Баг: дублирование

    string = string.replace("(жб на лидеров10294404)", "") if thr == "MSP" else string # ТСР | Баг: срабатывание паттерна ID
    string = string.replace("Jeriko Morton", "Jeriko_Morton") if thr == "MSP" else string # ТСР | Баг: ник не по форме
    string = string.replace("Rei Overbulling", "Rei_Overbulling") if thr == "MSP" else string # ТСР | Баг: ник не по форме

    match_nicks = re.findall(nicks_pattern, string)
    match_ids = re.findall(ids_pattern, string)

    if len(match_nicks) > len(match_ids): 
        match_ids.extend([None] * (len(match_nicks) - len(match_ids)))
    elif len(match_nicks) < len(match_ids):
        for _ in range(len(match_ids) - len(match_nicks)): match_nicks.append(f"unknown[{uuid4()}]")

    return dict(zip(match_nicks, match_ids))

def find_strings(content, start_index, phrase) -> list:
    for i, string in enumerate(content):
        if phrase in string:
            break
    return content[start_index - 1:i]

def add_broken():
    broken = {}

    broken["CA"] = {}
    broken["CA"]["Hugo_Legenda"] = "2318271"
    broken["CA"]["Rocky_Saint"] = "4998008"
    broken["CA"]["Winchester_Stealer"] = "1851540"
    broken["CA"]["Winchester_Strange"] = "1277487"
    broken["CA"]["Rei_Overbulling"] = "2326728"

    broken["MD"] = {}
    broken["MD"]["Rei_Overbulling"] = "2326728"
    
    broken["MSP"] = {}
    broken["MSP"]["Amnezia_Degan"] = "1277487"
    broken["MSP"]["Rei_Overbulling"] = "2326728"

    broken["GHETTO"] = {}
    broken["GHETTO"]["ВАНЕК"] = None

    return broken



def root_function():
    blacklist_players = {}
    for branch in POST_IDS:
        blacklist_players[branch] = {}

        
        with open(f"texts/{branch}.txt", "r", encoding="utf-8") as f:
            content = f.read().splitlines()

    
        if branch == "MAFIA": # СДЕЛАНО
            
            string = " ".join(find_strings(content, 17, "Вы так же можете оставить вашу жалобу на мафиози, она будет рассмотрена."))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "GHETTO": # СДЕЛАНО
            string = " ".join(find_strings(content, 4, "За массовые нарушения на каптах, с любых аккаунтов за неопределенный срок по усмотрению следящих - чс гетто"))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "CA": # СДЕЛАНО
            string = " ".join(find_strings(content, 72, "Занося в ЧС ЦУ, лидер"))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "MH": # СДЕЛАНО
            string = " ".join(find_strings(content, 36, "Заявления на внесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana, размер 12, жирным текстом. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "MJ": # СДЕЛАНО
            string = " ".join(find_strings(content, 33, "Заявления на внесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana, размер 12, жирный шрифт. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "MD": # СДЕЛАНО
            string = " ".join(find_strings(content, 35, "Заявления на внесение/вынесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana жирный, размер 12. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string, [r"\/(?: )?([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*)", r"\|(?: )?([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*)", r"\(\d{4,}\)"], thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

        elif branch == "MSP": # СДЕЛАНО
            string = " ".join(find_strings(content, 35, "Оставлять строго с учетом расположения текста , шрифта Verdana , размера 12 , жирный текст. Все ссылки должны быть встроены в текст."))

            data = find_nicks_and_ids(string, thr=branch)

            for nick, uid in data.items():
                if nick not in blacklist_players[branch]:
                    blacklist_players[branch][nick] = uid

    to_add = add_broken()

    for branch in to_add:
        for nickname in to_add[branch]:
            blacklist_players[branch][nickname] = to_add[branch][nickname]
        
    return blacklist_players


if DEBUG:
    import json

    with open("blacklist.json", "w", encoding="utf-8") as f:
        json.dump(root_function(), f, ensure_ascii=False, indent=4)