import streamlit as st
import psycopg2
import pandas as pd
from datetime import datetime

# Функция для подключения к базе данных
def get_connection():
    return psycopg2.connect(
        host="db",
        database="clients_db",
        user="postgres",
        password="password"
    )

# Функция для создания таблицы, если она не существует
def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id SERIAL PRIMARY KEY,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            patronymic VARCHAR(50),
            birth_date DATE NOT NULL,
            residence VARCHAR(100) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    cur.close()
    conn.close()

# Функция для добавления клиента
def add_client(first_name, last_name, patronymic, birth_date, residence):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO clients (first_name, last_name, patronymic, birth_date, residence) VALUES (%s, %s, %s, %s, %s)",
        (first_name, last_name, patronymic, birth_date, residence)
    )
    conn.commit()
    cur.close()
    conn.close()

# Функция для получения всех клиентов
def get_all_clients():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM clients ORDER BY id")
    clients = cur.fetchall()
    cur.close()
    conn.close()
    return clients

# Основной код Streamlit приложения
def main():
    st.title("Управление клиентами")

    # Создаем таблицу, если она не существует
    # create_table()

    # Форма для добавления нового клиента
    with st.form("client_form"):
        st.header("Добавить нового клиента")

        col1, col2 = st.columns(2)
        with col1:
            first_name = st.text_input("Имя*")
        with col2:
            last_name = st.text_input("Фамилия*")

        col3, col4 = st.columns(2)
        with col3:
            patronymic = st.text_input("Отчество")
        with col4:
            birth_date = st.date_input("Дата рождения*", min_value=datetime(1900, 1, 1))

        residence = st.text_input("Место проживания*")

        submitted = st.form_submit_button("Создать клиента")

        if submitted:
            if not first_name or not last_name or not birth_date or not residence:
                st.error("Пожалуйста, заполните все обязательные поля (отмечены звёздочкой)")
            else:
                add_client(first_name, last_name, patronymic, birth_date, residence)
                st.success("Клиент успешно добавлен!")

    # Кнопка для просмотра всех клиентов
    if st.button("Просмотреть всех клиентов"):
        clients = get_all_clients()

        if clients:
            # Преобразуем данные в DataFrame для красивого отображения
            df = pd.DataFrame(clients, columns=["ID", "Имя", "Фамилия", "Отчество", "Дата рождения", "Место проживания", "Создан"])
            df["Дата рождения"] = pd.to_datetime(df["Дата рождения"]).dt.date
            df["Создан"] = pd.to_datetime(df["Создан"]).dt.strftime("%Y-%m-%d %H:%M")

            st.dataframe(df)
        else:
            st.info("В базе данных нет клиентов.")

if __name__ == "__main__":
    main()