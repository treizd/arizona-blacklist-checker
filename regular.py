from config import POST_IDS
import re
from uuid import uuid4

def find_nicks_and_ids(string, custom_alt_patterns=None, fl=False):
    alt_pattern = r"\(([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*\,?( )?)+\)" # (Nick_Name), (Nick_DeName), (Nick_Name, Nick_DeName,Nick_Two)
    nicks_pattern = r"[A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*" # Nick_Name, Nick_DeName
    ids_pattern = r"\d{3,}" # 1234, 4567890

    if custom_alt_patterns is None:
        string = re.sub(alt_pattern, "", string)
    else:
        for pattern in custom_alt_patterns:
            string = re.sub(pattern, "", string)

    # ДО ИЗМЕНЕНИЯ БАГОВ В ПОСТАХ AKA костыли [NOTE]
    string = string.replace("Samuel_Montaya", "") # МЗ
    string = string.replace("Maison_Gambino", "") # ЦУ
    string = string.replace("Charles_Andriano", "") # ЦУ
    string = string.replace("Franchesko_Bruno", "") # ЦУ
    string = string.replace("Hugo_Legenda", "") # ЦУ
    string = string.replace("Rocky_Saint", "") # ЦУ
    string = string.replace("( Misaki_NaLune)", "") # ЦУ
    string = string.replace("Vito Thompson", "Vito_Thompson") # ЦУ
    string = string.replace("Rei Overbulling [2326728]", "") # ЦУ
    string = string.replace("Winchester_Stealer", "") if not custom_alt_patterns else string # ЦУ
    string = string.replace("ВАНЕК", "") # ГЕТТО
    string = string.replace("Rei _Overbulling", "Rei_Overbulling") # МО
    string = string.replace("1836500 (1245228)", "1836500") # МО
    string = string.replace("Rei _Overbulling", "Rei_Overbulling") # МО
    string = string.replace("Alekss_Kamaz", "") # ТСР
    string = string.replace("Amnezia_Degan", "") # ТСР
    string = string.replace("Pawel_King", "") # ТСР
    string = string.replace("Hao_Brooks", "") # ТСР
    string = string.replace("(жб на лидеров10294404)", "") # ТСР
    string = string.replace("Jeriko Morton", "Jeriko_Morton") # ТСР
    string = string.replace("2326728", "") # ТСР


    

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


def root_function():
    blacklist_players = {}
    for branch in POST_IDS:
        blacklist_players[branch] = {}
        with open(f"texts/{branch}.txt", "r", encoding="utf-8") as f:
            content = f.read().splitlines()

        if branch == "MAFIA": # СДЕЛАНО
            
            string = " ".join(find_strings(content, 17, "Вы так же можете оставить вашу жалобу на мафиози, она будет рассмотрена."))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "GHETTO": # СДЕЛАНО
            string = " ".join(find_strings(content, 4, "За массовые нарушения на каптах, с любых аккаунтов за неопределенный срок по усмотрению следящих - чс гетто"))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "CA": # СДЕЛАНО
            string = " ".join(find_strings(content, 72, "Занося в ЧС ЦУ, лидер"))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "MH": # СДЕЛАНО
            string = " ".join(find_strings(content, 36, "Заявления на внесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana, размер 12, жирным текстом. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "MJ": # СДЕЛАНО
            string = " ".join(find_strings(content, 33, "Заявления на внесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana, размер 12, жирный шрифт. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "MD": # СДЕЛАНО
            string = " ".join(find_strings(content, 35, "Заявления на внесение/вынесение оставлять строго по форме. Учитывая расположения текста, шрифт verdana жирный, размер 12. Все ссылки встраивать в слово \"доказательства\"."))

            data = find_nicks_and_ids(string, [r"\/(?: )?([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*)", r"\|(?: )?([A-Z]{1}[a-z]+[A-Z]?[a-z]*_{1}[A-Z]{1}[a-z]+[A-Z]?[a-z]*)", r"\(\d{3,}\)"])

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        elif branch == "MSP": # СДЕЛАНО
            string = " ".join(find_strings(content, 35, "Оставлять строго с учетом расположения текста , шрифта Verdana , размера 12 , жирный текст. Все ссылки должны быть встроены в текст."))

            data = find_nicks_and_ids(string)

            for nick, uid in data.items():
                if nick not in blacklist_players:
                    blacklist_players[branch][nick] = uid

        
    return blacklist_players