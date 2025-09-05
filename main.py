import flet as ft  # type: ignore
import mysql.connector # type: ignore
import rsa # type: ignore
import base64
   

def main(page):

    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    

    # Функция для отображения страницы авторизации
    def show_login_page():
        page.clean()

        container_autoriz = ft.Container(
            content=ft.Column([
                ft.Text(value="Autorization", italic=True, size=25),
                username_input,
                password_input,
                ft.ElevatedButton("Войти", on_click=login),
            ],
            alignment=ft.MainAxisAlignment.CENTER,  # Выравнивание по вертикали
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            alignment=ft.Alignment(0, 0),
        )
        

        page.add(container_autoriz)

        page.update()

    # Функция для обработки входа
    def login(e):
        username = username_input.value
        password = password_input.value

        if (password == "asd") and (username == "asd"):
            show_second_page()
        else:
            page.add(ft.Text(value="Введите корректные данные", color="red"))
            page.update()


    def show_second_page():
        page.clean()


        header_container = ft.Container(
            content = ft.Column([
                    ft.Text(value="Write a new password", italic=True, size=30, weight=ft.FontWeight.BOLD),
                    site_field,
                    login_field,
                    password_field,
                    dropdown,
                    ft.ElevatedButton(content=ft.Text(value="Send pass", size=25), on_click=send_pass_clicked),
                    id_field,
                    ft.ElevatedButton(content=ft.Text(value="Send ID", size=25), on_click=send_id_clicked),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                ),
                alignment=ft.Alignment(-1, 0),
            )



        table_second_page = data_table


        table_container = ft.Container(
            content = table_second_page,
            alignment=ft.Alignment(0, 0),
        )

        main_container = ft.Row(
            [
                header_container,
                table_container
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

        update_data_table()

        page.add(main_container)
        page.update()

    
    def on_dropdown_change_enc():
        selected_item = dropdown.value
        
        # Обработка выбора с помощью if-elif
        if selected_item == "Caesar":
            form_of_enc = caesar_enc()
        elif selected_item == "Vigenere":
            form_of_enc = vigenere_enc()
        elif selected_item == "RSA":
             form_of_enc = rsa_enc()
        else:
            form_of_enc = password_field.value
        
        return form_of_enc
    

    def on_dropdown_change_dec(temp_pass):
        selected_item = dropdown.value

        if selected_item == "Caesar":
            form_of_dec = caesar_dec(temp_pass)
        elif selected_item == "Vigenere":
            form_of_dec = vigenere_dec(temp_pass)
        elif selected_item == "RSA":
             form_of_dec = rsa_dec(temp_pass)
        else:
            form_of_dec = "NULL"
        
        return form_of_dec


    def caesar_enc():
        encrypted_message = ""

        message = password_field.value

        key = 3
        
        for char in message:
            if char.isalpha():  # Проверка, является ли символ буквой
                shift_base = ord('a') if char.islower() else ord('A')
                encrypted_char = chr((ord(char) - shift_base + key) % 26 + shift_base)
                encrypted_message += encrypted_char
            else:
                encrypted_message += char  # Не шифруем символы, которые не буквы

        return encrypted_message


    def caesar_dec(ciphertext):

        shift = 3

        decrypted_text = []
        
        for char in ciphertext:
            if char.isalpha():  # Проверяем, является ли символ буквой
                # Определяем базовый код для верхнего или нижнего регистра
                base = ord('A') if char.isupper() else ord('a')
                # Дешифруем символ с учетом сдвига
                decrypted_char = chr((ord(char) - base - shift) % 26 + base)
                decrypted_text.append(decrypted_char)
            else:
                # Оставляем символы, не являющиеся буквами, без изменений
                decrypted_text.append(char)
        
        return ''.join(decrypted_text)


    def vigenere_enc():
    # Удаляем пробелы и переводим в верхний регистр
        plain_text = password_field.value
        plain_text = plain_text.replace(" ", "")

        key = "some"
        key = key.replace(" ", "")

        encrypted_text = []
        key_length = len(key)
        
        for i, char in enumerate(plain_text):
            # Проверяем, является ли символ буквой
            if char.isalpha():
                # Находим позицию символа в алфавите (A=0, B=1, ..., Z=25)
                plain_char_index = ord(char) - ord('a')
                key_char_index = ord(key[i % key_length]) - ord('a')
                
                # Шифруем символ
                encrypted_char_index = (plain_char_index + key_char_index) % 26
                encrypted_char = chr(encrypted_char_index + ord('a'))
                encrypted_text.append(encrypted_char)
            else:
                # Если не буква, добавляем символ без изменения
                encrypted_text.append(char)

        return ''.join(encrypted_text)



    def vigenere_dec(temp_pass):
    # Удаляем пробелы и переводим в верхний регистр
        temp_pass = temp_pass.replace(" ", "")
        
        key = "some"
        key = key.replace(" ", "")

        decrypted_text = []
        key_length = len(key)

        for i, char in enumerate(temp_pass):
            # Проверяем, является ли символ буквой
            if char.isalpha():
                # Находим позицию символа в алфавите
                cipher_char_index = ord(char) - ord('a')
                key_char_index = ord(key[i % key_length]) - ord('a')
                
                # Расшифровываем символ
                decrypted_char_index = (cipher_char_index - key_char_index + 26) % 26
                decrypted_char = chr(decrypted_char_index + ord('a'))
                decrypted_text.append(decrypted_char)
            else:
                # Если не буква, добавляем символ без изменения
                decrypted_text.append(char)

        return ''.join(decrypted_text)



    # def rsa_enc():
    
    #     message = password_field.value
    #     encrypted_data = rsa.encrypt(message, pubkey)
    #     return base64.b64encode(encrypted_data)
    
    
    # def rsa_dec(encoded_data: str):
        

    #     encrypted = base64.b64decode(encoded_data)
    #     decrypted_bytes = rsa.decrypt(encrypted, privkey)
    #     return decrypted_bytes



    def rsa_enc() -> str:
        
        message = password_field.value
        message_bytes = message.encode('utf-8')
        
        # Максимальная длина блока для шифрования (с учетом padding)
        max_length = rsa.common.byte_size(pub_key.n) - 11
        encrypted_blocks = []
        
        for i in range(0, len(message_bytes), max_length):
            block = message_bytes[i:i+max_length]
            encrypted_blocks.append(rsa.encrypt(block, pub_key))
        
        # Объединяем и кодируем в Base64
        return base64.b64encode(b''.join(encrypted_blocks)).decode('ascii')

    def rsa_dec(temp_pass) -> str:
        """
        Дешифрует сообщение, зашифрованное функцией rsa_enc
        :param encrypted_b64: Base64-строка с зашифрованными данными
        :param private_key: Приватный ключ RSA
        :return: Расшифрованная строка
        """
        encrypted_bytes = base64.b64decode(temp_pass)
        
        # Размер блока для дешифрования
        key_size = rsa.common.byte_size(priv_key.n)
        decrypted_blocks = []
        
        for i in range(0, len(encrypted_bytes), key_size):
            block = encrypted_bytes[i:i+key_size]
            decrypted_blocks.append(rsa.decrypt(block, priv_key))
        
        # Объединяем и декодируем в строку
        return b''.join(decrypted_blocks).decode('utf-8')




    def send_pass_clicked(e):

        finished_pass = on_dropdown_change_enc()

        new_site = site_field.value
        new_login = login_field.value

        query_push = "INSERT INTO passwords (site, login, password) VALUES (%s, %s, %s)"
   
        cursor.execute(query_push, (new_site, new_login, finished_pass))

        update_data_table()
        

        page.update()
        



    def send_id_clicked(e):

        id_enc = id_field.value

        query_pull = f"SELECT password FROM passwords WHERE id = {id_enc}"

        cursor.execute(query_pull)

        rows = cursor.fetchall()
        rows = str(rows)
        temp_pass = rows[3:-4]

        result = on_dropdown_change_dec(temp_pass)

        password_field.value = result



        page.update()





    def update_data_table():

        cursor.execute("SELECT * FROM passwords")
        rows = cursor.fetchall()

            
            # Очищаем существующие строки в DataTable
        data_table.rows.clear()
            
            # Заполняем таблицу новыми данными
        for row in rows:
             data_table.rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(value=row[0])),
                ft.DataCell(ft.Text(value=row[1])),
                ft.DataCell(ft.Text(value=row[2])),
                ft.DataCell(ft.Text(value=row[3])),
            ]))
            
            # Обновляем отображение DataTable
        page.update()





    conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="veryhard_pass",
            database="encryption",
            autocommit=True
            
            )
        
    cursor = conn.cursor()

    (pub_key, priv_key) = rsa.newkeys(128)

    # Учебные ключи (маленькие и ненадежные!)
    #MINI_PUBLIC_KEY = (69730091996012845773462687199805590597151420838309609692415856054815834673409, 65537)  # (e, n)
    #MINI_PRIVATE_KEY = (69730091996012845773462687199805590597151420838309609692415856054815834673409, 65537, 64000556841847577688410021216148219818388179192853229696898870127372618570209, 55892923309850735977555193195323137851687, 1247565664251513675976539210423526807)

    #pubkey = rsa.PublicKey(MINI_PUBLIC_KEY[0], MINI_PUBLIC_KEY[1])
    #privkey = rsa.PrivateKey(MINI_PRIVATE_KEY[1], MINI_PUBLIC_KEY[0], 
                         #MINI_PRIVATE_KEY[0], 61, 53)  # n, e, d, p, q
    
    pub_key_pem = pub_key.save_pkcs1().decode('utf-8')
    priv_key_pem = priv_key.save_pkcs1().decode('utf-8')

    data_table = ft.DataTable(
        columns=[
                ft.DataColumn(ft.Text("Site name")),
                ft.DataColumn(ft.Text("Login")),
                ft.DataColumn(ft.Text("Password")),
                ft.DataColumn(ft.Text("ID")),
            ],
        )
    
    dropdown = ft.Dropdown(
            options=[
                ft.dropdown.Option("Caesar"),
                ft.dropdown.Option("Vigenere"),
                ft.dropdown.Option("RSA"),
            ],
            label="Form of enc.",
            )

    username_input = ft.TextField(label="Имя пользователя", width = 300, value="")
    password_input = ft.TextField(label="Пароль", width = 300, value="")

    site_field = ft.TextField(label="Site name", width=400)
    login_field = ft.TextField(label="Login", width=400)
    password_field = ft.TextField(label="Password", width=400)
    id_field = ft.TextField(label="ID", keyboard_type=ft.KeyboardType.NUMBER, width=200)

    
    def on_close(e):
        if conn.is_connected():
            conn.close()

    # Регистрируем обработчик закрытия
    page.on_close = on_close


    # Первоначальное отображение страницы авторизации
    show_login_page()

ft.app(main)