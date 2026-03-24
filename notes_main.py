#начни тут создавать приложение с умными заметками
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QListWidget, QLineEdit, QTextEdit,QLabel, QInputDialog
import json
app = QApplication([])
win = QWidget()
win.setWindowTitle('Умные заметки')
win.resize(700, 500)

import os

# Имя файла
filename = 'notes_file.json'

# Проверяем, существует ли файл, если нет — создаем начальные данные
if not os.path.exists(filename):
    notes_file = {
        'Добро пожаловать' : {
            'текст' : 'Это самое лучшее приложение для заметок в мире',
            'теги' : ['добро', 'инструкция']
        }
    }
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(notes_file, file, ensure_ascii=False)
else:
    # Если файл есть, просто загружаем его в переменную
    with open(filename, 'r', encoding='utf-8') as file:
        notes_file = json.load(file)


notes = QTextEdit()
notes_list = QListWidget()
create_note = QPushButton('Создать заметку')
delete_note = QPushButton('Удалить заметку')
save_note = QPushButton('Сохранить заметку')

tags = QListWidget()
search_tag = QLineEdit()
search_tag.setPlaceholderText('Введите тег')

add_tag = QPushButton('Добавить к заметке')
remove_tag = QPushButton('Открепить от заметки')
search_note_tag = QPushButton('Искать заметку по тегу')

list_notes_label = QLabel('Список заметок')
list_tags_label = QLabel('Список тегов')

horizontal_os = QHBoxLayout()

notes_vertical = QVBoxLayout()
notes_vertical.addWidget(notes)

edit_notes = QHBoxLayout()
edit_notes.addWidget(create_note)
edit_notes.addWidget(delete_note)

edit_tag = QHBoxLayout()
edit_tag.addWidget(add_tag)
edit_tag.addWidget(remove_tag)

other_vertical = QVBoxLayout()
other_vertical.addWidget(list_notes_label)
other_vertical.addWidget(notes_list)
other_vertical.addLayout(edit_notes)
other_vertical.addWidget(save_note)
other_vertical.addWidget(list_tags_label)
other_vertical.addWidget(tags)
other_vertical.addWidget(search_tag)
other_vertical.addLayout(edit_tag)
other_vertical.addWidget(search_note_tag)

horizontal_os.addLayout(notes_vertical)
horizontal_os.addLayout(other_vertical)

win.setLayout(horizontal_os)


def show_results():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        print(name)
        if name in notes_file:
            notes.setText(notes_file[name]["текст"])
            tags.clear()
            tags.addItems(notes_file[name]["теги"])
        else:
            print('Не найдена')
    else:
        print('Не выбрана заметка')

def add_note():
    note_name, ok = QInputDialog.getText(win, 'Добавить заметку', 'Название заметки:')
    if ok and note_name != '':
        notes_file[note_name] = {'текст': "", 'теги' : []}
        notes_list.addItem(note_name)

def save_note_fuc():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        text = notes.toPlainText()
        notes_file[name]['текст'] = text
    with open('notes_file.json', 'w', encoding='utf-8') as file:
        json.dump(notes_file, file)
    
def del_note():
    if notes_list.selectedItems():
        name = notes_list.selectedItems()[0].text()
        del notes_file[name]
        notes_list.clear()
        tags.clear()
        notes.clear()
        notes_list.addItems(notes_file)
    with open('notes_file.json', 'w', encoding='utf-8') as file:
        json.dump(notes_file, file)

def add_tag_fuc():
    if notes_list.selectedItems():
        key = notes_list.selectedItems()[0].text()
        tag = search_tag.text()
        if not tag in notes_file[key]['теги']:
            notes_file[key]['теги'].append(tag)
            tags.addItem(tag)
            search_tag.clear()
        with open('notes_file.json', 'w', encoding='utf-8') as file:
            json.dump(notes_file, file, sort_keys=True)
    else:
        print('Заметка для добавления тега не выбрана')

def del_tag_fuc():
    if notes_list.selectedItems():
        key_tag = tags.selectedItems()[0].text()
        key_notes = notes_list.selectedItems()[0].text()
        notes_file[key_notes]['теги'].remove(key_tag)
        tags.clear()
        tags.addItems(notes_file[key_notes]["теги"])
        with open('notes_file.json', 'w', encoding='utf-8') as file:
            json.dump(notes_file, file, sort_keys=True)

def search_tag_fuc():
    tag = search_tag.text()
    if search_note_tag.text() == 'Искать заметку по тегу' and tag:
        notes_filtered = {}
        for note in notes_file:
            if tag in notes_file[note]['теги']:
                notes_filtered[note] = notes_file[note]
        search_note_tag.setText('Сбросить поиск')
        notes_list.clear()
        tags.clear()
        notes_list.addItems(notes_filtered)
    elif search_note_tag.text() == 'Сбросить поиск':
        notes_list.clear()
        tags.clear()
        notes_list.addItems(notes_file)
        search_tag.clear()
        search_note_tag.setText('Искать заметку по тегу')
    else:
        pass


notes_list.clicked.connect(show_results)
create_note.clicked.connect(add_note)
delete_note.clicked.connect(del_note)
save_note.clicked.connect(save_note_fuc)
add_tag.clicked.connect(add_tag_fuc)
remove_tag.clicked.connect(del_tag_fuc)
search_note_tag.clicked.connect(search_tag_fuc)

win.show()
with open('notes_file.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
notes_list.addItems(data)
app.exec_()