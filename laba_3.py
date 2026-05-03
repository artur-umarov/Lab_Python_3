from flask import Flask, request, render_template

app = Flask(__name__)

events = {
    "01.01": "Новый год",
    "25.01": "Татьянин день",
    "23.02": "День защитника Отечества",
    "08.03": "Международный женский день",
    "12.04": "День космонавтики",
    "01.05": "Праздник Весны и Труда",
    "09.05": "День Победы",
    "28.05": "День пограничника",
    "01.06": "День защиты детей",
    "12.06": "День России",
    "28.07": "День Крещения Руси",
    "22.08": "День Государственного флага РФ",
    "01.09": "День знаний",
    "05.10": "День учителя",
    "04.11": "День народного единства",
    "12.12": "День Конституции РФ"
}

@app.route('/', methods=['GET', 'POST'])
def index():
    event = "Напиши дату"

    if request.method == 'POST':
        date_input = request.form.get('num_1', '').strip()

        if not date_input:
            event = "Вы ничего не ввели."
            return render_template('index.html', ans=event)

        if '.' in date_input:
            parts = date_input.split('.')

            if len(parts) != 2 or not parts[0] or not parts[1]:
                event = "Вы ввели неполную дату. Нужно: ДД.ММ"
                return render_template('index.html', ans=event)

            day = parts[0].zfill(2)
            month = parts[1].zfill(2)
            key = f"{day}.{month}"
            reverse_key = f"{month}.{day}"

            if key in events:
                event = events[key]

            elif reverse_key in events:
                event = f"Вы, возможно перепутали день и месяц. Правильно: {reverse_key} - {events[reverse_key]}"

            else:
                event = f"На дату {key} событие не найдено"
        else:
            event = "Неверный формат. Используйте ДД.ММ"

    return render_template('index.html', ans=event)

if __name__ == '__main__':
    app.run()