# arizona-blacklist-checker
Lua скрипт для проверки организаций на ЧСников

# Демонстрация приложения
[![image.png](https://i.postimg.cc/brSB22XM/image.png)](https://postimg.cc/p5xZwrLY)

# Куда скрипт сохраняет базу?
Скрипт сохраняет базу данных ЧСников в ```C:\Users\User\AppData\Roaming\Blacklist Helper```, проще: Win+R -> ```%appdata%``` -> ```Blacklist Helper```

# Аутетнтификация
Поскольку этот скрипт использует библиотеку, имитирующую действия залогиненного пользователя ([Arizona Forum API Async by fakelag28](https://github.com/fakelag28/Arizona-Forum-API-Async/)), вам потребуются Cookie из вашей браузерной сессии на forum.arizona-rp.com: 

Как их получить:
[![image.png](https://github.com/fakelag28/Arizona-Forum-API-Async/raw/main/repo_images/cookie_guide.png?raw=true)](https://github.com/fakelag28/Arizona-Forum-API-Async/tree/main)

1) Войдите в свой форумный аккаунт на [forum.arizona-rp.com](https://forum.arizona-rp.com/);
2) Установите двухфакторную аутентификацию и перезайдите в свой аккаунт;
3) Установите расширение ["Cookie Editor"](https://chromewebstore.google.com/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm), после чего с его помощью получите следующие значения:
- xf_tfa_trust
- xf_user
