import requests
from datetime import datetime
from sqlalchemy import select
from data.db_sessions import Session
from config import VK_TOKEN, VK_DOMAIN
from data import News

vk_url = "https://api.vk.ru/method/wall.get"

headers = {
    "Authorization": f"Bearer {VK_TOKEN}"
}

params = {
    "domain": VK_DOMAIN,
    "count": 30,
    "v": "5.199"
}


def sync_vk_news():
    try:
        response = requests.get(vk_url, headers=headers, params=params, timeout=15)
    except Exception:
        return
    data = response.json()
    items = data.get("response", {}).get("items", [])

    with Session.begin() as session:
        for post in items:
            post_text = post.get("text", "")  # вернет пустую строку если нет текста
            if '#' in post_text or len(post_text) < 200:  # отбираем большие посты без хештегов
                continue
            vk_id = str(post["id"])
            if session.scalars(select(News).where(News.vk_id == vk_id)).all():  # проверка на дубликаты
                continue
            image_link = None

            attachments = post.get("attachments", [])
            if attachments and attachments[0]["type"] == "photo":
                image_link = attachments[0]["photo"]["sizes"][-1]["url"]

            if '\n' in post_text:  # Разбиваем по первому переносу строки
                title, body = post_text.split('\n', 1)
                title = title.strip()
            else:
                title = post_text.strip()
                body = ''

            news = News(
                vk_id=vk_id,
                title=title,
                text=body,
                image_url=image_link,
                post_url=f"https://vk.ru/wall{post['owner_id']}_{post['id']}",
                published_at=datetime.fromtimestamp(post["date"]),
                is_visible=False
            )

            session.add(news)
        return
