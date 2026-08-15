import arizona_forum_async as arz_api
from config import POST_IDS, TEXTS_PATH, BASE_PATH
from utils import remove_empty
from regular import root_function
import json

async def main(xf_user, xf_tfa_trust):
    cookies = {"xf_user": xf_user,
              "xf_tfa_trust": xf_tfa_trust}

    forum_api = arz_api.ArizonaForumAPI(cookie=cookies)

    try:
        await forum_api.connect()

        for name, post_id in POST_IDS.items():
            post = await forum_api.get_post(post_id)
            with open(f"{TEXTS_PATH}/{name}.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(remove_empty(post.text_content.splitlines())))

        with open(f"{BASE_PATH}/blacklist.json", "w", encoding="utf-8") as f:
            json.dump(root_function(), f, ensure_ascii=False, indent=4)

        return (True, 200)
                
    except arz_api.IncorrectLoginData:
        return (False, "Ошибка: Неверные куки или сессия истекла.")
    except Exception as e:
        return (False, f"Произошла ошибка: {e}")
    finally:
        await forum_api.close()