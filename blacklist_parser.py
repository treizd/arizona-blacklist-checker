import asyncio
import arizona_forum_async as arz_api
from config import POST_IDS
from utils import remove_empty
from regular import root_function
import json

async def main():
    cookies = {"xf_user": "...",
              "xf_tfa_trust": "..."}

    forum_api = arz_api.ArizonaForumAPI(cookie=cookies)

    try:
        await forum_api.connect()
        print("Успешно подключились!")

        for name, post_id in POST_IDS.items():
            post = await forum_api.get_post(post_id)
            with open(f"texts/{name}.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(remove_empty(post.text_content.splitlines())))

        with open("blacklist.json", "w", encoding="utf-8") as f:
            json.dump(root_function(), f, ensure_ascii=False, indent=4)
                
    except arz_api.IncorrectLoginData:
        print("Ошибка: Неверные куки или сессия истекла.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    finally:
        await forum_api.close()

if __name__ == "__main__":
    asyncio.run(main())