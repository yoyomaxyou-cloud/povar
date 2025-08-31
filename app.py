import streamlit as st
import openai
from utils import parse_recipes
from PIL import Image
import os

st.set_page_config(page_title="FridgeChef 🍳", layout="wide")
st.title("🍳 FridgeChef — рецепты из холодильника")

popular_products = [
    "курица", "говядина", "свинина", "картофель", "морковь",
    "лук", "чеснок", "помидоры", "сыр", "яйца", "молоко", "рис"
]

products = st.multiselect(
    "Выберите продукты, которые есть в холодильнике:",
    options=popular_products,
    default=[],
    help="Можно выбрать несколько продуктов или добавить свои"
)

extra = st.text_input("Добавьте свои продукты (через запятую):")
if extra:
    products += [p.strip() for p in extra.split(",") if p.strip()]

max_recipes = st.slider("Сколько рецептов показать?", 1, 5, 3)

if st.button("Сгенерировать рецепты") and products:
    prompt = f"""
Ты — шеф-повар. Составь {max_recipes} рецепта(ов) из этих ингредиентов: {products}.
Каждый рецепт должен содержать:
- Название
- Ингредиенты (с точным количеством, если возможно)
- Пошаговое приготовление
- Время приготовления
Старайся, чтобы рецепты были реалистичными и вкусными.
"""

    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8
        )
        recipes_text = response.choices[0].message.content
        recipes = parse_recipes(recipes_text)

        if "favorites" not in st.session_state:
            st.session_state.favorites = []

        for r in recipes:
            with st.expander(r["name"]):
                st.image("assets/placeholder.jpg", width=250)
                st.markdown(f"**Время приготовления:** {r['time']}")
                st.markdown("**Ингредиенты:**")
                st.markdown(", ".join(r["ingredients"]))
                st.markdown("**Шаги приготовления:**")
                for idx, step in enumerate(r["steps"], 1):
                    st.markdown(f"{idx}. {step}")
                if st.button(f"❤ Сохранить рецепт '{r['name']}'"):
                    st.session_state.favorites.append(r["name"])

        if st.session_state.favorites:
            st.sidebar.header("Избранные рецепты")
            for fav in st.session_state.favorites:
                st.sidebar.markdown(f"- {fav}")

    except openai.error.RateLimitError:
        st.error("Сработал лимит запросов к OpenAI. Попробуйте позже.")
    except Exception as e:
        st.error(f"Произошла ошибка: {e}")
